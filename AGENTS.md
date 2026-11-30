# Anatomy — Grok & Agent Coordination Contract

## Intellectual Property & Licensing Notice

QualiaDB, Webizen AI Synth, Hypermedia-Production, Qualia Anatomy, and all Qualia-specific architectures, integrations, modifications, and extensions are governed by:

**Copyright (c) 2026 Timothy Charles Holborn**  
**https://www.linkedin.com/in/ubiquitous/ | timothy.holborn@gmail.com**  
**License:** Attribution-NonCommercial-NoDerivatives 4.0 International (CC BY-NC-ND 4.0)  
Full terms: `C:\github\synth\LICENSE`, `C:\github\synth\LICENSE-QUALIA`, and [Creative Commons Legal Code](https://creativecommons.org/licenses/by-nc-nd/4.0/legalcode).

All participating AI agents and contributors must strictly honor this copyright, moral rights (UDHR Article 27(2) / ICESCR Article 15(1)(c)), and non-commercial attribution. Always use human-rights agreement vocabulary (**human rights**, **human dignity**, **human agency**, **natural person**, **moral and material interests of the author**, **sanctuary / selfhood**, and **Permissive Commons**). Do not use SSI / identity-stack jargon.

---

## Project Architecture & Current State

This repository (`C:\github\anatomy`, branch `release/human-welfare-hmc`) is the **Clinical-Grade Human Anatomy Atlas** produced with **Webizen AI Synth 0.0.41.21** (`400` morphisms: `150` baseline + `250` expansion across `58` categories and `1,200` `NQuin48` contract triples) and presented in **QualiaPortal**.

- **Producer Workspace:** `C:\github\synth` (MCP tools prefixed `synth__*` in Grok; CLI `C:\github\synth\target-prod\debug\synth.exe` and `C:\Users\Hp\AppData\Local\Programs\Webizen AI Synth\synth.exe` at version `0.0.41.21`).
- **Production evidence.** Waves 41 through 84 are sealed. Preserve the bytes and receipts in the Synth production and anatomy working trees.
- **Publication.** Use the Wave 84 distribution inventory for public paths and its digest-matched previews for 2D fallback. Full release provenance lives in the sealed Wave 84 ledger.
- **Governing Contracts:**
  1. [Clinical Anatomy Atlas Plan](master/research/clinical-anatomy-atlas-plan.md)
  2. [Clinical Asset HMC Contract](master/production/medical-atlas/clinical-asset-hmc-contract.md)
  3. [Clinical Swarm Dispatch & Supervision](master/production/medical-atlas/clinical-swarm-dispatch.md)
  4. [Anatomy Production Queue](master/production/medical-atlas/production-queue.md) (`105` production jobs in `master/production/medical-atlas/production-jobs.tsv` across `33` release packets in `master/production/medical-atlas/atlas-work-packets.json`)
  5. [5-Layer Anatomical & Pathological Modeling Contract](C:/github/synth/agent-instructions/species.md) (`synth_validate_model` & `synth_bioportal`)
  6. [Grok Overhaul & Completion Plan](master/production/medical-atlas/grok-overhaul-and-completion-plan.md)

Wave 84 binds 559 assets (224 verified and 335 candidates) across 105 jobs. Each primary includes HOLO, SDFB, SKL2 and CBLD. All 64 upgraded jobs retain their independently verified regional preparations. The sealed queue contains 82,035 unique statements and resolves 235 historical identities. The engineering audit rehashed 10,891 receipt paths with zero mismatches. Qualified clinical review is pending.

The RT-PERSONAL Sanctuary and RT-CONDITIONS Wellfair contracts are published in `qapp.json`. Keep person-specific records inside the Sanctuary. Verify synthetic scoring independently from real-outcome calibration. [Publication receipt](distribution/medical-atlas/publication-readiness-receipt.json)

## Non-Negotiable Production Rules for Grok

1. **Never kill or rebuild locked Studio binaries:** Do not kill `C:\github\synth\target-studio\debug\synth.exe` or rebuild into `C:\github\synth\target` or `target-studio`. Use `C:\github\synth\target-prod\debug\synth.exe` (or `C:\Users\Hp\AppData\Local\Programs\Webizen AI Synth\synth.exe`) for CLI and `C:\github\synth\target-prod\debug\synth-mcp.exe` for MCP.
2. **Create-only outputs & deterministic strict reopen:** Every `--out`, `--export-dir`, `--present`, `out_hmc`, `export_dir`, and `out_q42` path is create-only. Every candidate `.hmc` must pass strict reopen (`synth produce --reopen`) with matching SHA-256 digests.
3. **Holographic 10D v2 (`HOLO` `0x0306`) & SDFB (`seal_sdf_brick_10d`) Primacy:** Never emit precomputed vertex/triangle soup or use `compile_vertebrate_anatomy_10d` (which emits a comparative ellipsoid) for named organs. Author editable `.vibe` geometry using `hypermedia.manifold.loft`, `revolve`, `extrude`, `boolean_3d`, `sweep_assembly_profile`, and `seal_sdf_brick_10d` with explicit `entity_iri`, `wall_iri`, and `lumen_iri`, plus `configure_interactive_cutaway`.
4. **7-Layer Hierarchy (`L0`–`L6QuantumPhysics`) & 3-Stage Semantics (`ShEx` $\to$ `N3Logic` $\to$ `SHACL` $\to$ `.q42`):** Every asset directory requires a `yaml-ld-q42/v2` `manifest.q42.yaml` declaring `L0`–`L6` (`L6` / `L6QuantumPhysics`), UTF-8 `.n3` / `.shacl.ttl` / `.shex` semantics compiled to `.q42` via `synth__synth_compile_q42`, and `rights/authorship.n3` under `CC BY-NC-ND 4.0`.
5. **Visual & Browser Verification:** A file existing or an HTTP 200 is not a visual review. Inspect native preview PNGs (`front-view-assumed.png`, `side-view-assumed.png`, `three-quarter-view-assumed.png`) with `read_file` and verify cutaways and bidirectional semantic picking in the pinned QualiaPortal Optical WebGL2/WebGPU runtime.

Copyright (c) 2026 Timothy Charles Holborn | [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/)
