"""Validate and inspect the anatomy packet DAG and its local evidence receipts."""

import argparse
from collections import Counter
from hashlib import file_digest, sha256
import json
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
PACKET_ID = re.compile(r"[FARPX][0-9]{2}")
GATES = {"technical", "coverage", "provenance", "visual", "runtime", "anatomy", "clinical", "growth", "authorship"}
QUALIFIED = {"anatomy", "clinical", "growth"}


def read_json(path):
    with path.open(encoding="utf-8") as handle:
        return json.load(handle)


def project_file(root, value):
    if not isinstance(value, str) or not value:
        raise ValueError("expected a repository-relative file path")
    relative = Path(value)
    if relative.is_absolute() or relative.drive:
        raise ValueError(f"rooted path: {value}")
    candidate = (root / relative).resolve(strict=True)
    if not candidate.is_relative_to(root) or not candidate.is_file():
        raise ValueError(f"not a repository file: {value}")
    return candidate


def digest(path):
    with path.open("rb") as handle:
        return file_digest(handle, "sha256").hexdigest()


def get_packets(manifest, root):
    if manifest.get("schema") != "qualia.anatomy.packet-plan/v1":
        raise ValueError("unknown packet plan schema")
    packets = {}
    for packet in manifest["packets"]:
        key = packet["id"]
        if not PACKET_ID.fullmatch(key) or key in packets:
            raise ValueError(f"invalid or duplicate packet ID: {key}")
        for name in ("title", "deliverable", "scope"):
            if not isinstance(packet[name], str) or not packet[name].strip():
                raise ValueError(f"{key}: missing {name}")
        if not packet["gates"] or len(set(packet["gates"])) != len(packet["gates"]) or set(packet["gates"]) - GATES:
            raise ValueError(f"{key}: invalid receipt gates")
        if len(set(packet["requires"])) != len(packet["requires"]):
            raise ValueError(f"{key}: duplicate dependencies")
        project_file(root, packet["brief"])
        for item in packet.get("inputs", []):
            project_file(root, item)
        packets[key] = packet
    if not packets:
        raise ValueError("empty packet plan")

    ordered, visiting, visited = [], set(), set()

    def visit(key):
        if key in visiting:
            raise ValueError(f"cycle at {key}")
        if key in visited:
            return
        if key not in packets:
            raise ValueError(f"missing dependency: {key}")
        visiting.add(key)
        for dep in packets[key]["requires"]:
            visit(dep)
        visiting.remove(key)
        visited.add(key)
        ordered.append(key)

    for key in packets:
        visit(key)
    goals = manifest["releasePackets"]
    if not goals or len(set(goals)) != len(goals) or any(key not in packets for key in goals):
        raise ValueError("invalid release packet list")
    reachable = set(goals)
    for key in reversed(ordered):
        if key in reachable:
            reachable.update(packets[key]["requires"])
    orphaned = set(packets) - reachable
    if orphaned:
        raise ValueError(f"packets do not roll up to a release: {', '.join(sorted(orphaned))}")
    return packets, ordered


def definition_hash(packet, root):
    definition = {"packet": packet, "briefSha256": digest(project_file(root, packet["brief"])),
                  "inputs": {item: digest(project_file(root, item)) for item in packet.get("inputs", [])}}
    return sha256(json.dumps(definition, sort_keys=True, separators=(",", ":")).encode("utf-8")).hexdigest()


def verified_reference(item, root):
    path = project_file(root, item["path"])
    if path.stat().st_size == 0 or digest(path) != item["sha256"]:
        raise ValueError(f"empty or stale evidence: {item['path']}")


def evaluate(manifest, root, receipt_dir):
    packets, order = get_packets(manifest, root)
    out = {}
    for key in order:
        packet = packets[key]
        definition = definition_hash(packet, root)
        missing = [dep for dep in packet["requires"] if out[dep]["state"] != "accepted"]
        state = {
            "id": key, "title": packet["title"], "definitionSha256": definition,
            "state": "waiting" if missing else "ready", "waitingOn": missing,
        }
        out[key] = state
        receipt_path = receipt_dir / f"{key}.json"
        if not receipt_path.exists():
            continue
        try:
            receipt = read_json(receipt_path)
            if (receipt["schema"], receipt["packet"], receipt["definitionSha256"]) != (
                "qualia.anatomy.packet-receipt/v1", key, definition
            ):
                raise ValueError("stale or mismatched receipt definition")
            if receipt["status"] == "blocked":
                if not isinstance(receipt.get("reason"), str) or not receipt["reason"].strip():
                    raise ValueError("blocked receipt needs a concrete reason")
                state.update(state="blocked", detail=receipt["reason"])
                continue
            if receipt["status"] != "passed":
                raise ValueError("receipt status must be blocked or passed")
            if missing:
                raise ValueError(f"unaccepted prerequisites: {', '.join(missing)}")
            expected = {dep: out[dep]["receiptSha256"] for dep in packet["requires"]}
            if receipt["dependencyReceipts"] != expected:
                raise ValueError("stale dependency receipt hashes")
            producer = receipt["producer"]
            if not isinstance(producer, str) or not producer.strip():
                raise ValueError("missing producer")
            if not receipt["outputs"]:
                raise ValueError("missing outputs")
            for item in receipt["outputs"]:
                verified_reference(item, root)
            checks = receipt["checks"]
            if set(checks) != set(packet["gates"]):
                raise ValueError("receipt does not match the packet gates")
            for gate, check in checks.items():
                verified_reference(check, root)
                reviewer = check["reviewer"]
                if not isinstance(reviewer, str) or not reviewer.strip() or reviewer.strip().casefold() == producer.strip().casefold():
                    raise ValueError(f"{gate}: no distinct reviewer")
                if check["result"] != "passed":
                    raise ValueError(f"{gate}: gate did not pass")
                if gate in QUALIFIED and check["reviewerKind"] != "qualified-human":
                    raise ValueError(f"{gate}: an attributable qualified human review is required")
            state.update(state="accepted", receiptSha256=digest(receipt_path))
        except (OSError, TypeError, ValueError, KeyError) as exc:
            state.update(state="invalid", detail=str(exc))
    return packets, out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", type=Path, default=HERE / "atlas-work-packets.json")
    parser.add_argument("--receipts", type=Path, default=ROOT / "working/medical-atlas/packet-receipts")
    view = parser.add_mutually_exclusive_group()
    view.add_argument("--next", action="store_true", help="show packets ready for assignment")
    view.add_argument("--packet", help="show a packet definition and its checked status")
    args = parser.parse_args()

    manifest = read_json(args.manifest)
    packets, states = evaluate(manifest, ROOT, args.receipts)
    if args.packet:
        if args.packet not in packets:
            parser.error(f"unknown packet: {args.packet}")
        report = {"packet": packets[args.packet], "status": states[args.packet]}
    else:
        counts = dict(sorted(Counter(state["state"] for state in states.values()).items()))
        report = {"counts": counts, "releaseReady": all(
            states[key]["state"] == "accepted" for key in manifest["releasePackets"]
        ), "packets": [state for state in states.values() if not args.next or state["state"] == "ready"]}
    print(json.dumps(report, indent=2, ensure_ascii=True))
    return int(any(state["state"] == "invalid" for state in states.values()))


if __name__ == "__main__":
    raise SystemExit(main())
