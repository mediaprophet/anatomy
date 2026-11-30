# Copyright (c) 2026 Timothy Charles Holborn · CC BY-NC-ND 4.0 · https://creativecommons.org/licenses/by-nc-nd/4.0/
"""Reopen the native inventory relative to a local site or Pages assembly."""
import argparse
import hashlib
import json
import os
from pathlib import Path

QUEUE_SHA = "decb8a1d5bf18cc571260cb8b46da7bdf63daf5c322b6d686953bb1fa18d1cdb"


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def filesystem_path(value):
    path = str(Path(value).resolve())
    if os.name == "nt" and not path.startswith("\\\\?\\"):
        path = "\\\\?\\UNC\\" + path[2:] if path.startswith("\\\\") else "\\\\?\\" + path
    return Path(path)


def verify(site, pages=False):
    site = filesystem_path(site)
    atlas = site / "distribution/medical-atlas"
    def load(name):
        return json.loads((atlas / name).read_bytes())
    inventory = load("distribution-active-release.json")
    originals = {row["job"]: row for row in load("active-release.json")["jobs"]}
    jobs = inventory["jobs"]
    seen = set()
    totals = {"jobs": 0, "regionalComponents": 0, "nativeFiles": 0, "previews": 0, "offlineArchivesOmitted": 0}
    if digest(atlas / "queue.q42") != QUEUE_SHA or inventory["queueSha256"] != QUEUE_SHA:
        raise ValueError("Wave 84 queue digest differs")
    if len(originals) != 105 or len(jobs) != 105 or {row["job"] for row in jobs} != originals.keys():
        raise ValueError("Wave 84 job inventory differs")
    for row in jobs:
        original = originals[row["job"]]
        tiers = row["verifiedRegionalComponents"]
        previous = original.get("verifiedRegionalComponents", [])
        if len(tiers) != len(previous) or len(tiers) > 1:
            raise ValueError("Regional count differs at " + row["job"])
        for i, (item, prior) in enumerate(zip([row, *tiers], [original, *previous])):
            if item["assetId"] != prior["assetId"] or item["assetId"] in seen or item["memberKey"] != prior["memberKey"]:
                raise ValueError("Package identity differs at " + row["job"])
            seen.add(item["assetId"])
            slug, revision = item["assetId"].split(":")[-2:]
            folder = "regional-components" if i else "packages"
            base = Path("distribution/medical-atlas") / folder / (slug + "-" + revision)
            if item["files"].keys() != prior["files"].keys() or len(item["files"]) != 5:
                raise ValueError("Missing canonical files at " + row["job"])
            for role, ref in item["files"].items():
                old = prior["files"][role]
                expected = base / Path(old["path"]).name
                if expected.as_posix() != ref["path"] or old["sha256"] != ref["sha256"]:
                    raise ValueError("Distribution mapping differs at " + ref["path"])
                path = site / expected
                if pages and role == "bundle":
                    if path.exists():
                        raise ValueError("Offline archive in Pages output: " + ref["path"])
                    totals["offlineArchivesOmitted"] += 1
                else:
                    if path.stat().st_size != ref["bytes"] or digest(path) != ref["sha256"]:
                        raise ValueError("File digest differs at " + ref["path"])
                    totals["nativeFiles"] += 1
            for key, stem in (("front", "front"), ("side", "side"), ("threeQuarter", "three-quarter")):
                ref = item["previews"][key]
                expected = base / "preview" / (stem + "-view-assumed.png")
                if ref["path"] != expected.as_posix() or digest(site / expected) != ref["sha256"]:
                    raise ValueError("Preview differs at " + ref["path"])
                totals["previews"] += 1
        totals["jobs"] += 1
        totals["regionalComponents"] += len(tiers)
    if totals["regionalComponents"] != 64 or totals["previews"] != 507:
        raise ValueError("Incomplete Wave 84 constituency")
    return totals


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--site-root", type=Path, required=True)
    parser.add_argument("--pages", action="store_true")
    args = parser.parse_args()
    print(json.dumps(verify(args.site_root, args.pages)))
