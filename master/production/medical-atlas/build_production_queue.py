"""Publish a validated, reviewable production-job snapshot as JSON and N3."""

import argparse
from collections import Counter
import csv
from hashlib import file_digest
import json
from pathlib import Path
import re


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
PREFIX = "urn:qualia:anatomy:medical-atlas:"
VOCABULARY = "https://schema.qualiadb.org/medical-atlas#"
RELEASE_PLAN = HERE / "atlas-work-packets.json"
DEFINITIONS = HERE / "production-jobs.tsv"
COVERAGE = ROOT / "working/medical-atlas/work-graph-v4/work-graph.json"
LANES = {"foundation", "platform", "anatomy", "evidence", "integration", "release", "future"}
ACTIVE = {"running", "rework", "reviewed-draft", "partial", "evidence-preflight", "blocked", "deferred"}
ID = re.compile(r"[A-Z][A-Z0-9-]+")


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def hash_file(path):
    with path.open("rb") as stream:
        return file_digest(stream, "sha256").hexdigest()


def inputs():
    parents = {item["id"]: item for item in read_json(RELEASE_PLAN)["packets"]}
    with DEFINITIONS.open(encoding="utf-8", newline="") as stream:
        table = list(csv.DictReader(stream, delimiter="\t"))
    jobs = {}
    for job in table:
        key = job["id"]
        if not ID.fullmatch(key) or key in jobs or job["lane"] not in LANES or job["parent"] not in parents:
            raise ValueError(f"Invalid or duplicate production job {key}")
        if not job["title"].strip() or not job["scope"].strip():
            raise ValueError(f"Missing job scope for {key}")
        requirements = [name for name in job["requires"].split(",") if name]
        if len(requirements) != len(set(requirements)):
            raise ValueError(f"Duplicate dependency at {key}")
        jobs[key] = {**job, "requires": requirements, "parentReleaseGates": parents[job["parent"]]["gates"]}
    if {job["parent"] for job in jobs.values()} != parents.keys():
        raise ValueError("Some release-plan packets have no production jobs")
    # The whole-atlas audit cannot silently leave a subpacket out of the checked coverage.
    coverage = jobs["ATLAS-COVERAGE"]["requires"]
    coverage.extend(key for key, job in jobs.items() if job["lane"] not in {"release", "future"} and key not in coverage)
    order, visiting, visited = [], set(), set()

    def visit(key):
        if key in visited:
            return
        if key not in jobs or key in visiting:
            raise ValueError(f"Missing or circular dependency at {key}")
        visiting.add(key)
        for dependency in jobs[key]["requires"]:
            visit(dependency)
        visiting.remove(key)
        visited.add(key)
        order.append(key)

    for key in jobs:
        visit(key)
    return jobs, order


def verified_reference(name):
    relative = Path(name)
    if relative.is_absolute() or relative.drive:
        raise ValueError(f"Use an Anatomy-relative evidence path: {name}")
    path = (ROOT / relative).resolve(strict=True)
    if not path.is_file() or not path.is_relative_to(ROOT):
        raise ValueError(f"Invalid evidence path: {name}")
    return {"path": relative.as_posix(), "sha256": hash_file(path)}


def verified_assets(records):
    assets = []
    seen = set()
    for record in records:
        uri, member = record["id"], record["memberKey"]
        if not uri.startswith(PREFIX) or re.search(r"[\s<>]", uri) or uri in seen:
            raise ValueError(f"Invalid asset identity: {uri}")
        bundle, leaf = (verified_reference(record[key]["path"]) for key in ("bundle", "leaf"))
        if bundle != record["bundle"] or leaf != record["leaf"]:
            raise ValueError(f"Asset digest mismatch: {uri}")
        if not bundle["path"].endswith(".hmc") or not leaf["path"].endswith(".10d"):
            raise ValueError(f"Unexpected asset format: {uri}")
        if not member.startswith("outputs/") or ".." in member.split("/") or not member.endswith(".10d"):
            raise ValueError(f"Invalid member: {member}")
        seen.add(uri)
        assets.append({"id": uri, "bundle": bundle, "leaf": leaf, "memberKey": member})
    return assets


def snapshot(definitions, ordered, activity):
    if activity["schema"] != "qualia.anatomy.production-activity/v1":
        raise ValueError("Unsupported activity schema")
    records = activity["jobs"]
    if records.keys() - definitions.keys():
        raise ValueError("Activity contains an undefined production job")
    result = {}
    for key in ordered:
        entry = dict(definitions[key])
        record = records.get(key, {})
        state = record.get("state")
        waiting = [
            dep for dep in entry["requires"]
            if result[dep]["state"] != "reviewed-draft"
            or (key == "ATLAS-COVERAGE" and result[dep].get("nativeAuthoring") == "rework")
        ]
        if record:
            if state not in ACTIVE or not record.get("detail", "").strip():
                raise ValueError(f"Invalid or unexplained activity for {key}")
            if "nativeAuthoring" in record and record["nativeAuthoring"] not in {"verified", "rework"}:
                raise ValueError(f"Invalid native authoring status at {key}")
            evidence = [verified_reference(path) for path in record.get("evidence", [])]
            producer, reviewer = record.get("producer"), record.get("reviewer")
            if state in {"reviewed-draft", "partial"} and (not evidence or not producer or not reviewer or producer == reviewer):
                raise ValueError(f"{key} needs evidence and a distinct reviewer")
            if state == "partial" and any(not record.get(field) for field in ("verifiedScope", "openScope")):
                raise ValueError(f"{key} needs both reviewed and outstanding scope")
            assets = verified_assets(record.get("verifiedAssets", ()))
            candidates = verified_assets(record.get("candidateAssets", ()))
            if assets and state not in {"partial", "reviewed-draft"}:
                raise ValueError(f"{key} has asset receipts without supervisory review")
            # A regional draft handoff can coexist with individually scoped new candidates.
            if candidates and (state not in {"partial", "rework", "blocked", "reviewed-draft"}
                               or (state == "reviewed-draft" and not record.get("openScope"))):
                raise ValueError(f"{key} has candidate assets without an open review scope")
            if state in {"running", "reviewed-draft"} and waiting:
                raise ValueError(f"{key} requires draft handoff from {waiting}")
            entry.update(record, evidence=evidence)
            if assets:
                entry["verifiedAssets"] = assets
            if candidates:
                entry["candidateAssets"] = candidates
        else:
            if entry["lane"] == "future":
                state = "future"
            elif entry["lane"] == "release":
                state = "pending-release-review"
            else:
                state = "waiting" if waiting else "ready"
        entry.update(state=state, waitingOn=waiting, uri=PREFIX + "job:" + key)
        result[key] = entry
    coverage = read_json(COVERAGE)
    return {
        "schema": "qualia.anatomy.production-queue/v1",
        "revision": activity["revision"],
        "coverageGraph": verified_reference(COVERAGE.relative_to(ROOT).as_posix()),
        "coverageRecordCounts": coverage["counts"],
        "releasePlan": verified_reference(RELEASE_PLAN.relative_to(ROOT).as_posix()),
        "jobDefinitions": verified_reference(DEFINITIONS.relative_to(ROOT).as_posix()),
        "counts": dict(sorted(Counter(entry["state"] for entry in result.values()).items())),
        "jobs": list(result.values()),
    }


def write_graph(path, queue):
    def line(node, predicate, value, iri=False):
        term = f"<{value}>" if iri else json.dumps(value, ensure_ascii=False)
        return f"<{node}> a:{predicate} {term} .\n"

    with path.open("x", encoding="utf-8", newline="\n") as out:
        out.write(f"@prefix a: <{VOCABULARY}> .\n")
        for entry in queue["jobs"]:
            node = entry["uri"]
            out.write(f"<{node}> a a:ProductionPacket .\n")
            out.write(line(node, "subPacketOf", PREFIX + "packet:" + entry["parent"], True))
            for key in ("id", "title", "lane", "scope", "state", "detail", "producer", "reviewer", "nativeAuthoring"):
                if key in entry:
                    out.write(line(node, key, entry[key]))
            for dependency in entry["requires"]:
                out.write(line(node, "requiresPacket", PREFIX + "job:" + dependency, True))
            for dependency in entry["waitingOn"]:
                out.write(line(node, "waitingOnPacket", PREFIX + "job:" + dependency, True))
            for gate in entry["parentReleaseGates"]:
                out.write(line(node, "parentReleaseGate", gate))
            for item in entry.get("verifiedScope", ()):
                out.write(line(node, "verifiedScope", item))
            for item in entry.get("openScope", ()):
                out.write(line(node, "openScope", item))
            for field, link, suffix in (("verifiedAssets", "hasVerifiedAsset", "asset"),
                                        ("candidateAssets", "hasCandidateAsset", "candidate")):
                for index, asset in enumerate(entry.get(field, ()), 1):
                    identifier = f"{node}:{suffix}:{index}"
                    out.write(line(node, link, identifier, True))
                    out.write(line(identifier, "assetId", asset["id"], True))
                    out.write(line(identifier, "memberKey", asset["memberKey"]))
                    for kind in ("bundle", "leaf"):
                        out.write(line(identifier, kind + "Path", asset[kind]["path"]))
                        out.write(line(identifier, kind + "Sha256", asset[kind]["sha256"]))
            for index, evidence in enumerate(entry.get("evidence", ()), 1):
                identifier = f"{node}:evidence:{index}"
                out.write(line(node, "hasEvidence", identifier, True))
                out.write(line(identifier, "filePath", evidence["path"]))
                out.write(line(identifier, "sha256", evidence["sha256"]))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("activity", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    definitions, order = inputs()
    queue = snapshot(definitions, order, read_json(args.activity))
    args.output.mkdir(parents=True, exist_ok=False)
    with (args.output / "queue.json").open("x", encoding="utf-8", newline="\n") as handle:
        json.dump(queue, handle, ensure_ascii=False, indent=2)
        handle.write("\n")
    write_graph(args.output / "queue.n3", queue)
    print(f"{len(queue['jobs'])} jobs", dict(queue["counts"]))


if __name__ == "__main__":
    main()
