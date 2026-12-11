# Distribution

The Medical Atlas binds 559 assets (224 verified and 335 candidates) across 105 jobs. Each primary includes HOLO, SDFB, SKL2 and CBLD. All 64 upgraded jobs retain their independently verified regional preparations. The sealed queue contains 82,035 unique statements and resolves 235 historical identities. The engineering audit rehashed 10,891 receipt paths with zero mismatches. Qualified clinical review is pending.

Open the [viewer](../web/demo.html?lane=medical-atlas&job=CARD-HEART) or the [distribution inventory](medical-atlas/distribution-active-release.json). Paths in that inventory are relative to the **site root**, including the leading `distribution/`. The six copies of the sealed manifests and queue retain their original bytes and evidence paths.

The [visual assessment](medical-atlas/visual-quality-audit.json) records the findings from all 315 primary exterior views. It flags 101 preparations for geometry re-authoring. Four technical fixtures have acceptable geometry for their documented purpose.

The viewer reads `files.opticalField` and `files.appearanceRegistration` when a package supplies them. Both entries use the same site-relative path, byte count and SHA-256 format as the native geometry. Cutaway positions use the preparation’s metre coordinates. The viewer offers coordinate planes where anatomical orientation remains unverified.

| Location | Contents |
|---|---|
| `medical-atlas/packages/` | 105 primary preparations, each with five native files and three reviewed PNG views |
| `medical-atlas/regional-components/` | 64 retained preparations with their original identity, five native files and three corresponding PNG views |
| `medical-atlas/queue.q42` | Sealed queue with active identities, topological index commitments and historical lineage |
| `medical-atlas/publication-readiness-receipt.json` | File sizes, digests, viewer checks and publication limits |

The Personal Sanctuary Dyad (RT-PERSONAL) describes measured, reference and hypothesis evidence. Wellfair (RT-CONDITIONS) scores subordinate probabilistic forecasts against a deterministic Q42 baseline. Real-outcome calibration is pending.

## Serving the atlas

The complete QualiaDB import includes all 845 native files. Pages serves both tiers of 10D leaves, SDFB fields, Q42 vaults, the six release files and the native previews from the same origin. The 169 offline HMC archives occupy 4.20 GB. Four are larger than 100 MB and have exact Git LFS rules. A full clone or offline import needs the LFS objects hydrated. Pages checks out with LFS disabled and omits the archive bags. Each 3D selection checks its leaf against the distribution SHA-256 digest.

For a standalone checkout served over HTTP, build the compatible QualiaPortal runtime with Python 3.12+, Rust targeting `wasm32-unknown-unknown`, and wasm-bindgen-cli 0.2.129. From the repository root, run:

```powershell
python -B web/build-portal.py --repository C:/github/qualiaDB --output web/qualia-runtime
```

The Pages workflow and QualiaDB import run the same build. The upstream browser binary predates support for the atlas signed-distance section. The runtime reads the original file bytes. Personal records belong in the Sanctuary. The published reference fixtures contain synthetic data.

## Legacy distribution

| Path | Role |
|---|---|
| `containers/human-welfare.hmc` | Synth production package. SHA-256 `b26c952c13a0adb8937c5a8358baf6ab90aa3ddc53b24dbfb9ab0850d56fce47` |
| `members/human/` | The `.10d` bodies, measurements JSON, `.q42` rule files, turnarounds, and blueprints |
| `containers/anatomy-atlas.hmc` | Synth production package for the master reference atlas. SHA-256 `cafb5c0314b9d62eb0a3e27b5ba4942024fb3baf60769f81d89135d2fe8c770b` |
| `members/atlas-master/` | Male and female anatomy-pack containers, fit files, constitutions, and pack reports |
| `manifest.json` | Profile ids, member paths, and the master atlas record |

Inside the container, each member is stored at `outputs/` plus the manifest path. Example: `outputs/human/male.10d`.

`human-welfare.hmc` is the welfare schematic (grouped parts, whole-body measurements).

`anatomy-authored.hmc` is the Synth-generated part set. Each named part is made by the compiler. `chronological_age_years` and `appearance_age_years` are separate: bone, vessels, and organs follow years lived; superficial muscle also follows how old the person looks. A fetus follows gestational week. This is not an encyclopedic atlas.

Copyright (c) 2026 Timothy Charles Holborn | [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/)
