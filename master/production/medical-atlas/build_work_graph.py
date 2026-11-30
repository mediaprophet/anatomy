"""Build reproducible JSON and N3 anatomy work graphs from pinned source manifests."""
import argparse
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import re
import struct


PREFIX = "urn:qualia:anatomy:medical-atlas:"
VOCAB = "https://schema.qualiadb.org/medical-atlas#"
BONEHUB = "https://huggingface.co/datasets/BoneHub/visible-human-3d-models/resolve/"
REVISION = "9cdfccfc74a42ea657c2adf055513e6371239f49"
HRA_PUBLISHER = "https://humanatlas.io/3d-reference-library"
HERE = Path(__file__).resolve().parent
MASTER = HERE.parents[1]
BODIES = {"01_Male": "male", "02_Female": "female", "m": "male", "f": "female"}
HRA_SYSTEMS = {
    "blood-vasculature": "circulatory", "brain": "nervous", "eye": "sensory",
    "fallopian-tube": "reproductive", "heart": "circulatory", "kidney": "urinary",
    "large-intestine": "digestive", "larynx": "respiratory", "liver": "digestive",
    "lung": "respiratory", "lymph-node": "immune_lymphatic", "main-bronchus": "respiratory",
    "mammary-gland": "reproductive", "mouth": "digestive", "ovary": "reproductive",
    "pancreas": "exocrine", "pelvis": "skeletal", "placenta-full-term": "reproductive",
    "prostate": "reproductive", "skin": "integumentary", "small-intestine": "digestive",
    "spinal-cord": "nervous", "spleen": "immune_lymphatic", "thymus": "immune_lymphatic",
    "trachea": "respiratory", "ureter": "urinary", "urinary-bladder": "urinary",
    "uterus": "reproductive",
}

TASKS = {
    "terminology": [],
    "evidence": [],
    "register-frame": ["evidence"],
    "author-field": ["register-frame"],
    "check-field": ["author-field"],
    "bind-landmarks": ["terminology", "check-field"],
    "section-and-layers": ["check-field"],
    "condition-relations": ["terminology", "bind-landmarks"],
    "variant-and-scaling": ["check-field", "bind-landmarks"],
    "joint-constraints": ["register-frame", "bind-landmarks"],
    "author-motion": ["joint-constraints"],
    "validate-motion": ["author-motion"],
    "author-variant": ["register-frame", "condition-relations"],
    "review": ["terminology", "evidence"],
}
GEOMETRY = ["register-frame", "author-field", "check-field", "bind-landmarks",
            "section-and-layers", "condition-relations", "variant-and-scaling"]


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def slug(label):
    return re.sub(r"[^a-z0-9]+", "-", label.lower()).strip("-")


def glb_metadata(path):
    with path.open("rb") as stream:
        magic, version, total, size, kind = struct.unpack("<4s4I", stream.read(20))
        if magic != b"glTF" or version != 2 or total != path.stat().st_size or kind != 0x4E4F534A:
            raise ValueError(f"Invalid GLB 2 source: {path.name}")
        if size > min(total - 20, 20_000_000):
            raise ValueError(f"Unbounded JSON chunk: {path.name}")
        return json.loads(stream.read(size))


class WorkGraph:
    def __init__(self):
        self.nodes = {}

    def add(self, key, label, kind, **fields):
        iri = PREFIX + key
        record = {"id": iri, "label": label, "kind": kind, **fields}
        if iri in self.nodes:
            raise ValueError(f"Duplicate resource {iri}")
        self.nodes[iri] = record
        return iri

    def structure(self, key, label, kind, **fields):
        return self.add(key, label, kind, **fields)

    def tasks(self, iri, codes, progress=None):
        progress = progress or {}
        for code in dict.fromkeys(["terminology", "evidence", *codes, "review"]):
            state = progress.get(code, "todo")
            if code == "evidence" and self.nodes[iri].get("source"):
                state = progress.get(code, "source-identified")
            predecessors = TASKS[code]
            if code == "review":
                predecessors = [task for task in dict.fromkeys(["terminology", "evidence", *codes])
                                if task != "review"]
            self.add(
                iri.removeprefix(PREFIX) + ":task:" + code, code.replace("-", " "), "Task",
                element=iri, taskCode=code, status=state,
                requires=[iri + ":task:" + requirement for requirement in predecessors],
            )


def ingest_bones(graph, cache, listings, receipts):
    for member in listings:
        _, body, region, filename = member.rsplit("/", 3)
        specimen = BODIES[body]
        element = slug(Path(filename).stem)
        segments = element.replace("vertebra-", "", 1).upper()
        key = f"{specimen}:{element}"
        path = cache / "bonehub-9cdfccfc" / body / region / filename
        source = BONEHUB + REVISION + "/" + member
        label = f"{segments} vertebra" if element.startswith("vertebra-") else element.replace("-", " ").capitalize()
        record = receipts.get(PREFIX + key)
        asset = {"fieldStatus": record["status"]} if record else {}
        if record and record["status"] == "surface-field-candidate":
            asset.update(fieldSha256=record["fieldSha256"], fieldGrid=record["grid"],
                         candidatePath=record["candidatePath"])
        if path.is_file():
            asset["sourceSha256"] = sha256(path.read_bytes()).hexdigest()
        if "sourceSha256" in asset and record and record.get("sourceSha256") not in (None, asset["sourceSha256"]):
            raise ValueError(f"Field derived from a different source: {key}")
        iri = graph.structure(key, label, "SpecimenBone", specimen=specimen,
                              bodyContext="adult-reference",
                              source=source, license="CC-BY-4.0", sourceRevision=REVISION,
                              system=[PREFIX+"system:skeletal"], region=region, **asset)
        graph.tasks(iri, GEOMETRY, {
            "evidence": "source-cached" if path.is_file() else "source-identified",
            "author-field": record["status"] if record else "todo",
        })
        if element in ("vertebra-c1", "vertebra-c2"):
            graph.nodes[iri]["earlierStudy"] = PREFIX + specimen + "-" + segments.lower()


def ingest_hra(graph, cache, urls, receipts):
    for url in urls:
        match = re.fullmatch(
            r"https://cdn\.humanatlas\.io/digital-objects/ref-organ/([^/]+)/([^/]+)/assets/(3d-.+?-([mf])-(.+)\.glb)",
            url,
        )
        if not match:
            raise ValueError(f"Unrecognized HRA reference: {url}")
        _, version, filename, sex, token = match.groups()
        base = re.sub(r"-(l|r)$", "", token)
        specimen = BODIES[sex]
        key = f"hra:{specimen}:{token}:{version}"
        system = PREFIX + "system:" + HRA_SYSTEMS[base]
        path = cache / "hra-refs" / filename
        # The source's female catalog label does not place a delivered placenta
        # in the adult female baseline. Propagate gestational context to its nodes.
        body_context = "placenta-cord-membranes" if base == "placenta-full-term" else "adult-reference"
        provenance = {"source": url, "license": "CC-BY-4.0", "specimen": specimen,
                      "bodyContext": body_context,
                      "sourceRevision": version, "system": [system], "publisher": HRA_PUBLISHER}
        if path.is_file():
            provenance["sourceSha256"] = sha256(path.read_bytes()).hexdigest()
        parent = graph.structure(key, token.replace("-", " ").capitalize(), "ReferenceOrgan", **provenance)
        graph.tasks(parent, GEOMETRY, {"evidence": "source-cached" if path.is_file() else "source-identified"})
        if not path.is_file():
            continue
        for index, node in enumerate(glb_metadata(path).get("nodes", [])):
            if "mesh" not in node:
                continue
            extra = node.get("extras", {})
            label = extra.get("label")
            if not label or label == "-":
                label = node.get("name") or f"Source mesh node {index}"
            fields = dict(provenance)
            target = extra.get("representation_of")
            if isinstance(target, str) and re.fullmatch(r"https?://[^\s<>]+", target):
                fields["reportedOntologyIri"] = target
            component = f"{key}:node-{index}"
            receipt = receipts.get(PREFIX + component)
            if receipt:
                if receipt.get("sourceSha256") != provenance["sourceSha256"]:
                    raise ValueError(f"Component field derived from a different source: {component}")
                fields.update(fieldSha256=receipt["fieldSha256"], fieldGrid=receipt["grid"],
                              candidatePath=receipt["candidatePath"])
            iri = graph.structure(component, str(label), "ReferenceOrganComponent",
                                  partOf=parent, sourceNode=index, **fields)
            graph.tasks(iri, GEOMETRY, {"evidence": "source-cached",
                                       "author-field": receipt["status"] if receipt else "todo"})


def add_joints(graph, scope):
    def add(key, label, motion, participants=(), side=None):
        iri = graph.structure("joint:" + key, label, "Articulation",
                              source=scope["sources"]["joints"], motion=motion, side=side,
                              participants=list(participants), system=[PREFIX+"system:skeletal"])
        graph.tasks(iri, GEOMETRY + ["joint-constraints", "author-motion", "validate-motion"])
    for key, label, mode, motion in scope["jointGroups"]:
        for side in (("left", "right") if mode == "bilateral" else (None,)):
            add(key + ("-" + side if side else ""), label + (" (" + side + ")" if side else ""), motion, side=side)
    levels = [f"{region}{i}" for region, count in (("c", 7), ("t", 12), ("l", 5)) for i in range(1, count+1)]
    for upper, lower in zip(levels[1:], levels[2:] + ["s1"]):
        pair = f"{upper}-{lower}"
        bones = [PREFIX + "term:vertebra-" + level if level != "s1" else PREFIX + "term:sacrum"
                 for level in (upper, lower)]
        add(pair+"-disc", pair.upper()+" interbody articulation", "Level-specific load and motion coupling", bones)
        for side in ("left", "right"):
            add(pair+"-facet-"+side, pair.upper()+f" facet joint ({side})", "Facet glide within verified level constraints",
                bones, side)
    for side in ("left", "right"):
        for i in range(1, 13):
            add(f"costovertebral-{i}-{side}", f"Rib {i} joint of head ({side})", "Respiratory coupling", side=side)
            if i <= 10:
                add(f"costotransverse-{i}-{side}", f"Rib {i} costotransverse joint ({side})",
                    "Respiratory coupling", side=side)
            if i <= 7:
                add(f"sternocostal-{i}-{side}", f"Rib {i} sternocostal articulation ({side})",
                    "Respiratory coupling or limited motion, depending on level", side=side)
        for i in range(1, 6):
            for family, motion in (
                ("carpometacarpal", "Opposition and reposition for thumb; limited gliding and cupping for digits 2–5"),
                ("metacarpophalangeal", "Flexion/extension and side-specific abduction/adduction"),
                ("tarsometatarsal", "Limited gliding and arch coupling"),
                ("metatarsophalangeal", "Toe flexion/extension and supported abduction/adduction"),
            ):
                add(f"{family}-{i}-{side}", f"{family.capitalize()} joint {i} ({side})", motion, side=side)
            for region in ("hand", "foot"):
                for segment in (("single",) if i == 1 else ("proximal", "distal")):
                    add(f"{region}-ip-{i}-{segment}-{side}", f"{region.capitalize()} digit {i} {segment} IP ({side})",
                        "Flexion/extension", side=side)


def n3(graph):
    links = {"source", "publisher", "system", "partOf", "participants", "reportedOntologyIri",
             "element", "requires", "earlierStudy", "appliesTo"}
    def resource(iri):
        if iri.startswith(PREFIX):
            return "id:" + iri.removeprefix(PREFIX)
        return f"<{iri}>"

    yield f"@prefix a: <{VOCAB}> ."
    yield f"@prefix id: <{PREFIX}> ."
    yield "@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> ."
    for record in graph.nodes.values():
        properties = [f"a a:{record['kind']}", f"rdfs:label {json.dumps(record['label'], ensure_ascii=False)}"]
        for key, value in record.items():
            if key in ("id", "kind", "label") or value is None:
                continue
            terms = [resource(item) if key in links else json.dumps(item, ensure_ascii=False)
                     for item in (value if isinstance(value, list) else [value])]
            if terms:
                properties.append(f"a:{key} " + ", ".join(terms))
        yield f"{resource(record['id'])} " + " ; ".join(properties) + " ."


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", required=True, type=Path)
    parser.add_argument("--out", required=True, type=Path)
    parser.add_argument("--ledger", action="append", default=[], type=Path)
    parser.add_argument("--show", help="filter the printed work list by an element substring")
    args = parser.parse_args()
    scope = read_json(MASTER / "knowledge" / "medical-atlas-workstreams.json")
    systems = read_json(MASTER / "knowledge" / "system-map.json")["systems"]
    graph, receipts = WorkGraph(), {}
    for ledger in args.ledger:
        for line in ledger.read_text(encoding="utf-8").splitlines():
            entry = json.loads(line)
            if "field" in entry:
                entry["candidatePath"] = (ledger.parent / entry["field"]).relative_to(args.cache.parent).as_posix()
            receipts[entry["id"]] = entry
    for system in systems:
        system_id = system["id"]
        iri = graph.add("system:"+system_id, system["label"], "System", source=scope["sources"]["terminology"])
        graph.tasks(iri, [])
        for label in scope["subsystemElements"][system_id]:
            kind = "StructureCoverage"
            item = graph.structure(f"coverage:{system_id}:{slug(label)}", label, kind,
                                   source=scope["sources"]["terminology"], system=[iri])
            graph.tasks(item, GEOMETRY)
    for region, count in (("c",7),("t",12),("l",5)):
        for i in range(1,count+1):
            token = f"{region}{i}"
            iri = graph.structure("term:vertebra-"+token, f"{token.upper()} vertebra", "CanonicalStructure",
                                  system=[PREFIX+"system:skeletal"], source=scope["sources"]["terminology"])
            graph.tasks(iri, GEOMETRY)
    graph.structure("term:sacrum", "Sacrum", "CanonicalStructure",
                    system=[PREFIX+"system:skeletal"], source=scope["sources"]["terminology"])
    ingest_bones(graph, args.cache, read_json(args.cache / "bonehub-mesh-paths.json"), receipts)
    ingest_hra(graph, args.cache, read_json(args.cache / "hra-reference-urls.json"), receipts)
    add_joints(graph, scope)
    for parent, landmarks in scope["cervicalLandmarks"].items():
        for label in landmarks:
            iri = graph.structure(f"landmark:{parent}:{slug(label)}", label, "AnatomicalLandmark",
                                  partOf=PREFIX+"term:"+parent, source=scope["sources"]["joints"])
            graph.tasks(iri, ["register-frame", "author-field", "check-field", "bind-landmarks", "condition-relations"])
    for key, label, targets, note in scope["variants"]:
        applicable = [iri for iri in graph.nodes
                      if ":task:" not in iri and iri.rsplit(":", 1)[-1] in targets and
                      graph.nodes[iri]["kind"] in ("StructureCoverage", "CanonicalStructure")]
        if key == "gallstone-pancreatitis":
            applicable.extend(iri for iri, rec in graph.nodes.items()
                              if rec["kind"] == "ReferenceOrgan" and ":pancreas:" in iri)
        source_key = {
            "primary-sclerosing-cholangitis": "psc",
            "parotid-gland-inflammation": "salivary",
            "submandibular-gland-inflammation": "salivary",
        }.get(key, "biliary")
        iri = graph.structure("variant:"+key, label, "TeachingVariant", appliesTo=applicable, note=note,
                              source=scope["sources"][source_key])
        graph.tasks(iri, ["register-frame", "author-field", "check-field", "bind-landmarks",
                          "condition-relations", "author-variant"])
    for key, label in scope["adiposeCompartments"]:
        item = graph.structure("profile:adipose:"+key, label, "AdiposeCompartment", source=scope["sources"]["adipose"])
        graph.tasks(item, GEOMETRY + ["author-variant"])
    for key, label, note in (
        ("display-scale", "Display scale", "Zoom or unit conversion, with no change to the measured specimen."),
        ("body-proportion", "Calibrated body proportions", "Bind a separate profile and regenerate landmarks, interfaces and joint constraints."),
        ("local-deformation", "Local anatomical deformation", "Require separately sourced parameters, topology checks, and attachment preservation."),
        ("topology-augmentation", "Added or alternate structure", "Create a variant with explicit correspondence, parentage and graph changes."),
    ):
        item = graph.structure("modification:"+key, label, "ModificationProfile", note=note)
        graph.tasks(item, GEOMETRY + ["author-variant"])

    for record in graph.nodes.values():
        for dependency in record.get("requires", []):
            if dependency not in graph.nodes:
                raise ValueError(f"Missing dependency {dependency}")
    summary = dict(sorted(Counter(r["kind"] for r in graph.nodes.values()).items()))
    args.out.mkdir(parents=True, exist_ok=False)
    with (args.out / "work-graph.json").open("x", encoding="utf-8") as file:
        json.dump({"schema": "qualia.anatomy.work-graph/v1", "counts": summary,
                   "records": list(graph.nodes.values())}, file, indent=2, ensure_ascii=False)
        file.write("\n")
    with (args.out / "work-graph.n3").open("x", encoding="utf-8") as file:
        file.writelines(line+"\n" for line in n3(graph))
    print(json.dumps(summary, indent=2))
    if args.show:
        key = args.show.lower()
        for record in graph.nodes.values():
            if record["kind"] == "Task" and key in record["element"].lower():
                print(f"{record['element']} | {record['taskCode']} | {record['status']}")


if __name__ == "__main__":
    main()
