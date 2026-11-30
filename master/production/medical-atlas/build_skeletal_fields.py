"""Build create-only, evidence-linked skeletal surface field studies through Synth."""
import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from hashlib import sha256
import json
from pathlib import Path
import struct
import subprocess


HERE = Path(__file__).resolve().parent
BODY_IDS = {"01_Male": "male", "02_Female": "female"}


def digest(data):
    return sha256(data).hexdigest()


def resolution_for(triangles):
    # Synth charges n³ × (2 × triangle_count + 10) and enforces its own limit.
    return next(n for n in range(24, 7, -1) if n**3 * (2 * triangles + 10) <= 1_900_000_000)


def compact_obj(raw, output):
    # STL repeats the same position for every incident face. Reindex the
    # source losslessly so the mesh limit is based on distinct positions.
    positions, faces = {}, []
    for i in range(84, len(raw), 50):
        face = []
        for coordinate in struct.iter_unpack("<3f", raw[i + 12:i + 48]):
            face.append(positions.setdefault(coordinate, len(positions) + 1))
        faces.append(face)
    with output.open("x", encoding="utf-8") as handle:
        for coordinate in positions:
            handle.write("v {} {} {}\n".format(*coordinate))
        for face in faces:
            handle.write("f {} {} {}\n".format(*face))


def build(row, synth, cache, run, recipes):
    source = cache / row["sourceMember"]
    data = source.read_bytes()
    triangles = struct.unpack_from("<I", data, 80)[0]
    if not triangles or len(data) != 84 + 50 * triangles:
        raise ValueError(f"Invalid binary STL: {source}")
    resolution = resolution_for(triangles)
    stem = run / row["specimen"] / row["element"]
    stem.parent.mkdir(exist_ok=True)
    package = stem.with_suffix(".hmc")
    kind = "stl"
    if triangles * 3 > 200_000:
        source = stem.with_suffix(".obj")
        compact_obj(data, source)
        kind = "obj"
    process = subprocess.run(
        [str(synth), "produce", "--profile", "files", "--quality-profile", "production16",
         "--source", str(recipes[resolution, kind]), "--input", f"vertebra.{kind}", kind, str(source),
         "--out", str(package), "--export-dir", str(stem)],
        encoding="utf-8", capture_output=True, timeout=360,
    )
    if process.returncode:
        raise RuntimeError(process.stderr.strip() or process.stdout.strip() or f"Exit {process.returncode}")
    field = stem / "surface.sdf"
    out = field.read_bytes()
    magic, n = struct.unpack_from("<8sI", out)
    if magic != b"Q42SDF16" or n != resolution or len(out) != 36 + 4*n**3:
        raise ValueError("Unexpected field record")
    return {"id": row["id"], "status": "surface-field-candidate", "sourceSha256": digest(data),
            "sourceTriangles": triangles, "field": field.relative_to(run).as_posix(),
            "fieldBytes": len(out), "grid": n, "fieldSha256": digest(out),
            "replay": package.relative_to(run).as_posix(), "replaySha256": digest(package.read_bytes()),
            "retainedInputFormat": kind, "review": "pending anatomical and topological review"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--synth", required=True, type=Path)
    parser.add_argument("--catalog", required=True, type=Path, help="pinned BoneHub mesh-paths JSON")
    parser.add_argument("--cache", required=True, type=Path)
    parser.add_argument("--out", required=True, type=Path)
    parser.add_argument("--region", action="append", default=[])
    parser.add_argument("--exclude-region", action="append", default=[])
    parser.add_argument("--element", action="append", default=[])
    parser.add_argument("--jobs", default=6, type=int, choices=range(1, 17))
    args = parser.parse_args()

    run, cache, synth = args.out.resolve(), args.cache.resolve(), args.synth.resolve(strict=True)
    listings = json.loads(args.catalog.read_text(encoding="utf-8"))
    if len(listings) != 285 or len(set(listings)) != len(listings):
        parser.error("Expected the 285 unique rows from the pinned BoneHub revision")
    rows = []
    for path in listings:
        prefix, subject, region, filename = path.rsplit("/", 3)
        if prefix != "visible_human_3d_models/CT/Mesh" or subject not in BODY_IDS:
            parser.error(f"Unexpected source path: {path}")
        if args.region and region not in args.region:
            continue
        if region in args.exclude_region:
            continue
        specimen = BODY_IDS[subject]
        element = Path(filename).stem.lower().replace("_", "-")
        if args.element and element not in args.element:
            continue
        rows.append({"id": f"urn:qualia:anatomy:medical-atlas:{specimen}:{element}",
                     "sourceMember": f"{subject}/{region}/{filename}",
                     "specimen": specimen, "element": element})
    if not rows or len({r["id"] for r in rows}) != len(rows):
        parser.error("No source rows matched or rows have duplicate IDs")

    run.mkdir(parents=True, exist_ok=False)
    recipe_dir = run / "recipes"
    recipe_dir.mkdir()
    recipe = (HERE / "cervical-field-study.vibe").read_text(encoding="utf-8")
    recipes = {}
    for n in range(8, 25):
        for kind in ("stl", "obj"):
            path = recipe_dir / f"field-{n}-{kind}.vibe"
            source = recipe.replace("resolution: 24,", f"resolution: {n},")
            source = source.replace("vertebra.stl", f"vertebra.{kind}").replace('format: "stl"', f'format: "{kind}"')
            path.write_text(source, encoding="utf-8")
            recipes[n, kind] = path

    with (run / "ledger.jsonl").open("x", encoding="utf-8") as ledger:
        with ThreadPoolExecutor(max_workers=args.jobs) as executor:
            futures = {executor.submit(build, row, synth, cache, run, recipes): row for row in rows}
            failures = 0
            for count, future in enumerate(as_completed(futures), 1):
                try:
                    result = future.result()
                except Exception as exc:
                    result = {"id": futures[future]["id"], "status": "blocked", "reason": str(exc)}
                    failures += 1
                    print(f"{result['id']}: {result['reason']}", flush=True)
                ledger.write(json.dumps(result) + "\n")
                ledger.flush()
                if count % 10 == 0 or count == len(rows):
                    print(f"{count - failures}/{len(rows)} fields produced; {failures} blocked", flush=True)
    return int(bool(failures))


if __name__ == "__main__":
    raise SystemExit(main())
