# Anatomy atlas execution plan

Build a medical education atlas for adult male and female reference bodies, maternal anatomy across pregnancy, embryonic development, fetal anatomy and growth, placenta and cord, and delivery and postpartum transitions. Include independent selection of structures, joints, landmarks, tissue layers and condition lessons. Synth produces the assets and compiles VibeScript. QualiaPortal and the world host present the compiled material.

The [packet register](../production/medical-atlas/atlas-work-packets.json) dispatches work in batches. The [per-element work graph](../../working/medical-atlas/work-graph-v3/work-graph.q42) tracks individual structures, variants, joints, landmarks and stages. A packet passes only when its assigned element outcomes are reconciled. The [status tool](../production/medical-atlas/packet_status.py) checks packet dependencies and evidence receipts.

## Foundation

| Packet | Deliverable | Acceptance evidence |
|---|---|---|
| **F01 · Identity and coverage** | Versioned anatomical crosswalk, release scope, and applicability matrix by body, region, side and stage. Separate anatomical concept, specimen instance, staged correspondence and teaching variant. | Test unknown, grouped, externally sourced, sex-specific, and stage-specific elements. Every in-scope row has a stable ID and resolution path. Audit two adult reference inventories and the developmental stage inventory. |
| **F02 · Evidence intake** | Source and rights register, source hashes, modality, calibration, registration requirements and uncertainty. Distinguish redistributable geometry, restricted reference material and generated illustration. | Positive and negative admission cases, two independent adult source examples and a developmental source example. Keep unadmitted sources and missing stage coverage explicit. |
| **F03 · Compact field and topology gate** | Reproducible source-to-HOLO/M64 fixture and reusable field acceptance rules. Exercise source fidelity, landmark survival, compactness, assembly and runtime readback. | Reproduce the known lost C1 opening at coarse and finer resolution. Test local refinement at a documented tolerance. Also prove a lumen, a closed organ and a staged compound fixture. Check the real field against the evidence; a bounding-box proxy or generated image is insufficient. |
| **F04 · Element and packet ledger** | Per-element N3/Q42 tasks, stable packet links, targetable lesson IDs, revision history and receipts. | Round-trip IDs from source to viewer. Query a duct or joint condition and a fetal stage. Fail closed on stale IDs, missing context, invalid task prerequisites and nonexistent evidence. |

## Sequence and release

1. Start F01. Prepare source admissions and reproduce the C1 counterexample in parallel on separate outputs. Foundations unlock production after their gate receipts pass.
2. Prove three complete workflows before fan-out. Use C1–C2 for a registered motion trigger and topology check, a biliary or cardiac section for cutaway and condition linkage, and one evidenced pregnancy interval for maternal/fetal selection, placenta and cord, and fetal growth scrub. A successful fixture proves the workflow for that scope only.
3. Expand by region, system and developmental stage. Use the [adult packets](medical-atlas-adult-packets.md), [pregnancy and fetal growth packets](medical-atlas-pregnancy-packets.md), and [runtime packets](medical-atlas-runtime-packets.md). Freeze the element IDs in each shard and repeat the production loop for every applicable element.
4. Assemble adult, maternal, embryonic, fetal and transitional contexts with stable IDs. Verify cross-context selection, cutaways, scale switching, highlights, motion triggers, source state and recovery from unavailable stages in the visitor runtime. Check accessibility and memory at the supported client tiers.
5. Close only the versioned release scope that passed coverage, technical, anatomy and clinical-education review. Keep every remaining mandatory row open, including a growth interval without evidence or a joint with an unregistered axis. Document an unavailable representation or stage as an evidence gap rather than a completed full-scope asset.

## One production loop per element

1. Assign canonical and specimen IDs, applicability, age basis, frame, units and provenance. Keep the original source identifiers and record the basis for each crosswalk.
2. Author the continuous leaf and any measured companion fields. Address relevant landmarks, attachments, lumen branches, contact patches and tissue layers. Keep generated visual briefs separate from admitted geometry. Keep condition and anatomical variants separate from observed specimens.
3. Seal semantics to Q42 and pack external leaves into HMC assemblies by digest and transform. Record field topology, stage correspondence, resource budgets and metre/millimetre conversions.
4. Inspect registered views and sections. Check feature-sized error, anatomy-specific topology, contact and clearances. Compare clinical landmarks across viewing scales, using the proper evidence for each layer. Attach the visual receipt and independent review. Retain failed candidates and the reproducing counterexample.
5. Bind typed VibeScript events to stable IDs. Test controls through the actual visitor runtime. Check the supported action and the missing-data path, and verify pause, scrub, reset, and reproducible playback. A compiled asset or visible screenshot alone does not establish action support.

## Fetal growth and the visitor timeline

Growth uses evidenced stage anchors rather than uniform scale. Each anchor carries its age basis, stage or exact interval, source, structure applicability, measured units and uncertainty. Each transition declares which structures correspond, appear, remodel, or lack evidence. Preserve observations at their anchors. Use bounded, reviewed interpolation only where the sources and topology support it. When continuity is unsupported, show a discrete stage or a gap. This is a reference atlas, and distinct donors or cohort ranges must not be represented as one measured pregnancy.

The visitor keeps separate state for developmental stage, movement clip time, body/variant, visibility and section plane. Scrubbing growth does not start labour or a fetal movement clip. A VibeScript lesson can explicitly select a stage, highlight an organ, compare a section and play a named movement or circulation sequence. Placental exchange, maternal and fetal circulation, birth and postpartum changes have separate evidence and lesson IDs. Gestational age and Carnegie morphology use different dating and staging conventions. [ACOG pregnancy dating](https://www.acog.org/clinical/clinical-guidance/committee-opinion/articles/2017/05/methods-for-estimating-the-due-date) · [Virtual Human Embryo staging](https://virtualhumanembryo.lsuhsc.edu/HEIRLOOM/Stage_Descriptions/Stages_intro.html)

## Subagent dispatch

- Use one coordinator and at most three workers in this session. The coordinator owns shared source, the manifest, graph promotion, shared build configuration and integration. Workers have disjoint files or an isolated workspace. Use create-only output paths. Shard by stable IDs and source revisions.
- Query the register before assigning a packet. Give each worker the packet ID, frozen element slice, exact input versions, owned paths, destinations, expected checks and handoff. Workers may prepare independent evidence or fixtures ahead of a dependency. A downstream packet cannot consume unaccepted dependencies.
- Workers return output hashes, commands and verification, unresolved element IDs, and specific blockers with proposed remediation. A separate engineering reviewer verifies the result. A subagent cannot replace a qualified human reviewer where that domain gate applies.
- Keep the graph and packet receipts current after each accepted wave. Stale definition or evidence hashes interrupt downstream readiness. Continue dispatching independent ready work until the release audit passes or all open paths depend on a missing source, runtime change, or qualified review.

From the Anatomy repository root, run **python master/production/medical-atlas/packet_status.py --next** to inspect available assignments, or pass **--packet P04** for one packet. Receipts live under **working/medical-atlas/packet-receipts/**. The [receipt contract](../production/medical-atlas/packet-receipt.md) separates candidate results, required evidence and release gates.

The first packets have starting material. F01 has a [draft release scope](../knowledge/medical-atlas-release-scope.json) with adult and developmental targets. F02 has an [intake register](../knowledge/medical-atlas-source-admission-seed.json) that separates permitted comparisons from candidate geometry and measurements. The [F03 topology preflight](../../working/medical-atlas/f03-c1-topology-preflight.json) records the reproduced C1 counterexample and exact inputs for refinement. The existing welfare builds, compact field studies, generated plates and work graph remain inputs. These drafts do not pass a packet gate on their own.
