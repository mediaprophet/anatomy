"""Query a sealed NQuin48 .q42 vault through synth.exe sparql --vault."""

from __future__ import annotations

import json
import subprocess
from pathlib import Path

SYNTH = Path(r"C:\github\synth\target-prod\debug\synth.exe")
JOB_IRI = "urn:qualia:anatomy:medical-atlas:job:{id}"


def run_sparql(vault: Path, query: str, limit: int = 500) -> dict:
    if not SYNTH.is_file():
        raise ValueError(f"synth.exe is missing at {SYNTH}")
    vault = Path(vault)
    if not vault.is_file():
        raise ValueError(f"Q42 vault is missing: {vault}")
    proc = subprocess.run(
        [
            str(SYNTH),
            "sparql",
            "--vault",
            str(vault),
            "--query",
            query,
            "--format",
            "json",
            "--limit",
            str(limit),
        ],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    if proc.returncode != 0:
        raise ValueError((proc.stderr or proc.stdout or "synth sparql failed").strip())
    payload = json.loads(proc.stdout)
    if not isinstance(payload, dict):
        raise ValueError("synth sparql did not return a JSON object")
    return payload


def _bindings(payload: dict) -> list[dict]:
    rows = payload.get("bindings") or []
    if not isinstance(rows, list):
        return []
    return [row for row in rows if isinstance(row, dict)]


def _cell(row: dict, *keys: str) -> str | None:
    for key in keys:
        value = row.get(key)
        if value is not None and value != "":
            return str(value)
    return None


def predicate_map(vault: Path, predicate: str, limit: int = 500) -> dict[str, list[str]]:
    query = f"SELECT ?s ?o WHERE {{ ?s {predicate} ?o }}"
    out: dict[str, list[str]] = {}
    for row in _bindings(run_sparql(vault, query, limit)):
        subject = _cell(row, "?s", "s")
        obj = _cell(row, "?o", "o")
        if subject and obj:
            out.setdefault(subject, []).append(obj)
    return out


def job_properties(vault: Path, job_id: str, limit: int = 500) -> dict[str, list[str]]:
    iri = JOB_IRI.format(id=job_id)
    query = f"SELECT ?p ?o WHERE {{ <{iri}> ?p ?o }}"
    out: dict[str, list[str]] = {}
    for row in _bindings(run_sparql(vault, query, limit)):
        pred = _cell(row, "?p", "p")
        obj = _cell(row, "?o", "o")
        if pred and obj:
            out.setdefault(pred, []).append(obj)
    return out


def list_jobs_from_vault(vault: Path) -> list[dict]:
    ids = predicate_map(vault, "a:id", limit=500)
    states = predicate_map(vault, "a:state", limit=500)
    natives = predicate_map(vault, "a:nativeAuthoring", limit=500)
    titles = predicate_map(vault, "a:title", limit=500)
    lanes = predicate_map(vault, "a:lane", limit=500)
    jobs = []
    for iri, values in sorted(ids.items()):
        job_id = values[0]
        jobs.append({
            "id": job_id,
            "iri": iri,
            "title": (titles.get(iri) or [None])[0],
            "lane": (lanes.get(iri) or [None])[0],
            "jobState": (states.get(iri) or [None])[0],
            "nativeAuthoring": (natives.get(iri) or [None])[0],
        })
    return jobs


def sibling_vault(queue: Path) -> Path:
    queue = Path(queue)
    if queue.suffix.lower() == ".q42":
        return queue
    return queue.with_suffix(".q42")


def sibling_json(queue: Path) -> Path:
    queue = Path(queue)
    if queue.suffix.lower() == ".json":
        return queue
    return queue.with_suffix(".json")


def verify_queue_parity(queue_json: Path, vault: Path) -> dict:
    data = json.loads(Path(queue_json).read_text(encoding="utf-8"))
    jobs = {job["id"]: job for job in data.get("jobs", [])}
    vault_ids = {}
    for iri, values in predicate_map(vault, "a:id", limit=500).items():
        vault_ids[values[0]] = iri
    vault_states = predicate_map(vault, "a:state", limit=500)
    vault_natives = predicate_map(vault, "a:nativeAuthoring", limit=500)
    missing_in_vault = sorted(set(jobs) - set(vault_ids))
    extra_in_vault = sorted(set(vault_ids) - set(jobs))
    mismatches = []
    for job_id, job in jobs.items():
        iri = vault_ids.get(job_id)
        if iri is None:
            continue
        json_state = job.get("state")
        vault_state = vault_states.get(iri, [])
        if json_state and json_state not in vault_state:
            mismatches.append({
                "id": job_id,
                "field": "state",
                "json": json_state,
                "vault": vault_state,
            })
        json_native = job.get("nativeAuthoring")
        if json_native:
            vault_native = vault_natives.get(iri, [])
            if json_native not in vault_native:
                mismatches.append({
                    "id": job_id,
                    "field": "nativeAuthoring",
                    "json": json_native,
                    "vault": vault_native,
                })
    return {
        "schema": "qualia.anatomy.queue-q42-parity/v1",
        "queueJson": str(Path(queue_json)),
        "vault": str(Path(vault)),
        "jobCountJson": len(jobs),
        "jobCountVault": len(vault_ids),
        "missingInVault": missing_in_vault,
        "extraInVault": extra_in_vault,
        "mismatches": mismatches,
        "parity": not missing_in_vault and not extra_in_vault and not mismatches,
        "synth": str(SYNTH),
    }
