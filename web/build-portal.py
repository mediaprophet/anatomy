# Copyright (c) 2026 Timothy Charles Holborn Â· CC BY-NC-ND 4.0 Â· https://creativecommons.org/licenses/by-nc-nd/4.0/
"""Build the Medical Atlas reader from pinned QualiaDB sources and its native WebGL2 update."""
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
PARITY_OVERLAY_SHA256 = "e725e881b3af93ad56f8af9624c62cbe63c1fc7f3a9abeaeb30fc5db2327dacb"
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


def build(repository, output, target_cache=None):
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
        overlay = Path(__file__).with_name("portal-webgl2-parity.patch").read_bytes().replace(b"\r\n", b"\n")
        if hashlib.sha256(overlay).hexdigest() != PARITY_OVERLAY_SHA256:
            raise ValueError("QualiaPortal WebGL2 source overlay digest differs")
        cwd = str(source).removeprefix("\\\\?\\")
        subprocess.run(["git", "apply", "--no-index", "--whitespace=nowarn", "-"],
                       input=overlay, cwd=cwd, check=True)
        target = target_cache.resolve() if target_cache else temp / "target"
        env = {**os.environ, "CARGO_TARGET_DIR": str(target).removeprefix("\\\\?\\"),
               "RUSTFLAGS": '-C target-feature=+simd128 --cfg getrandom_backend="wasm_js"'}
        subprocess.run(["cargo", "build", "--locked", "--release", "--target", "wasm32-unknown-unknown",
                        "-p", "qualia-core-db", "--no-default-features", "--features", "portal"],
                       cwd=cwd, env=env, check=True)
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
        manifest = {"revision": REVISION, "sourceOverlaySha256": PARITY_OVERLAY_SHA256,
                    "copyright": "Copyright (c) 2026 Timothy Charles Holborn",
                    "license": "CC BY-NC-ND 4.0", "licenseUrl": "https://creativecommons.org/licenses/by-nc-nd/4.0/",
                    "files": {name: hashlib.sha256((output/name).read_bytes()).hexdigest() for name in entries}}
        (output / "runtime.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repository", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--target-cache", type=Path, help="Reuse Cargo build dependencies between local reader builds.")
    args = parser.parse_args()
    build(args.repository, args.output, args.target_cache)
