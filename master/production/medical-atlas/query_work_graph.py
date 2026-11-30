"""Inspect an atlas element, its tasks, and linked teaching variants."""
import argparse
import json
from pathlib import Path

from q42_sparql import run_sparql

PREFIX = "urn:qualia:anatomy:medical-atlas:"


def query(graph, text, limit, status=None):
    records = graph["records"]
    terms = text.casefold()
    matches = [record for record in records if record["kind"] != "Task" and
               any(terms in value.casefold() for value in
                   (record["label"], record["id"].removeprefix(PREFIX)))]
    tasks = {}
    variants = {}
    for record in records:
        if record["kind"] == "Task" and (status is None or record["status"] == status):
            tasks.setdefault(record["element"], []).append({
                "task": record["taskCode"], "status": record["status"],
                "requires": [dependency.rsplit(":task:", 1)[-1] for dependency in record["requires"]],
            })
        if record["kind"] == "TeachingVariant":
            for affected in record.get("appliesTo", ()):
                variants.setdefault(affected, []).append(record["label"])
    results = [{
        "id": record["id"], "label": record["label"], "kind": record["kind"],
        "tasks": tasks.get(record["id"], []), "teachingVariants": variants.get(record["id"], []),
    } for record in matches if status is None or record["id"] in tasks]
    return {"matches": len(results), "elements": results[:limit]}


def query_vault(vault: Path, element: str, limit: int) -> dict:
    iri = element if element.startswith("urn:") or element.startswith("http") else None
    if iri is None:
        needle = element.casefold()
        payload = run_sparql(vault, "SELECT ?s ?p ?o WHERE { ?s a:id ?o }", limit=500)
        hits = []
        for row in payload.get("bindings") or []:
            subject = str(row.get("?s") or "")
            obj = str(row.get("?o") or "")
            if needle in subject.casefold() or needle in obj.casefold():
                hits.append(subject or obj)
        unique = list(dict.fromkeys(hits))[:limit]
        elements = []
        for hit in unique:
            props = run_sparql(vault, f"SELECT ?p ?o WHERE {{ <{hit}> ?p ?o }}", limit=200)
            elements.append({"id": hit, "bindings": props.get("bindings") or []})
        return {"source": "queue.q42", "vault": str(vault), "matches": len(unique), "elements": elements}
    props = run_sparql(vault, f"SELECT ?p ?o WHERE {{ <{iri}> ?p ?o }}", limit=max(limit, 50))
    return {
        "source": "q42",
        "vault": str(vault),
        "matches": 1 if props.get("bindings") else 0,
        "elements": [{"id": iri, "bindings": props.get("bindings") or []}],
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("graph", type=Path)
    parser.add_argument("element", help="part of an anatomical name or identifier")
    parser.add_argument("--status")
    parser.add_argument("--limit", type=int, default=10)
    parser.add_argument("--vault", type=Path, help="Sealed .q42 for synth.exe sparql --vault readback.")
    args = parser.parse_args()
    if args.limit < 1:
        parser.error("--limit must be at least 1")
    target = args.vault or args.graph
    try:
        if target.suffix.lower() == ".q42":
            result = query_vault(target, args.element, args.limit)
        else:
            graph = json.loads(args.graph.read_text(encoding="utf-8"))
            result = query(graph, args.element, args.limit, args.status)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, ensure_ascii=True, indent=2))
