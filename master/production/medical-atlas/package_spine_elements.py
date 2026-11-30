"""Package previously verified Synth spine leaves as independently updatable HMCs."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import json
from pathlib import Path
import re
import subprocess

from author_cervical_hmc import LEVELS as CERVICAL_LEVELS
from author_thoracic_hmc import LEVELS as THORACIC_LEVELS


LABEL = re.compile(r"[ct][1-9][0-9]?")
ATLAS = "urn:qualia:anatomy:medical-atlas:"


def digest(path):
    with path.open("rb") as stream:
        return sha256(stream.read()).hexdigest()


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def write_json(path, value):
    with path.open("x", encoding="utf-8", newline="\n") as stream:
        json.dump(value, stream, ensure_ascii=False, indent=2)
        stream.write("\n")


def source_record(root, level):
    if level in CERVICAL_LEVELS:
        region, revision = "cervical", "v3"
    elif level in THORACIC_LEVELS:
        region, revision = "thoracic", "v1"
    else:
        raise ValueError(f"Unrecognized spine level {level}")

    study = root / f"{region}-hmc-{revision}"
    exports = study / f"{region}-spine"
    topology = {item["name"]: item for item in read_json(study / f"{region}-topology.json")}
    anatomy = {"foramina": {}, "surfaceLandmarksCm": {}, "terminologyReferences": []}
    if region == "cervical":
        parameters = CERVICAL_LEVELS[level]
        x, z = parameters[8:10]
        anatomy["foramina"] = {
            "vertebral": [0, parameters[5]],
            "left-transverse": [x, z],
            "right-transverse": [-x, z],
        }
    else:
        parts = read_json(exports / "thoracic-landmarks.json")["parts"]
        anatomy["foramina"]["vertebral"] = parts[level]["canalAxisXzCm"]
        anatomy["surfaceLandmarksCm"] = parts[level]["surfaceLandmarksCm"]
        anatomy["terminologyReferences"] = [
            {"iri": record["iri"], "label": record["label"], "vaultSha256": record["vaultSha256"]}
            for record in read_json(study / "terminology.json")["terms"] if record["key"] == level
        ]
    return revision, exports, topology[f"{level}.10d"], anatomy


def invoke(synth, arguments):
    result = subprocess.run([str(synth), *arguments], capture_output=True, encoding="utf-8",
                            errors="replace", timeout=180, check=False)
    if result.returncode:
        raise RuntimeError(f"Synth exit {result.returncode}: {result.stdout}\n{result.stderr}")


def pack(synth, workspace, output, level):
    if not LABEL.fullmatch(level):
        raise ValueError(f"Invalid level ID {level}")
    revision, exports, topology, anatomy = source_record(workspace, level)
    folder = output / ("vertebra-" + level) / "adult-reference" / revision
    folder.mkdir(parents=True, exist_ok=False)
    leaf = exports / f"{level}.10d"
    surface = exports / "authoring" / f"{level}-surface.vibe"
    contract = exports / "authoring" / f"{level}-license-contract.json"
    if not topology["passed"] or digest(leaf) != topology["sha256"]:
        raise RuntimeError(f"Previously verified topology does not match {leaf}")
    if read_json(contract)["asset_id"] != ATLAS + ("cervical" if level.startswith("c") else "thoracic") + f":{revision}:{level}":
        raise RuntimeError(f"Unexpected provenance identity for {leaf}")

    files = {
        "geometry.10d": ("10d", leaf),
        "authoring/surface.vibe": ("vibe", surface),
        "authoring/license-contract.json": ("json", contract),
        "element.json": ("json", folder / "element.json"),
    }
    manifest = {
        "schema": "qualia.anatomy.element-package/v1",
        "concept": ATLAS + level,
        "revision": revision,
        "displayName": level.upper() + " vertebra",
        "variant": "representative-adult",
        "applicability": "Sex-specific body registration and applicability await review",
        "units": "cm",
        "axisConvention": ["left", "superior", "anterior"],
        "foramenAxesXzCm": anatomy["foramina"],
        "surfaceLandmarksCm": anatomy["surfaceLandmarksCm"],
        "terminologyReferences": anatomy["terminologyReferences"],
        "reviewState": {"meshTopology": "verified", "fieldOnly": "blocked", "anatomy": "expert-review-open"},
        "members": [{"key": "outputs/" + key, "sha256": digest(path)} for key, (_, path) in files.items()
                    if key != "element.json"],
    }
    write_json(folder / "element.json", manifest)
    recipe = folder / "element.vibe"
    rows = [f'    {{key:"{key}",kind:"{kind}",input:"{key}"}}' for key, (kind, _) in files.items()]
    recipe.write_text("let mut asset = {files:[\n" + ",\n".join(rows) + "\n]};\n", encoding="utf-8")
    hmc = folder / "element.hmc"
    replay = folder / "reopened.hmc"
    arguments = ["produce", "--profile", "files", "--quality-profile", "production16", "--source", str(recipe)]
    for key, (kind, path) in files.items():
        arguments += ["--input", key, kind, str(path)]
    invoke(synth, arguments + ["--out", str(hmc)])
    invoke(synth, ["produce", "--reopen", str(hmc), "--out", str(replay), "--export-dir", str(folder / "contents")])
    if digest(hmc) != digest(replay):
        raise RuntimeError(f"Reopened HMC differs for {level}")
    for key, (_, path) in files.items():
        if digest(path) != digest(folder / "contents" / key):
            raise RuntimeError(f"Reopened member {level}/{key} differs")
    replay.unlink()

    return {
        "elementId": ATLAS + level,
        "revision": revision,
        "variant": manifest["variant"],
        "bundleUri": hmc.relative_to(output).as_posix(),
        "bundleSha256": digest(hmc),
        "memberKey": "outputs/geometry.10d",
        "leafSha256": digest(leaf),
        "placementStatus": "adult body placement pending review",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("synth", type=Path)
    parser.add_argument("workspace", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("levels", nargs="*")
    args = parser.parse_args()
    levels = args.levels or [*CERVICAL_LEVELS, *THORACIC_LEVELS]
    if len(set(levels)) != len(levels):
        parser.error("Levels must be unique")
    args.output.mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(max_workers=3) as workers:
        results = list(workers.map(lambda level: pack(args.synth, args.workspace, args.output, level), levels))
    write_json(args.output / "element-index.json", {
        "schema": "qualia.anatomy.element-index/v1",
        "scope": "Independent verified package members; adult assembly placements are unresolved",
        "elements": results,
    })
    print(f"Produced and deterministically reopened {len(results)} independent HMCs.")


if __name__ == "__main__":
    main()
