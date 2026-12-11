# Copyright (c) 2026 Timothy Charles Holborn · CC BY-NC-ND 4.0 · https://creativecommons.org/licenses/by-nc-nd/4.0/
"""Assemble the Medical Atlas viewer with its verified optical companions and native reader."""
import argparse
import hashlib
import json
import re
from pathlib import Path
import shutil
from atlas_inventory import filesystem_path, verify

ROOT = filesystem_path(Path(__file__).resolve().parents[1])


def assemble(site, runtime):
    site = filesystem_path(site)
    runtime = filesystem_path(runtime)
    if any(site.is_relative_to(ROOT / name) for name in ("web", "master", "distribution", "devdocs")):
        raise ValueError("Assemble into a separate output directory")
    site.mkdir(parents=True, exist_ok=True)
    attrs = ' data-portal-shell="qualia-runtime/js/qualia-shell.js" data-bundle-delivery="offline"'
    for folder in (site, site / "web"):
        folder.mkdir(exist_ok=True)
        for src in (ROOT / "web").iterdir():
            if src.is_file() and src.suffix in (".js", ".css", ".html"):
                shutil.copyfile(src, folder / src.name)
        page = folder / "demo.html"
        page.write_text(page.read_text(encoding="utf8").replace('<html lang="en">', '<html lang="en"' + attrs + '>'), encoding="utf8")
    index = site / "index.html"
    index.write_text(index.read_text(encoding="utf8").replace('href="../', 'href="./').replace('src="../', 'src="./'), encoding="utf8")

    def omit(directory, names):
        relative = Path(directory).relative_to(ROOT)
        excluded = {n for n in names if n == "__pycache__" or n.startswith(".phase2-") or n.endswith((".pyc", ".poet-source.lock"))}
        if relative == Path("distribution/containers"):
            excluded.add("anatomy-atlas.hmc")
        if relative == Path("distribution/members"):
            excluded.add("atlas-master")
        if relative.is_relative_to("distribution"):
            excluded.update(n for n in names if n.endswith(".hmc"))
        return excluded

    for tree in ("distribution", "master", "devdocs"):
        shutil.copytree(ROOT / tree, site / tree, ignore=omit, dirs_exist_ok=True)
    shutil.copyfile(ROOT / "qapp.json", site / "qapp.json")
    if runtime != site / "qualia-runtime":
        shutil.copytree(runtime, site / "qualia-runtime", dirs_exist_ok=True)
    runtime_record = json.loads((site/"qualia-runtime/runtime.json").read_bytes())
    overlay = (ROOT/"web/portal-webgl2-parity.patch").read_bytes().replace(b"\r\n", b"\n")
    if runtime_record.get("sourceOverlaySha256") != hashlib.sha256(overlay).hexdigest():
        raise ValueError("The native reader does not match the Medical Atlas optical and cutaway build")
    for name, digest in runtime_record["files"].items():
        if hashlib.sha256((site/"qualia-runtime"/name).read_bytes()).hexdigest() != digest:
            raise ValueError("Runtime digest mismatch at " + name)
    print(json.dumps(verify(site, pages=True)))
    (site / ".nojekyll").touch()
    public_label = re.compile(r"production-wave-\d+|\bwave[ -]+(?:84|85)\b", re.IGNORECASE)
    total = 0
    for path in site.rglob("*"):
        if not path.is_file():
            continue
        if path.suffix.lower() == ".hmc":
            raise ValueError("Offline archive in Pages output: " + str(path.relative_to(site)))
        if path.suffix.lower() in {".html", ".js"} or path.name.lower() == "readme.md":
            if public_label.search(path.read_text(encoding="utf8")):
                raise ValueError("Internal production label in " + str(path.relative_to(site)))
        total += path.stat().st_size
    if total >= 1_000_000_000:
        raise ValueError(f"Pages artifact exceeds the site limit at {total} bytes")
    print(f"Pages viewer assembled and verified ({total} bytes)")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--runtime", required=True, type=Path)
    args = parser.parse_args()
    assemble(args.output, args.runtime)
