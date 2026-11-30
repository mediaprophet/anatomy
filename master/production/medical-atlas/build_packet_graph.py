"""Publish an immutable N3/JSON snapshot of atlas execution, checks, and blockers."""

import argparse
from collections import Counter
import json
from pathlib import Path
import re

from packet_status import HERE, ROOT, evaluate, project_file, read_json, verified_reference

VOCAB = "https://schema.qualiadb.org/medical-atlas#"
PREFIX = "urn:qualia:anatomy:medical-atlas:"
KEY = re.compile(r"[A-Za-z0-9:_.-]+")
OUTCOMES = {"verified", "blocked"}
CATEGORIES = {"coverage", "evidence", "review", "technical"}


def atom(name):
    if not KEY.fullmatch(name):
        raise ValueError(f"invalid graph key: {name}")
    return "<" + PREFIX + name + ">"


def statement(node, predicate, value, resource=False):
    target = atom(value) if resource else json.dumps(value, ensure_ascii=False)
    return f"{atom(node)} a:{predicate} {target} .\n"


def validate_evidence(item, root, key):
    evidence = item["evidence"]
    if not evidence:
        raise ValueError(f"{key}: missing evidence reference")
    for source in evidence:
        verified_reference(source, root)
    for target in item.get("targetKeys", []):
        atom(target)


def load_activity(path, packets, root=ROOT):
    activity = read_json(path)
    if activity.get("schema") != "qualia.anatomy.packet-execution/v1":
        raise ValueError("unknown execution state schema")
    for key, entry in activity["packets"].items():
        if key not in packets or entry["phase"] not in ("running", "reviewed"):
            raise ValueError(f"invalid execution record for {key}")
        if not isinstance(entry["worker"], str) or not entry["worker"].strip():
            raise ValueError(f"{key}: missing worker")
        for item in entry.get("findings", []):
            if item["gate"] not in packets[key]["gates"] or item["outcome"] not in OUTCOMES:
                raise ValueError(f"{key}: unknown gate or finding outcome")
            if not isinstance(item["summary"], str) or not item["summary"].strip():
                raise ValueError(f"{key}: finding requires a summary")
            if item["outcome"] == "blocked" and item.get("category") not in CATEGORIES:
                raise ValueError(f"{key}: blocker needs a category")
            reviewer = item.get("reviewer", "")
            if item["outcome"] == "verified" and (
                not isinstance(reviewer, str) or not reviewer.strip()
                or reviewer.strip().casefold() == entry["worker"].strip().casefold()
            ):
                raise ValueError(f"{key}: verified finding requires a distinct reviewer")
            validate_evidence(item, root, key)
        request_ids = set()
        for review in entry.get("expertReviews", []):
            request_id = review["id"]
            atom(request_id)
            if request_id in request_ids or review["gate"] not in packets[key]["gates"]:
                raise ValueError(f"{key}: duplicate review ID or unknown gate")
            request_ids.add(request_id)
            for field in ("role", "question", "requiredDecision"):
                if not isinstance(review[field], str) or not review[field].strip():
                    raise ValueError(f"{key}: expert review requires {field}")
            validate_evidence(review, root, key)
    return activity["packets"]


def snapshot(packets, states, activity, release_packets):
    entries = []
    for key, state in states.items():
        definition = packets[key]
        entry = {**state, "uri": PREFIX + "packet:" + key, "gates": definition["gates"],
                 "requires": definition["requires"], "scope": definition["scope"],
                 "execution": activity.get(key)}
        if state["state"] == "ready" and entry["execution"] and entry["execution"]["phase"] == "running":
            entry["state"] = "running"
        entries.append(entry)
    return {
        "schema": "qualia.anatomy.packet-execution-graph/v1",
        "counts": dict(sorted(Counter(entry["state"] for entry in entries).items())),
        "releaseReady": all(states[key]["state"] == "accepted" for key in release_packets),
        "openExpertReviews": sum(len((entry["execution"] or {}).get("expertReviews", []))
                                 for entry in entries),
        "packets": entries,
    }


def write_evidence(handle, node, item):
    for target in item.get("targetKeys", []):
        handle.write(statement(node, "concernsElement", target, resource=True))
    for number, reference in enumerate(item["evidence"], 1):
        evidence = f"{node}:evidence:{number}"
        handle.write(statement(node, "hasEvidence", evidence, resource=True))
        handle.write(statement(evidence, "filePath", reference["path"]))
        handle.write(statement(evidence, "sha256", reference["sha256"]))


def write_n3(handle, graph):
    handle.write(f"@prefix a: <{VOCAB}> .\n")
    for entry in graph["packets"]:
        packet = "packet:" + entry["id"]
        handle.write(f"{atom(packet)} a a:ProductionPacket .\n")
        for value in ("id", "title", "scope", "state", "definitionSha256", "receiptSha256", "detail"):
            if value in entry:
                handle.write(statement(packet, value, entry[value]))
        for item in entry["requires"]:
            handle.write(statement(packet, "requiresPacket", "packet:" + item, resource=True))
        for item in entry["waitingOn"]:
            handle.write(statement(packet, "waitingOnPacket", "packet:" + item, resource=True))
        for gate in entry["gates"]:
            handle.write(statement(packet, "requiredGate", gate))
        execution = entry["execution"]
        if not execution:
            continue
        handle.write(statement(packet, "worker", execution["worker"]))
        for index, finding in enumerate(execution.get("findings", []), 1):
            result = f"{packet}:finding:{index}"
            handle.write(f"{atom(result)} a a:PacketFinding .\n")
            handle.write(statement(packet, "hasFinding", result, resource=True))
            for field in ("gate", "outcome", "category", "summary", "reviewer"):
                if field in finding:
                    handle.write(statement(result, field, finding[field]))
            write_evidence(handle, result, finding)
        for review in execution.get("expertReviews", []):
            request = f"{packet}:review:{review['id']}"
            handle.write(f"{atom(request)} a a:ExpertReviewRequest .\n")
            handle.write(statement(packet, "requiresExpertReview", request, resource=True))
            handle.write(statement(request, "state", "open"))
            for field in ("gate", "role", "question", "requiredDecision"):
                handle.write(statement(request, field, review[field]))
            write_evidence(handle, request, review)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", type=Path, default=HERE / "atlas-work-packets.json")
    parser.add_argument("--receipts", type=Path, default=ROOT / "working/medical-atlas/packet-receipts")
    parser.add_argument("--activity", type=Path, required=True)
    parser.add_argument("--element-n3", action="append", default=[],
                        help="repository-relative N3 element or evidence graph to join; repeat as needed")
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    manifest = read_json(args.manifest)
    packets, states = evaluate(manifest, ROOT, args.receipts)
    activity = load_activity(args.activity, packets)
    graph = snapshot(packets, states, activity, manifest["releasePackets"])
    element_graphs = [project_file(ROOT, name) for name in args.element_n3]
    args.out.mkdir(parents=True, exist_ok=False)
    with (args.out / "packet-status.json").open("x", encoding="utf-8") as handle:
        json.dump(graph, handle, ensure_ascii=False, indent=2)
        handle.write("\n")
    with (args.out / "packet-execution.n3").open("x", encoding="utf-8") as handle:
        write_n3(handle, graph)
    if element_graphs:
        with (args.out / "atlas-execution.n3").open("xb") as handle:
            for source in element_graphs:
                handle.write(source.read_bytes())
                handle.write(b"\n")
            handle.write((args.out / "packet-execution.n3").read_bytes())
    print(json.dumps(graph["counts"], sort_keys=True))
    return int(any(state["state"] == "invalid" for state in states.values()))


if __name__ == "__main__":
    raise SystemExit(main())
