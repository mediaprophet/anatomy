# Anatomy

The [Qualia Anatomy viewer](web/demo.html?lane=medical-atlas&job=CARD-HEART) opens the cardiac preparation. Search by job or structure and switch between primary and regional anatomy where available. The [distribution inventory](distribution/medical-atlas/distribution-active-release.json) lists the exact files, SHA-256 digests and reviewed scopes.

The Medical Atlas distribution binds 559 assets (224 verified and 335 candidates) across 105 anatomical scopes. Each primary includes HOLO, SDFB, SKL2 and CBLD. All 64 upgraded scopes retain their independently verified regional preparations. The sealed Q42 graph contains 82,035 unique statements and resolves 235 historical identities. The engineering audit rehashed 10,891 receipt paths with zero mismatches. Qualified clinical review is pending.

RT-PERSONAL describes seven modality contracts and three evidence tiers under the Personal Sanctuary Dyad. RT-CONDITIONS implements Wellfair bitemporal scoring on synthetic outcomes. Calibration against real outcomes remains pending. [Sanctuary and Wellfair specification](devdocs/personal_sanctuary_dyad_and_biomedical_query_framework.md)

Copyright (c) 2026 Timothy Charles Holborn | [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/)

| Tree | Role |
|---|---|
| `master/` | Research and the VibeScript. This is what production has to satisfy |
| `distribution/` | Shipped member files, plus the `.hmc` that only bags them |
| `web/` | The page for GitHub Pages |

Synth produces the members. `distribution/containers/human-welfare.hmc` is the legacy welfare container, SHA-256 `b26c952c13a0adb8937c5a8358baf6ab90aa3ddc53b24dbfb9ab0850d56fce47`.

## Pages

The workflow assembles the viewer, the source-bound previews, the Q42 queue and a section-aware QualiaPortal runtime. The [distribution guide](distribution/README.md) describes local and hosted layouts.

## Import into QualiaDB docs

```powershell
.\import-into-qualiadb-docs.ps1
```

The import installs all 845 native files, their previews, the viewer and its runtime under `qualiaDB/docs/playground/anatomy-studio/`. The runtime build uses Python 3.12+, a Rust `wasm32-unknown-unknown` target, and wasm-bindgen-cli 0.2.129. Supply `-PortalRuntime PATH` to reuse a verified build.

## Legacy welfare release

Adult male, adult female, and pregnancy weeks 10, 22, 34, and 38. These are welfare schematics. The atlas those files still have to become is described in `master/research/modelling-requirements.md`.

## Earlier medical atlas studies

The separate [medical atlas series](master/research/medical-atlas.md) starts with four signed-distance fields for the male and female Visible Human C1 and C2 vertebrae. Open the [section viewer](working/medical-atlas/cervical-cutaways.html) locally to compare the bone sections.

The [full production plan](master/research/medical-atlas-production-plan.md) links to the per-element work graph and the current asset build ledgers.

The [execution plan](master/research/medical-atlas-execution-plan.md) defines work packets for adult anatomy, pregnancy and fetal growth, and interactive VibeScript lessons, with dependencies and evidence gates.

The [earlier execution snapshot](working/medical-atlas/execution-graph-v3/packet-status.json) records F01’s qualified anatomy gate, F02’s reference intake pass, and the packets waiting on F01. The [joined Q42 graph](working/medical-atlas/execution-graph-v3/atlas-execution.q42) connects per-element evidence and open expert reviews. The [FMA 5.0.0 evidence](working/medical-atlas/execution-graph-v3/fma-5.0.0-evidence.q42), [cell terminology](working/medical-atlas/execution-graph-v3/cell-terminology-evidence.q42), [developmental terminology](working/medical-atlas/execution-graph-v3/development-terminology-evidence.q42), and [adult coverage](working/medical-atlas/execution-graph-v3/adult-coverage-evidence.q42) can also be queried independently.

The [anatomy semantics](master/production/medical-atlas/anatomy-semantics.md) define how the atlas uses RDFS, SHACL, N3Logic and Q42. The [RDFS vocabulary](working/medical-atlas/execution-graph-v3/anatomy-vocabulary.q42) and [SHACL terminology shapes](working/medical-atlas/execution-graph-v3/anatomy-terminology-shapes.q42) have separate vaults. External OWL inputs remain reference evidence.

The [Synth authorship policy](master/production/medical-atlas/synth-authorship-policy.md) requires editable original Synth sources and a complete authorship register for release. The [reference intake register](working/medical-atlas/packet-work/F02/reference-intake-v2.json) records the scope of each accepted comparison reference.
