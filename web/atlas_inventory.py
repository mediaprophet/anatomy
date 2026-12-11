# Copyright (c) 2026 Timothy Charles Holborn · CC BY-NC-ND 4.0 · https://creativecommons.org/licenses/by-nc-nd/4.0/
"""Reopen the native inventory relative to a local site or Pages assembly."""
import argparse
import hashlib
import json
import math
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


def verify_package_files(site, base, item, prior_files, totals, pages=False):
    slug = item["assetId"].split(":")[-2]
    required = set(prior_files)
    extras = set(item["files"]) - required
    attachments = {"opticalField": slug + ".emf", "appearanceRegistration": "appearance-registration.q42"}
    if len(required) != 5 or required - item["files"].keys() or extras - attachments.keys():
        raise ValueError("Missing canonical files at " + item["assetId"])
    for role, ref in item["files"].items():
        old = prior_files.get(role)
        expected = base / (Path(old["path"]).name if old else attachments[role])
        if expected.as_posix() != ref["path"] or (old and old["sha256"] != ref["sha256"]):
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
            if role == "opticalField":
                totals["opticalFields"] += 1
            if role == "appearanceRegistration":
                totals["appearanceRegistrations"] += 1


def verify(site, pages=False):
    site = filesystem_path(site)
    atlas = site / "distribution/medical-atlas"
    def load(name):
        return json.loads((atlas / name).read_bytes())
    inventory = load("distribution-active-release.json")
    originals = {row["job"]: row for row in load("active-release.json")["jobs"]}
    jobs = inventory["jobs"]
    seen = set()
    totals = {"jobs": 0, "regionalComponents": 0, "nativeFiles": 0, "previews": 0,
              "opticalFields": 0, "appearanceRegistrations": 0, "sectionFrames": 0, "offlineArchivesOmitted": 0}
    if digest(atlas / "queue.q42") != QUEUE_SHA or inventory["queueSha256"] != QUEUE_SHA:
        raise ValueError("Medical Atlas queue digest differs")
    if len(originals) != 105 or len(jobs) != 105 or {row["job"] for row in jobs} != originals.keys():
        raise ValueError("Medical Atlas job inventory differs")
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
            verify_package_files(site, base, item, prior["files"], totals, pages)
            if "sectionFrame" in item:
                frame = item["sectionFrame"]
                if (frame["leafSha256"] != item["files"]["leaf"]["sha256"] or
                        frame["fieldSha256"] != item["files"]["field"]["sha256"]):
                    raise ValueError("Section frame belongs to different geometry at " + row["job"])
                bounds = frame["boundsM"]
                if (set(bounds) != {"min", "max"} or any(len(v) != 3 for v in bounds.values()) or
                        any(not (math.isfinite(lo) and math.isfinite(hi) and lo < hi)
                            for lo, hi in zip(bounds["min"], bounds["max"]))):
                    raise ValueError("Invalid physical section bounds at " + row["job"])
                for name, plane in frame["planes"].items():
                    normal, limits = plane["normal"], plane["rangeM"]
                    if (name not in {"sagittal", "coronal", "transverse"} or len(normal) != 3 or
                            not math.isclose(math.hypot(*normal), 1.0, abs_tol=1e-5) or len(limits) != 2 or
                            not all(map(math.isfinite, limits)) or not limits[0] < limits[1]):
                        raise ValueError("Invalid anatomical plane at " + row["job"])
                totals["sectionFrames"] += 1
            for key, stem in (("front", "front"), ("side", "side"), ("threeQuarter", "three-quarter")):
                ref = item["previews"][key]
                expected = base / "preview" / (stem + "-view-assumed.png")
                if ref["path"] != expected.as_posix() or digest(site / expected) != ref["sha256"]:
                    raise ValueError("Preview differs at " + ref["path"])
                totals["previews"] += 1
        totals["jobs"] += 1
        totals["regionalComponents"] += len(tiers)
    if totals["regionalComponents"] != 64 or totals["previews"] != 507:
        raise ValueError("Incomplete Medical Atlas constituency")
    return totals


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--site-root", type=Path, required=True)
    parser.add_argument("--pages", action="store_true")
    args = parser.parse_args()
    print(json.dumps(verify(args.site_root, args.pages)))
