# Copyright (c) 2026 Timothy Charles Holborn Â· CC BY-NC-ND 4.0 Â· https://creativecommons.org/licenses/by-nc-nd/4.0/
"""Build the Wave 84 browser runtime from the pinned QualiaDB sources."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import tarfile
import tempfile

REVISION = "8a8883bc17163d06063c26681a91cb13ce41fa73"
BINDGEN_VERSION = "0.2.129"
SHELL_FILES = ("qualia-shell.js", "ambient-viz.js", "qualia-debug.js", "wasm-fetch.js")


def bindgen():
    candidates = [shutil.which("wasm-bindgen")]
    if os.name == "nt" and "LOCALAPPDATA" in os.environ:
        for local in (Path(os.environ["LOCALAPPDATA"]), Path.home() / "AppData/Local"):
            candidates.extend((local / ".wasm-pack").glob("*/wasm-bindgen.exe"))
    for candidate in filter(None, candidates):
        version = subprocess.check_output([candidate, "--version"], text=True).strip()
        if version == "wasm-bindgen " + BINDGEN_VERSION:
            return candidate
    raise SystemExit("Install wasm-bindgen-cli 0.2.129 or use the matching wasm-pack cache.")


def build(repository, output):
    cli = bindgen()
    output = output.resolve()
    base = tempfile.gettempdir()
    if os.name == "nt":
        base = "\\\\?\\" + base
    with tempfile.TemporaryDirectory(prefix="anatomy-portal-", dir=base) as folder:
        temp = Path(folder)
        archive = temp / "sources.tar"
        paths = ["Cargo.toml", "Cargo.lock", ".cargo", "crates", "vendor", "core-ontologies",
                 "ontologies", "schemas", "resources", "data", "assets", "docs/js", "docs/shaders", "docs/vibe", "LICENSE"]
        with archive.open("wb") as writer:
            subprocess.run(["git", "-C", repository, "archive", REVISION, *paths], stdout=writer, check=True)
        source = temp / "src"
        with tarfile.open(archive) as stream:
            if os.name != "nt":
                stream.extractall(source, filter="data")
            else:
                for member in stream:
                    relative = Path(member.name)
                    if relative.is_absolute() or ".." in relative.parts or not (member.isdir() or member.isfile()):
                        raise ValueError(f"Unexpected archive entry {member.name}")
                    if member.isfile():
                        dst = source / relative
                        dst.parent.mkdir(parents=True, exist_ok=True)
                        with stream.extractfile(member) as src, dst.open("wb") as writer:
                            shutil.copyfileobj(src, writer)
        target = temp / "target"
        env = {**os.environ, "CARGO_TARGET_DIR": os.path.normpath(str(target))[4:] if os.name == "nt" else str(target),
               "RUSTFLAGS": '-C target-feature=+simd128 --cfg getrandom_backend="wasm_js"'}
        subprocess.run(["cargo", "build", "--locked", "--release", "--target", "wasm32-unknown-unknown",
                        "-p", "qualia-core-db", "--no-default-features", "--features", "portal"],
                       cwd=str(source)[4:] if os.name == "nt" else source, env=env, check=True)
        package = temp / "pkg"
        subprocess.run([cli, "--target", "web", "--out-name", "qualia", "--out-dir", package,
                        target / "wasm32-unknown-unknown/release/qualia_core_db.wasm"], check=True)
        for name in SHELL_FILES:
            (output / "js").mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source / "docs/js" / name, output / "js" / name)
        for name in ("qualia.js", "qualia_bg.wasm"):
            (output / "pkg/qualia").mkdir(parents=True, exist_ok=True)
            shutil.copyfile(package / name, output / "pkg/qualia" / name)
        shutil.copyfile(source / "LICENSE", output / "LICENSE")
        entries = [*("js/" + name for name in SHELL_FILES), "pkg/qualia/qualia.js", "pkg/qualia/qualia_bg.wasm", "LICENSE"]
        manifest = {"revision": REVISION, "copyright": "Copyright (c) 2026 Timothy Charles Holborn",
                    "license": "CC BY-NC-ND 4.0", "licenseUrl": "https://creativecommons.org/licenses/by-nc-nd/4.0/",
                    "files": {name: hashlib.sha256((output/name).read_bytes()).hexdigest() for name in entries}}
        (output / "runtime.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repository", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    build(args.repository, args.output)
