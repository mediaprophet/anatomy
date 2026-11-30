# Clinical atlas swarm dispatch and supervision

The [clinical atlas plan](../../research/clinical-anatomy-atlas-plan.md) supplies the release scope and review policy. The [HMC contract](clinical-asset-hmc-contract.md) supplies the complete per-asset process. Keep using the [packet manifest](atlas-work-packets.json) and [production jobs](production-jobs.tsv) as the dependency sources. [Lane profiles](clinical-swarm-profiles.json) apply standard deliverables and supervisor checks to each job. The [work-order tool](clinical_work_order.py) reads the current graph and receipt chain and produces a job overview or a bounded work-order worksheet. It leaves assignment, writing, review and promotion to their responsible roles.

## Dispatch an individual work packet

From `C:/github/anatomy`, inspect job and packet status and materialize a worksheet. The thoracic example pins one exact graph row and assigns a proposed staging directory. The worksheet preserves the parent and job statuses separately. Pass `--queue` with a later snapshot when needed.

```powershell
python master/production/medical-atlas/clinical_work_order.py
python master/production/medical-atlas/clinical_work_order.py --job FOUND-IDS
python master/production/medical-atlas/clinical_work_order.py --job AX-THORACIC `
  --element urn:qualia:anatomy:medical-atlas:male:vertebra-t1 `
  --wave clinical-pilot --slug adult-male-t1 --revision r1
python master/production/medical-atlas/packet_status.py --packet A02
```

1. **Scope the assignment.** Choose the job that owns the structure or integration interface. Freeze a bounded list of exact element/occurrence IRIs, body context, sides, stages, revision, supported representations and actions. Include adjacent interfaces the worker can consume and the one directory they may write. A coordinator checks category fit and references the pinned coverage graph. Foundation and release assignments can use a bounded document or gate scope where individual element IDs are not the unit.
2. **Bind inputs, gates and people.** Add immutable source and comparative references, hashes, rights, input revisions, coordinate frame, named producer, independent supervisor, specialist reviewers, permitted tooling and a prospective quantitative/visual test plan. Review lane checks together with the per-asset HMC roles and exact parent gate requirements. Record consent or source restrictions with the evidence. Before a stage, motion or pathology assignment, identify the qualified review required for the intended claims. The worksheet never confers missing approvals or access.
3. **Dispatch disjoint ownership.** Divide large regional jobs into leaf-size or small cohesive work orders. Assign evidence, original Synth authoring, semantic binding, runtime integration and independent review as separate roles or disjoint tasks. Keep one writer per asset revision. Workers can read pinned shared artifacts and write only their assigned folder. Coordinate changes to shared seams and frames by revisioned interface proposals. Keep root scope, shared graph, manifests and publication with the coordinator.
4. **Bring back an auditable handoff.** Provide all candidate directories and exact HMC/member digests, Synth build identity and reproducible source, test and view captures, Q42 results, remaining issue and affected element/scene IDs, provenance and source restrictions. For every unmet gate record the reason, earliest resolver, and corrective test. Submit a new candidate revision after rework and preserve the evidence used for the previous decision.
5. **Accept and repeat.** An independent supervisor verifies actual package extraction, root and dependency hashes, scene/feature acceptance, runtime evidence, rights and applicable qualified review. Record scoped acceptance or rework and update the graph only after this check. Reconcile the inventory, queue remaining open scopes, and continue independent ready work until all mandatory rows and release gates are accepted. Publish each accepted leaf or assembly under the independent delivery layout in the HMC contract.

## How the swarm operates

| Swarm | Producer, review and integration focus |
| --- | --- |
| Foundation | Terminology/evidence curators own F01/F02, a QA engineer runs F03, and a knowledge engineer runs F04. The coordinator schedules independent specialist review and marks qualifying sources, missing interfaces and unsupported claim ranges. |
| Adult regions | Separate waves for axial, appendicular, layered tissues, cardiopulmonary, digestive, neuro/sensory, urinary/reproductive and variant batches. Each worker owns named elements and a declared context. An interface owner registers adjoining leaves and coordinates motion or shared cavities. A different reviewer inspects the produced asset. |
| Maternal and developmental | Shard by stage, region and compartment. Keep the maternal and fetal experiences, placental tissue, cord, and age/transition review explicit. Review embryos and fetal growth with developmental anatomy and maternal–fetal expertise as applicable. Rate, stage and morphology receive independent checks. |
| Runtime and clinical lessons | Own the precise QualiaPortal build and compare current field versus reference. Verify digest-bound streaming and all declared VibeScript behavior. Section, pick, motion, stage, and condition experts review the exact supported behavior with negative cases. Clinical specialists sign the actual lessons and anatomical target relations. |
| Supervisory and release | Reviewers consume the evidence from every lane, investigate failures, reconcile complete coverage, and resolve interfaces across regions. The release coordinator records named approvals, exact accepted package revisions, dependent assemblies, eligibility, and rollback. |

Limit swarm size to available isolated paths, compatible interfaces, review capacity and real Synth compute slots. Queue passes across candidates maintain a backlog of rework and specialist reviews. Run evidence work and adjacent unaffected leaves in parallel. Avoid a shared pipeline step that lets faster production bypass qualified review or missing upstream stage evidence.

## Dispatch the full inventory

Drive work orders from the per-element coverage graph and the production queue together. For each regional job reconcile its required occurrence rows with its delivered, reviewed, active and remaining rows. Group small adjacent structures only when they share references and an interface. Each independently replaceable output has its own revision and receipt. Queue fresh slices and corrective work side by side. Include adult female and male occurrences, all registered growth contexts, and cross-system assemblies in the reconciliation.

Record appearance as an independent acceptance scope on every candidate that promises a visual tissue view. Shader support, presence and binding of an EMF companion, visual registration, and expert review are separately evidenced. Run an exact field and spectral pilot across representative soft tissue, bone, vessel wall and transparent tissue before reusing the recipe across the catalogue. Inspect distinctive exterior and cut surfaces at the promised scales. Keep anatomy authoring, authored spectra and runtime verification moving in parallel as their exact inputs are ready.

## Supervisor decision record

| Decision | Required evidence and effect |
| --- | --- |
| **Candidate authorized** | Bounded slice, source authorization, accepted inputs for the intended tasks, exact write scope and checks. A job can be usable for draft engineering while its parent release packet is waiting. |
| **Engineering accepted for a scope** | Independent check of deterministic HMC, binary roles, provenance, correct ID and exact runtime path for the enabled features, feature-specific topology and geometry, and a named bounded reviewer receipt. Record scope in the engineering graph. |
| **Rework or blocked** | Specific failing check or absent prerequisite, reproduction, evidence gap or assigned resolver, affected IDs and remaining available candidate work. Record current eligible features and preserve the former accepted revision. |
| **Clinical release accepted** | All applicable parent/route prerequisites and signed review for claims being released, coverage reconciliation, confirmed deployment compatibility, and exact package/evidence hashes. Use the existing receipt definition and dependency checks. Qualified humans are mandatory for the anatomy, clinical and growth gates. |

Keep unresolved F01 review, missing imagery or measurements, field geometry failures and viewer problems visible as separate causes. For a reopened stage or leaf, invalidate derived results affected by its old hash. Aggregate or composed approval uses the exact member IDs and review hashes. Promote an independently delivered directory or repository only after its staged distribution matches the acceptance receipt and the delivery target is authorized. A new package does not silently replace a release used by an existing atlas assembly.
