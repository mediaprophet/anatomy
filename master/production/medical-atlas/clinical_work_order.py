"""Print a scoped work order using the existing atlas jobs and receipt chain."""

import argparse
import json
from pathlib import Path
import re

from packet_status import HERE, QUALIFIED, ROOT, digest, evaluate, project_file, read_json, verified_reference
from q42_sparql import (
    job_properties,
    list_jobs_from_vault,
    sibling_json,
    sibling_vault,
    verify_queue_parity,
)


DEFAULT_QUEUE = ROOT / "working/medical-atlas/production-wave-84/queue.json"
PROFILE_PATH = HERE / "clinical-swarm-profiles.json"
MANIFEST = HERE / "atlas-work-packets.json"
RECEIPTS = ROOT / "working/medical-atlas/packet-receipts"
SAFE_NAME = re.compile(r"[a-z0-9]+(?:[.-][a-z0-9]+)*")


def element_slice(coverage_reference, element_iris):
    if not element_iris:
        return []
    graph = project_file(ROOT, coverage_reference["path"])
    if digest(graph) != coverage_reference["sha256"]:
        raise ValueError("The queue's coverage graph has changed. Rebuild the queue snapshot.")
    requested = set(element_iris)
    if len(requested) != len(element_iris):
        raise ValueError("The work order contains duplicate element IRIs.")
    records = {
        entry["id"]: entry
        for entry in read_json(graph)["records"]
        if entry["id"] in requested and entry["kind"] != "Task"
    }
    unknown = requested - records.keys()
    if unknown:
        raise ValueError(f"Resolve these element IRIs before assignment: {', '.join(sorted(unknown))}")
    return [records[iri] for iri in element_iris]


def build_order(args):
    queue_path = Path(args.queue)
    if queue_path.suffix.lower() == ".q42":
        vault = queue_path
        if not args.job:
            jobs = list_jobs_from_vault(vault)
            return {
                "schema": "qualia.anatomy.clinical-work-order/v1",
                "source": "queue.q42",
                "vault": str(vault),
                "jobs": jobs,
            }
        props = job_properties(vault, args.job)
        if not props:
            raise ValueError(f"Unknown production job {args.job} in {vault}.")
        return {
            "schema": "qualia.anatomy.clinical-work-order/v1",
            "source": "queue.q42",
            "vault": str(vault),
            "job": {
                "id": args.job,
                "title": (props.get("a:title") or [None])[0],
                "state": (props.get("a:state") or [None])[0],
                "detail": (props.get("a:detail") or [None])[0],
                "scope": (props.get("a:scope") or [None])[0],
                "lane": (props.get("a:lane") or [None])[0],
                "nativeAuthoring": (props.get("a:nativeAuthoring") or [None])[0],
                "openScope": props.get("a:openScope", []),
            },
        }
    queue = read_json(queue_path)
    if queue.get("schema") != "qualia.anatomy.production-queue/v1":
        raise ValueError("Select an atlas production queue snapshot.")
    for key in ("releasePlan", "jobDefinitions"):
        verified_reference(queue[key], ROOT)
    packets, states = evaluate(read_json(MANIFEST), ROOT, RECEIPTS)
    jobs = {job["id"]: job for job in queue["jobs"]}
    if not args.job:
        return {"queueRevision": queue["revision"], "jobs": [
            {"id": job["id"], "packet": job["parent"], "title": job["title"],
             "jobState": job["state"], "releasePacketState": states[job["parent"]]["state"]}
            for job in jobs.values()
        ]}
    if args.job not in jobs:
        raise ValueError(f"Unknown production job {args.job}.")
    profiles = read_json(PROFILE_PATH)
    job = jobs[args.job]
    packet = packets[job["parent"]]
    roles = profiles["lanes"][job["lane"]]
    elements = element_slice(queue["coverageGraph"], args.element)
    identity = (args.wave, args.slug, args.revision)
    if any(identity) and not all(part and SAFE_NAME.fullmatch(part) for part in identity):
        raise ValueError("Supply --wave, --slug, and --revision together as safe lowercase names.")
    if all(identity) and job["lane"] == "anatomy" and not elements:
        raise ValueError("Pin at least one --element IRI before assigning an anatomy output path.")
    staging = f"{profiles['stagingRoot']}/{args.wave}/{job['id']}/{args.slug}/{args.revision}" if all(identity) else None
    return {
        "schema": "qualia.anatomy.clinical-work-order/v1",
        "intent": "Scoped engineering work order for coordinator assignment and independent review",
        "job": {key: job[key] for key in ("id", "title", "state", "detail", "scope", "lane", "requires", "waitingOn") if key in job},
        "queue": {"revision": queue["revision"], "sha256": digest(args.queue), "coverageGraph": queue["coverageGraph"]},
        "releasePacket": {"status": states[packet["id"]], "brief": packet["brief"], "inputs": packet.get("inputs", []),
                          "requiredGates": packet["gates"], "qualifiedHumanGates": sorted(QUALIFIED.intersection(packet["gates"])),
                          "prerequisites": [states[key] for key in packet["requires"]]},
        "elements": elements,
        "output": {"stagingDirectory": staging, "proposedDeliveryRoot": profiles["proposedDeliveryRoot"]},
        "plan": profiles["plan"], "hmcContract": profiles["hmcContract"], "handoff": roles,
        "instructionDigests": {name: digest(project_file(ROOT, profiles[name])) for name in ("plan", "hmcContract")},
        "coordinatorAcceptance": [
            "Confirm the frozen elements belong to this job and record reviewer, source digests, interfaces, thresholds and exact authorized write scope before assignment.",
            "Check accepted job interfaces and parent prerequisites for the specific promotion. Engineering and clinical decisions have separate receipts.",
            "Hash and independently review the outputs. Keep coverage, rework, evidence gaps and qualified sign-off attached to the exact element revision."
        ]
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--queue", type=Path, default=DEFAULT_QUEUE)
    parser.add_argument("--vault", type=Path, help="Sealed queue.q42 for NQuin48 SPARQL readback.")
    parser.add_argument("--verify-parity", action="store_true",
                        help="Compare queue.json job id/state/nativeAuthoring with synth.exe sparql --vault.")
    parser.add_argument("--job", help="A production job ID. Omit it to list jobs.")
    parser.add_argument("--element", action="append", default=[], help="An exact element IRI from the pinned graph. Repeat for a shard.")
    parser.add_argument("--wave")
    parser.add_argument("--slug")
    parser.add_argument("--revision")
    args = parser.parse_args()
    if args.verify_parity:
        try:
            json_path = sibling_json(args.queue)
            vault = args.vault or sibling_vault(args.queue)
            report = verify_queue_parity(json_path, vault)
        except (OSError, ValueError) as exc:
            parser.error(str(exc))
        print(json.dumps(report, ensure_ascii=False, indent=2))
        if not report["parity"]:
            raise SystemExit(2)
        return
    if not args.job and (args.element or args.wave or args.slug or args.revision):
        parser.error("A scoped assignment requires --job.")
    if args.vault and Path(args.queue).suffix.lower() != ".q42":
        args.queue = args.vault
    try:
        order = build_order(args)
    except (KeyError, OSError, ValueError) as exc:
        parser.error(str(exc))
    print(json.dumps(order, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
