# Anatomy production queue

The [job definitions](production-jobs.tsv) break the existing [release plan](atlas-work-packets.json) into parallel authoring, evidence, integration, and review assignments. They use the existing [per-element coverage graph](../../../working/medical-atlas/work-graph-v4/work-graph.json) for stable concept, specimen, stage and task IDs. A regional job is a scheduling unit. Each independently addressable element gets its own HMC and revision.

The [Synth 0.0.41.19 execution plan](../../research/medical-atlas-synth-04119-plan.md) maps the remaining work to field, external assembly, articulation, cutaway and semantic acceptance checks. It also defines the first retrofit wave and the evidence required before fan-out.

The [clinical atlas plan](../../research/clinical-anatomy-atlas-plan.md), [per-asset HMC contract](clinical-asset-hmc-contract.md), and [swarm dispatch guide](clinical-swarm-dispatch.md) define the complete clinical release path. They use this queue and its parent receipt chain to generate scoped work orders for independent asset authors and supervisors.

The [current review graph](../../../working/medical-atlas/production-wave-42/queue.json) records all 105 jobs. Its [sealed Q42 snapshot](../../../working/medical-atlas/production-wave-42/queue.q42) retains 39 prior engineering-reviewed anatomical HMCs and one material pilot, with 243 additional scoped engineering candidate bindings. The [first swarm review](../../../working/medical-atlas/production-wave-11/supervisor/first-swarm-review.md), [follow-on review](../../../working/medical-atlas/production-wave-11/supervisor/follow-on-review.md), and [cranial and cardiac review](../../../working/medical-atlas/production-wave-12/supervisor/review.md) record exact package, semantic and browser checks. The [F01 adjudication list](../../../working/medical-atlas/production-wave-11/identity-review/reviewer-brief.md) is ready for qualified review. The [wave 10 review](../../../working/medical-atlas/production-wave-10/review.md), [588 cervical section passes](../../../working/medical-atlas/production-wave-08/c2-regression.json), and [six-joint motion verification](../../../working/medical-atlas/production-wave-07/motion-browser/qualia-runtime.json) preserve the earlier evidence.

Wave 14 independently verified eight further original leaves from the earlier microscopic, reproductive and placental work. It dispatched six new anatomy slices. Four passed independent exact checks. The first B3 and uterine tube isthmus candidates remain excluded for missing required cut lumens. This wave traces the exact QualiaPortal preview and SDFB optical binding issue. [Wave 14 dispatch](../../../working/medical-atlas/production-wave-14/dispatch.md) · [Late candidate browser review](../../../working/medical-atlas/production-wave-14/review/review-index-eight-browser.json) · [Colour handoff](../../../working/medical-atlas/production-wave-14/qualia-emf-colour-handoff.md)

Wave 15 verifies both corrected r3 assets on the exact newer native-world pair served by the world host. Six cutaways and 18 reversible semantic addresses passed in Chrome WebGL2. Three additional Synth 0.0.41.20 candidates passed independent native review. [Browser replay](../../../working/medical-atlas/production-wave-15-world/evidence/supervisor/latest/native-world-browser/qualia-bundle-stream.json) · [Review readback](../../../working/medical-atlas/production-wave-15-world/query-verification.json)

Wave 16 adds 13 independently reviewed engineering candidates in 12 original Synth HMCs, including a three-slot ventricular comparison. The matched native-world kit passed 13 new selected browser cutaways and two prior lumen controls in Chrome WebGL2. The graph keeps registration, tissue appearance, joint integration and qualified review open where needed. [Independent review](../../../working/medical-atlas/production-wave-16/evidence/supervisor/final-expanded/review-index-stable.json) · [Q42 readback](../../../working/medical-atlas/production-wave-16/query-verification.json)

Wave 17 extends the independently reviewed assets through adult spinal, cardiac, renal, salivary, airway, ocular, cerebellar and joint anatomy, and adds a gross fetal left kidney at 20–22 obstetric weeks. The pituitary material pilot demonstrates reversible surface and cutaway colour on the current served native-world pair. Its displaced-field control remains open. [Independent browser review](../../../working/medical-atlas/production-wave-17/evidence/supervisor/browser-a/review-index.json) · [Q42 readback](../../../working/medical-atlas/production-wave-17/query-verification.json)

Wave 18 adds a separately authored gross fetal left kidney at 16–18 obstetric weeks and records follow-up browser checks for the recent assets. The two fetal age brackets have their own morphometry and evidence. Registered longitudinal growth and qualified review remain open. [Fetal asset review](../../../working/medical-atlas/production-wave-18/evidence/supervisor/native-a/review-index.json) · [Q42 readback](../../../working/medical-atlas/production-wave-18/query-verification.json)

Wave 19 adds a superolateral bipartite right patella with independent leaf identities and a preserved teaching cleft. The newer World build also reproduced reversible pituitary EMF colour and the displaced-field failure. Static variation teaching scope, in-body registration, loaded joint mechanics and qualified review remain explicit in the graph. [Independent variant evidence](../../../working/medical-atlas/production-wave-19/evidence/supervisor/variant-native/review-index.json) · [Q42 readback](../../../working/medical-atlas/production-wave-19/query-verification.json)

Wave 20 starts the [demo production swarm](../../../working/medical-atlas/production-wave-20-dispatch/evidence/swarm.md). The previously admitted bipartite patella now has two passing exact browser cuts and eight reversible semantic lookups on the pinned WebGL2 runtime. Its browser completion is recorded against the existing candidate revision. [Review](../../../working/medical-atlas/production-wave-20-dispatch/evidence/supervisor/patella-runtime-backfill/review-index.json) · [Q42 readback](../../../working/medical-atlas/production-wave-20-dispatch/query-verification.json)

Wave 20 adds five independently reviewed Synth anatomy leaves. The right occipital condyle, left interventricular canaliculus, fetal urinary bladder, left stapes and right anterior pulmonary cusp passed six browser fixture cases on the served viewer build. The isolated ventricular lesson passed its semantic controls and cutaways. The cervical lesson passed playback, pause and reset for all six tested joints. The baseline reconciliation and demo resource catalogue track reviewed assets, planned occurrences, semantic bindings and missing entries. [Native and browser review](../../../working/medical-atlas/production-wave-20/evidence/reviewed-index-final.json) · [Coverage reconciliation](../../../working/medical-atlas/production-wave-20/evidence/reconciliation/dispatch-summary.json) · [Q42 readback](../../../working/medical-atlas/production-wave-20/query-verification.json)

Wave 21 admits the right proximal tibia with an independently verified field cut and exact semantic targets on the served runtime. Its registration, knee motion and qualified anatomy review remain open. The dispatch checkpoint also records a technically checked left-ovary occurrence draft while retaining the unresolved F01 identity gate. [Swarm](../../../working/medical-atlas/production-wave-21-dispatch/evidence/swarm.md) · [Q42 readback](../../../working/medical-atlas/production-wave-21-dispatch/query-verification.json)

Wave 21 adds the left anterior pulmonary cusp, the 20–22-week maternal uterine cavity and the right medial meniscus. All three passed independently verified native and browser cutaway tests. The fetal urinary lesson presents three independently authored stage views with four resolved region identities. The ventricular lesson passed direct canvas picks, and the calculus lesson passed the exact patent-reference selection and warm reset checks. The proximal ureter semantic accession preserves the original package as a nested dependency, with direct replacement kept open. [Wave 21 review](../../../working/medical-atlas/production-wave-21/evidence/supervisor/verified-leaves-a/review-index-final.json) · [Fetal lesson](../../../working/medical-atlas/production-wave-21/evidence/stage-demo/README.md) · [Q42 readback](../../../working/medical-atlas/production-wave-21/query-verification.json)

The first Wave 22 checkpoint adds six independently reviewed Synth assets. The left middle cerebellar peduncle, proximal pulmonary trunk, posterior pulmonary cusp and fetal liver passed exact browser cutaways. The right lateral meniscus and reauthored proximal left ureter passed native independent review. The ureter revision restores direct Q42 and field admission with all ten lumen checks passing. The 13-worker swarm continues asset authoring, local world integration and independent review. [Wave 22 review](../../../working/medical-atlas/production-wave-22-first/evidence/reviewed-first-index.json) · [Swarm plan](../../../working/medical-atlas/production-wave-22-first/evidence/swarm.md) · [Q42 readback](../../../working/medical-atlas/production-wave-22-first/query-verification.json)

The Wave 22 review adds the right posterior sectoral bile duct, left tympanic membrane and palmar stratum corneum. Six additional exact browser cuts passed, including the direct ureter and lateral meniscus replayed from the first checkpoint. The local ventricular World route passed normal startup and Vibe camera control. The rendered biliary lesson passed keyboard actions and pixel-exact reset. The maternal and fetal targets have a separately verified offline SHACL subset and a documented native validation defect. [Native and browser review](../../../working/medical-atlas/production-wave-22/evidence/supervisor/late-publication/review-index.json) · [Q42 readback](../../../working/medical-atlas/production-wave-22/query-verification.json)

## Wave 23 first checkpoint

Two independently reviewed Synth assemblies extend the knee and cardiac packets. The static right tibial and meniscal assembly preserves three exact source leaves and seven sealed section masks. The spaced pulmonary comparison preserves four exact leaves and their source section identities. The pinned browser loaded both assemblies, exercised all seven knee sections with their context masks and checked four original pulmonary leaf cutaways. Joint loading, valve alignment and motion require additional evidence.

Independent native checks passed for the right ventricular outflow tract and proximal right pulmonary artery. The browser also requalified five previously reviewed sections against the current World kit, covering the right seminal vesicle, left ovary, coronary sinus, conus medullaris and thyroid follicle.

The local library indexes 130 existing asset bindings with exact review status and downloads individual HMC archives as needed. WebGL2 browser interaction passed for the fetal bladder, posterior sectoral bile duct and bipartite patella on the pinned World runtime. The measured corneal control also reproduced the WebGPU optical domain defect, which remains open under `RT-MATERIALS`.

## Wave 23 supervised checkpoint

Four further original Synth assets passed independent native review and exact browser cutaway checks. They cover the palmar stratum spinosum, adult left thalamus, adult right malleus and the 20–22-week free-loop umbilical vein. The cutaways verified signed-field geometry and reversible semantic identity. Clinical review and anatomical registration remain separate gates.

The stock World browser retest passed adult and fetal place navigation with the anatomy controls visible. Native SHACL guard execution remains open for the umbilical site and attachment negative controls. The adult right ventricular outflow tract report now identifies the measurement used for its teaching rim and the missing evidence for an in-situ pulmonary-root fit.

## Wave 24 visitor checkpoint

The refreshed library indexes 138 bindings and serves individual digest-pinned Synth HMCs on demand. Its browser test exercised the fetal bladder, bile duct, patella, fetal umbilical vein and adult ovary. Six further isolated browser replays passed for prior assets, including both fetal pons intervals, a later fetal kidney, the term chorionic stem villus, the uterine tube and the nested ventricular comparison.

The seven knee cutaways now have canonical library proof for exact semantic lookups and negative controls. A separate tibiofemoral registration study reports how the estimated condylar centres change across sampling windows. The graph retains the matched neutral pose and motion measurement requirements.

## Wave 24 native review checkpoint

Independent review accepted the original 16–18-week free-loop umbilical vein, left deep uterosacral ligament, and the refined Synth reauthor of the adult prostate. Each candidate retains its verified field package, exact semantic targets and cut descriptors. The vein now has two independently authored references from the same measurement site and cohort. The evidence supports a discrete comparison. Matched longitudinal anatomy, placement, motion and clinical approval remain open.

Native Synth admitted a separate teaching comparison pairing the original calculus with a named recompiled duct. The older archived duct still fails strict composition. Its signed-field equivalence, browser composition, and clinical placement remain open.

## Wave 24 World checkpoint

The current anatomy World loads the ventricular comparison and two separately authored fetal left kidney stages on demand. The browser verified the active HMC-derived field and Q42 identity on each visit, the explicit departures, and a pixel-identical return to the adult room. Both fetal stage views retain their authored axes and scale. Continuous growth correspondence and unified body registration remain open.

The local library indexes 141 asset bindings, with exact cutaway checks on 39 assets using the current Qualia build. The latest visitor check loaded seven cases and switched knee planes without fetching the assembly again.

## Wave 25 first checkpoint

Independent native and browser review accepted the right middle lobar bronchus, right incus and proximal left pulmonary artery as separate Synth candidates. The bronchus is the first HMC binding in the lungs and pleura packet. It verifies the named branch and its rim, wall and lumen identities at the measured teaching scale. Whole-lung integration and physiological ventilation remain open.

Three cutaways of the rebuilt adult prostate and one cutaway of the adult left deep uterosacral ligament passed on the current Qualia browser runtime. Shared pelvic registration, tissue appearance and specialist review remain open.

## Wave 25 biliary and cardiac review

The original B2–B3 confluence passed independent native checks and three exact Qualia browser cutaways. It preserves a continuous passage across all three rims. Two detached pulmonary-root measurement datums also passed native geometry and Q42 review, with a verified 21.6 mm diastolic reference separation.

External bile duct connections, pulmonary-root registration, clinical appearance, and specialist review remain open.

## Wave 25 anatomy viewer checkpoint

The live library adds intact knee and pulmonary comparison views. Browser checks verified all constituent instances and the transition from the intact knee assembly to its sealed cutaway without downloading it again. Separate adult teaching stations preserve the original left ovary, deep uterosacral ligament and prostate in their authored scale and axes.

The 21-week fetal left adrenal outline passed independent native review. This detached Synth asset uses the source's reported linear dimensions. The reviewer documented a discrepancy in the reported volume and kept it out of the authored constraints. The paratubal cyst record retains its cavity rendering failure. Forearm reflectance registration passed native checks and awaits browser qualification.

## Wave 26 first checkpoint

The detached right first-molar mesial root apex, bony shoulder socket and oval window passed independent native and browser checks. Their verified visitor cuts resolve the authored root profile, the glenoid surface and the oval-window rim and aperture.

Four measured posture records and the mechanical-neutral frame are now pinned to one published right-knee specimen. They leave atlas-specific retargeting, contact and clinical ranges open. A separate jejunal myenteric ganglion profile and its static section passed bounded geometric and semantic review. Live fields and gut-wall integration remain open.

The exact displaced optical control reproduced the finite-support defect on forearm skin in Qualia WebGL2. Both baseline views returned byte-for-byte after clearing the field. A calibrated tissue appearance claim remains open.

## Wave 26 dental and neural review

The original Synth right permanent first molar and left hippocampal tail passed independent native checks and three exact browser cutaways. The tooth's separated-root section keeps enamel and pulp visible for context. The hippocampal cut resolves its gross tail tissue, with the detached body seam and registration limits recorded.

Direct clicks on the fetal bladder identify the exact wall and lumen regions. Background selection clears the result. Current pointer evidence covers those regions on the checked Qualia WebGL2 runtime.

## Wave 27 runtime qualification checkpoint

The complete Synth first molar now has a pinned whole-assembly browser receipt alongside its two reviewed cutaways. The three admitted leaves are enamel, dentin and pulp. A separate local World host candidate passed the portal-only startup A/B with the exact left ovary. Both native World control pages kept their normal scene and Q42 behaviour.

An isolated optical kernel test returned base tissue colour for the displaced forearm field. The patch still needs native consumer compilation and browser verification before a renderer or clinical appearance claim.

## Wave 27 anatomy and specimen motion review

The right median nerve, right superior lobar bronchus shaft and right humeral head passed independent native field and Q42 checks. Their graph entries record the bounds of the evidence, including the detached interfaces and remaining registration. The corrected bronchus uses the proper superior labels at both rims. The rejected fused junction remains a separate witness.

The live anatomy library serves the whole first molar and its two checked cutaways, as well as the left hippocampal tail. A separate right-knee specimen lesson passed five discrete native browser pose views with measured landmarks. Atlas joint motion remains open. A bounded equatorial cyst window recovered an exact native cavity selection, with whole-cyst verification still outstanding.

## Wave 27 guarded library deployment

The local library now opens without an unrelated World startup request. The exact guarded WebGL2 pair passed all 65 advertised signed cutaways across 51 interactive assets, all 107 corresponding semantic bindings and all three whole assemblies. The application also passed direct structure selection, a background miss and view changes using retained archives. Separate World scenes preserved their normal startup in the guard comparison.

The library links to the exact right-knee specimen lesson. The native atlas still requires matched surfaces, whole-body registration, calibrated material appearance and specialist review.

The 21-week fetal-end cord section also passed independent native review. It preserves three vessel impressions with separately resolved identities. The second arterial impression uses an illustrative diameter. Vessel walls, matched placement, visitor replay and specialist review remain open.

All six bounded paratubal cyst section windows independently verified a continuous wall, enclosed cavity and distinct native semantic identities. Global whole-cyst extraction still exceeds the current native buffer.

## Wave 28 guarded field checkpoint

The right intratunnel median nerve, right superior lobar bronchus shaft, right humeral head, and fetal-end umbilical cord matrix passed one exact signed-field cutaway each on the guarded Qualia WebGL2 runtime. Ten authored semantic addresses resolved in both directions. The runtime rejected nonexistent members, invalid addresses and unknown IRIs. Coordinate picking remained unverified in this run because the native pick requests returned `Busy`. The cord sections show vessel impressions. Matched placement, calibrated tissue colour and qualified anatomy review remain open. [Browser evidence](../../../working/medical-atlas/production-wave-28-first/evidence/supervisor/guarded-browser-a/qualia-bundle-stream.json) · [Q42 readback](../../../working/medical-atlas/production-wave-28-first/query-verification.json)

## Wave 28 atlas viewer and anatomy checkpoint

The expanded local Synth library exposes 55 interactive assets and 69 reviewed cutaways among 157 indexed bindings. Actual Chrome testing verified five pointer targets across the four new displayed assets and a revision-pinned link to the bronchus wall. Wrong revision or target links fetched no geometry. [Library browser review](../../../working/medical-atlas/production-wave-28/evidence/supporting/anatomy-wave23/library-demo/browser-r11-addressable/receipt.json) · [Q42 readback](../../../working/medical-atlas/production-wave-28/query-verification.json)

Three more original Synth HMCs passed independent native review and one selected cutaway each on the guarded Qualia browser. They cover the bronchus intermedius, the detached 21-week placental cord-insertion thickness patch and the isolated right-oriented median nerve motor branch to opponens pollicis. Seven authored semantic addresses resolved in both directions. Direct pointer testing on these additional assets remains open after the fixture reported `Busy`. [Native review index](../../../working/medical-atlas/production-wave-28/evidence/supervisor/second-native-index.json) · [Browser receipts](../../../working/medical-atlas/production-wave-28/evidence/supervisor/guarded-browser-b/qualia-bundle-stream.json)

The right posteroinferior glenoid labrum and noncoronary aortic cusp also passed independent native review as detached assets. All three labrum cutaways kept their fibrocartilage identity, and 17 cusp planes retained one solid leaflet without a false lumen. Anatomical registration, shoulder contact, cardiac coaptation, browser picks and qualified review remain open.

The dedicated guarded cyst viewer reproduced direct wall and cavity picks and background controls in all six original bounded windows in two separate Chrome runs. The whole field still exceeds the current native surface buffer and the thickness-axis display shows bands. The independently compiled optical candidate passed both disjoint-EMF pixel controls on WebGL2. Partial overlap appearance, WebGPU, and tissue calibration require additional checks. [Cyst review](../../../working/medical-atlas/production-wave-28/evidence/cyst-cutaways-guarded/handoff.json) · [Optical pixel review](../../../working/medical-atlas/production-wave-28/evidence/optical-wasm/pixel-acceptance-r1.json)

The identity package adds separately sourced fetal ductus arteriosus and post-closure ligamentum arteriosum concepts with a directional developmental relation. Exact logical query results match between independent Q42 seals. Qualified F01 adjudication remains open. [Candidate adjudication](../../../working/medical-atlas/production-wave-28/evidence/foundation/r1/candidate-adjudication.json)

## Wave 28 early fetal and visitor expansion

The current local library indexes 162 bindings and exposes 58 interactive assets, 72 signed cutaways and three whole assemblies. The guarded Chrome application replay checked 16 selected sections, all three assemblies, the revision-pinned semantic link and the new link to the bounded cyst viewer. [Library replay](../../../working/medical-atlas/production-wave-28-expanded/evidence/supporting/anatomy-wave23/library-demo/browser-r12-conditions/receipt.json)

The detached left fetal kidney adds an independently reviewed gross envelope at 13 obstetric weeks. Its exact Synth rebuild, 15 sampled field planes and three sealed cutaways passed. The source cohort measurements are pooled across side and sex. Stage admission, internal anatomy, matching to later growth and specialist review remain open. [Native review](../../../working/medical-atlas/production-wave-28-expanded/evidence/supervisor/ga13-kidney-native-a/review-index.json)

Two original right-knee bone crops passed independent native review with six exact cutaways and placements for one configured mechanical neutral pose and four observed poses from the same specimen. The Qualia lesson loaded all five positions, resolved both bone regions and returned to the two-instance neutral pose. Clinically accurate contact, interpolation and motion transfer to the generic atlas remain open. [Specimen pose review](../../../working/medical-atlas/production-wave-28-expanded/evidence/supervisor/oks001-osseous-poses-native-a/review-index.json) · [Browser review](../../../working/medical-atlas/production-wave-28-expanded/evidence/supervisor/oks001-osseous-poses-native-a/browser-independent-a.json)

A second isolated WebGL2 patch preserves base shading outside partially overlapping EMF while retaining visible aligned excitation. Fully disjoint and cleared field captures matched their exact no-field controls. Fresh control and patched runs matched all 72 atlas cutaways, three whole assemblies and 198 native semantic addresses. Ordinary library application acceptance, deployment, WebGPU and anatomically calibrated colours remain open. [Pixel controls](../../../working/medical-atlas/production-wave-28-expanded/evidence/optical-wasm/partial-pixel-acceptance-r2.json) · [Matched browser replay](../../../working/medical-atlas/production-wave-28-expanded/evidence/optical-wasm/r12-parity/exact-guard-vs-optical-r1.json) · [Q42 readback](../../../working/medical-atlas/production-wave-28-expanded/query-verification.json)

## Wave 28 guarded specimen viewer

The right-knee teaching viewer now has a separate audited guarded Qualia route. It presents the two original Synth bone crops at one configured mechanical neutral and four recorded poses. Guarded Chrome passed all five pose choices, six signed cutaways, reversible tags and neutral restoration with zero World bootstrap activity. The verified slice still requires continuous motion, generic atlas transfer and specialist review. [Guarded browser evidence](../../../working/medical-atlas/production-wave-28-runtime/evidence/knee/oks001-bone-poses/r2/qa/guarded-knee-a/receipt.json) · [Q42 readback](../../../working/medical-atlas/production-wave-28-runtime/query-verification.json)

## Wave 28 live optical runtime

The local library now serves the exact R13 optical patch. Its normal WebGL2 application passed 16 field cuts, three whole assemblies, direct semantic picks and both invalid link controls. The paired regression covers all 72 advertised cutaways. Separate positive optical controls verify renderer behavior. The main anatomy views clear optical excitation during their engineering replay, with tissue-specific calibration and WebGPU review open. [Live verification](../../../working/medical-atlas/production-wave-28-live-optical/evidence/library-r13-live.json) · [Application test](../../../working/medical-atlas/production-wave-28-live-optical/evidence/supporting/anatomy-wave23/library-demo/browser-r13-optical/receipt.json) · [Q42 readback](../../../working/medical-atlas/production-wave-28-live-optical/query-verification.json)

## Wave 29 fetal vessel, aortic leaflet and typed action checkpoint

Four new original Synth HMCs passed independent native review. The fetal ductus arteriosus retains an open lumen and separately named pulmonary and aortic ends. The right coronary aortic leaflet passed 18 solid-field controls with zero false lumina and records a conflicting right-sinus cross-reference. The decidua basalis teaching patch preserves the displayed maternal thickness and named tissue interfaces, and the common fibular nerve segment preserves three measured calibre stations above the fibular head. These detached references still require browser review, anatomical registration and qualified acceptance. [Native review index](../../../working/medical-atlas/production-wave-29-first/evidence/supervisor/first-native-index-r2.json)

A new scoped VibeScript action package passed native type and bytecode checks. In the actual guarded Qualia browser it opened the exact superior lobar bronchus middle cut, selected the canonical lumen by pointer and reset the view. Invalid revision, cut and semantic target failed with no geometry request. The separate local fixture preserves signed counts and has exact HTTP verification. Wider anatomical actions and integration with the optical library remain open. [Action browser check](../../../working/medical-atlas/production-wave-29-first/evidence/vibe-actions/browser-r4-a/receipt.json) · [Q42 readback](../../../working/medical-atlas/production-wave-29-first/query-verification.json)

## Wave 29 browser intake and right main bronchus

The fetal ductus arteriosus, right coronary aortic leaflet, decidua basalis patch and right common fibular nerve each passed an exact cutaway replay in Chrome using the optical WebGL2 runtime. All nine section addresses resolved in both directions. Missing members, invalid tuples and unknown identities were rejected. These browser tests used cleared EMF and did not exercise coordinate picking. The right main bronchus pre-ostial segment also passed independent native review, including an open lumen in all nine sampled sections. The fused junction remains blocked on mesh topology. [Browser evidence](../../../working/medical-atlas/production-wave-29-optical/evidence/supervisor/optical-r2-browser-b/qualia-bundle-stream.json) · [Q42 readback](../../../working/medical-atlas/production-wave-29-optical/query-verification.json)

## Wave 29 library, age series and motion checkpoint

The live library now contains 170 indexed bindings, 62 interactive assets, 76 reviewed cutaways and three assemblies. The application replay verified the fetal ductus lumen by a direct click. The linked VibeScript bronchus lesson now works on the same optical renderer and rejects invalid section addresses ahead of geometry loading. [Library replay](../../../working/medical-atlas/production-wave-29-series/evidence/supporting/anatomy-wave23/library-demo/browser-r14-optical/receipt.json) · [Typed action replay](../../../working/medical-atlas/production-wave-29-series/evidence/vibe-actions-optical-r13/browser-optical-a/receipt.json)

The Week 14 and Week 15 fetal kidneys and their reference-only comparison with Week 13 passed independent native review. The scale-preserving comparison selects among separate cohort references. Matched growth and developmental registration remain open. The observed scaption package also passed independent native checks for six shoulder positions in a fixed scapular frame. Continuous movement, contact, load and anatomy registration remain open. [Renal series review](../../../working/medical-atlas/production-wave-29-series/evidence/supervisor/fetal-renal-series-native-a/review-index.json) · [Shoulder pose review](../../../working/medical-atlas/production-wave-29-series/evidence/supervisor/right-shoulder-scaption-native-a/review-index.json)

The first fundal comparison remains held after the supervisor found six altered signed grid samples outside its declared footprint and degenerate fallback triangles. [Condition review](../../../working/medical-atlas/production-wave-29-series/evidence/supervisor/fundal-condition-native-a/review-index.json) · [Q42 readback](../../../working/medical-atlas/production-wave-29-series/query-verification.json)

## Wave 30 browser intake and measured lessons

The next Optical R2 Chrome intake reviewed exact cutaways of the right main bronchus, the Week 14 and 15 fetal kidneys, a late-pregnancy endocervical polyp, its separate nonpregnant canal reference, and the detached male interpubic disc. The frozen body register still needs approved specimen applicability and same-volume correspondence for in-body placement. [Q42 readback](../../../working/medical-atlas/production-wave-30-first/query-verification.json)

The shoulder lesson passed six discrete positions and four cutaways in a fixed scapular frame. The fetal kidney viewer passed separate Week 13, 14 and 15 slot cuts with reversible semantic addresses while preserving the uncut neighbours. The forearm material fixture rendered three display colours derived from measured reflectance and restored the neutral and cut both pixel-for-pixel. Continuous motion, matched growth, registered placement, broadband tissue optics and clinical review remain open. [Shoulder replay](../../../working/medical-atlas/production-wave-30-first/evidence/supporting/anatomy-wave29/shoulder-motion/qa/shoulder-optical-r2-browser-b/receipt.json) · [Renal replay](../../../working/medical-atlas/production-wave-30-first/evidence/supporting/anatomy-wave29/supervisor/fetal-renal-viewer-r2/browser-a/receipt.json) · [Forearm appearance evidence](../../../working/medical-atlas/production-wave-30-first/evidence/optical-forearm-d65/browser-r1/pixel-proof.json)

## Wave 30 library and linked lessons

The local R15 library indexes 176 asset bindings and serves 68 interactive assets, 82 reviewed cutaways and three whole assemblies. The paired runtime replay and ten direct Optical R2 cutaway receipts remain separately identified. Browser acceptance exercised 19 signed sections and all three whole assemblies, pointer selection and invalid-link controls. The library links to the distinct renal age comparison, the shoulder pose lesson and the typed bronchus section lesson. [Library browser proof](../../../working/medical-atlas/production-wave-30-viewer/evidence/supporting/anatomy-wave23/library-demo/browser-r15-optical/receipt.json) · [Q42 readback](../../../working/medical-atlas/production-wave-30-viewer/query-verification.json)

The separate adult female interpubic disc passed independent native review. The female and male lessons preserve separate published cohort references at original scale. Pelvic registration and clinical review remain open. [Female anchor review](../../../working/medical-atlas/production-wave-30-viewer/evidence/supervisor/interpubic-disc-female-native-a/review-index.json)

The actual forearm visitor passed the measured-derived colour controls, neutral view, signed cutaway and separately labelled synthetic field diagnostic. A private native renderer also passed independent wall and lumen highlighting controls on the bronchus section with unaffected neighbour and background samples and exact reset. Those highlights remain outside the installed R15 viewer. [Forearm browser test](../../../working/medical-atlas/production-wave-30-viewer/evidence/optical-forearm-d65/visitor/visitor-browser-r3/receipt.json) · [Native highlight pixel proof](../../../working/medical-atlas/production-wave-30-viewer/evidence/native-section-highlight/pixel-proof-b.json)

## Wave 31 native anatomy review

Two originally authored Synth cardiac wall fields passed independent review for Carnegie stage 11. Their radial depths are 89 µm of cardiac jelly and 22 µm of compact myocardium. Four signed cutaways and exact semantic bindings passed. The measured depths represent a cross-sectional cohort and the lateral patch outline is schematic. Browser selection, whole-heart placement and qualified anatomy review remain open. [Independent CS11 review](../../../working/medical-atlas/production-wave-31-native/evidence/supporting/anatomy-wave30/supervisor/cs11-cardiac-wall-native-a/README.md)

The detached adult interpubic disc comparison independently passed seven native signed cuts and twelve semantic datum addresses with both original fields at unit scale. The adult male and female references come from separate cohort measurements. Browser replay, pelvic registration, pregnancy geometry and qualified review remain open. [Independent comparison review](../../../working/medical-atlas/production-wave-31-native/evidence/supporting/anatomy-wave30/supervisor/interpubic-reference-comparison-native-a/review-index.json)

Two privately linked SHACL corrections passed 23 Synth product-path cases and 29 module tests. Installed product conformance remains open. [Product-path replay](../../../working/medical-atlas/production-wave-31-native/evidence/supporting/anatomy-wave30/shacl/integrated-b/replay.json)

## Wave 31 developmental browser checks

The exact Optical R2 browser pair passed both signed section planes for each of the two Stage 11 cardiac wall layers. All four samples maintained their own semantic identities. The lumen-bearing and solid reference controls also passed. The displayed cutaways use camera normalization of the authored metric geometry. They present radial thickness in a schematic footprint. Canvas-coordinate picking and tissue optics still need separate verification. [Browser receipt](../../../working/medical-atlas/production-wave-31-browser/evidence/cs11-optical-browser-a/qualia-bundle-stream.json)

Two Stage 12 cardiac wall fields passed independent native review at 138 µm of cardiac jelly and 52 µm of compact myocardium. The exact r2 package records the 17-embryo cohort. Both field and archive reproduction passed. Browser interaction, known chamber placement, individual growth and qualified review remain open. [Stage 12 review](../../../working/medical-atlas/production-wave-31-browser/evidence/supervisor/cs12-cardiac-wall-native-a/README.md)

The private highlight runtime matched Optical R2 on the 82 R15 cuts and three assemblies with highlights inactive and EMF cleared. Six visible frames matched pixel for pixel. The active accent is separately verified on the exact standalone bronchus section. [Native replay](../../../working/medical-atlas/production-wave-31-browser/evidence/supporting/anatomy-wave30/section-highlight-r15-parity/matched-native-r1.json) · [Pixel replay](../../../working/medical-atlas/production-wave-31-browser/evidence/supporting/anatomy-wave30/section-highlight-r15-parity/matched-pixels-r1.json)

## Wave 31 condition and organ review

The repaired fundal adenomyomatosis r3 package passed independent native topology and four exact Qualia browser cutaways. The off-footprint cuts matched in both models. The oblique shading seam remains visible in the native preview. A paired visitor action and reset test, tissue appearance, body registration and qualified review remain open. The detached adult distal pituitary stalk passed native review and two exact browser cutaways. Its local profile uses pooled MRI measurements with an interpolated upper end. [Six browser cuts](../../../working/medical-atlas/production-wave-31-followup/evidence/stalk-fundal-optical-browser-a/qualia-bundle-stream.json)

The R16 viewer serves 182 indexed bindings, with 70 interactive assets, 86 reviewed sections and three whole assemblies. A separate native bronchus highlight lesson tested keyboard selection and pixel-exact reset. [R16 browser receipt](../../../working/medical-atlas/production-wave-31-followup/evidence/supporting/anatomy-wave23/library-demo/browser-r16-optical/receipt.json) · [Highlight browser and pixel proof](../../../working/medical-atlas/production-wave-31-followup/evidence/r15-highlight-public-draft/browser-handoff-b.json)

Independent native review accepted the corrected Carnegie stage 9 and 10 pairs and the detached left coronary aortic cusp. Qualified stage interpretation, in-body placement, valve motion and tissue appearance remain open. The three-patch SHACL replay accepted the exact Stage 11 graph and rejected its altered ages, depth and tissue membership in a private product-equivalent build. Installed validation still requires a rebuild and retest. [Stage 9](../../../working/medical-atlas/production-wave-31-followup/evidence/supervisor/cs09-cardiac-wall-native-a/review-index.json) · [Stage 10](../../../working/medical-atlas/production-wave-31-followup/evidence/supervisor/cs10-cardiac-wall-native-a/review-index.json) · [Left coronary cusp](../../../working/medical-atlas/production-wave-31-followup/evidence/supervisor/left-coronary-aortic-cusp-native-a/review-index.json) · [SHACL replay](../../../working/medical-atlas/production-wave-31-followup/evidence/supporting/anatomy-wave30/shacl/cs11-b/README.md)

The detached right retromalleolar sural nerve passed independent native geometry, semantic and cutaway review. The installed SHACL validator accepted a wrong-side control, so installed semantic conformance remains open. [Independent sural review](../../../working/medical-atlas/production-wave-31-followup/evidence/supporting/anatomy-wave30/supervisor/sural-nerve-native-a/review-index.json)

## Wave 31 local atlas release and pelvic source review

R17 serves 191 indexed bindings, 73 interactive assets, 92 cutaways and three whole assemblies. The viewer distinguishes the fundal neutral and focal thickening references, links the native bronchus highlighting lesson, and includes the first two reviewed pituitary stalk cuts. The browser accepted the exact visit, including alternate sections without fetching the anatomy archive again. [R17 receipt](../../../working/medical-atlas/production-wave-31-release/evidence/supporting/anatomy-wave23/library-demo/browser-r17-optical/receipt.json) · [Live readback](../../../working/medical-atlas/production-wave-31-release/evidence/library-r17-live.json)

The separate right bony symphyseal face passed independent native review against a single LibHip source case. Its local signed field and five landmarks remain detached. Disc comparison rendering and picking require browser retest after a camera framing fix. Subject correspondence, whole-pelvis placement, pregnancy geometry and qualified review remain open. [Bony face review](../../../working/medical-atlas/production-wave-31-release/evidence/supporting/anatomy-wave30/supervisor/right-symphyseal-face-native-independent-a/review-index.json) · [Disc comparison retest](../../../working/medical-atlas/production-wave-31-release/evidence/supporting/anatomy-wave30/body-registration/interpubic-reference-comparison/r1/runs/browser-a/retest-preparation.json)

## Wave 32 cutaway and action intake

Optical R2 browser checks passed 25 newly reviewed cuts. These cover the left coronary cusp, right sural nerve, right bony symphyseal face, both cardiac wall layers at Carnegie stages 9, 10 and 12, and the distal apical canal of tooth 46. The dental groove omitted the enclosed-lumen address while the two transverse sections retained it. Both additional runtime controls passed. [Adult checks](../../../working/medical-atlas/production-wave-32-intake/evidence/adult-optical-browser-a/qualia-bundle-stream.json) · [Development checks](../../../working/medical-atlas/production-wave-32-intake/evidence/development-optical-browser-a/qualia-bundle-stream.json) · [Dental checks](../../../working/medical-atlas/production-wave-32-intake/evidence/dental-optical-browser-a/qualia-bundle-stream.json)

The separate fundal lesson passed guarded state changes and reset. Both off-footprint cuts measured 2.77 mm at the checked location. The corrected interpubic browser comparison showed both cohort discs in the shared sagittal view and resolved four separate native addresses. Individual section controls and pointer selection timed out and remain open. [Fundal browser review](../../../working/medical-atlas/production-wave-32-intake/evidence/supporting/anatomy-wave30/supervisor/fundal-guarded-visitor-browser-a/review-index.json) · [Disc browser observation](../../../working/medical-atlas/production-wave-32-intake/evidence/interpubic-browser-observation-a.json)

The private native highlight candidate matched all R17 views with highlighting inactive and three added visible frames matched pixel for pixel. Separate native SHACL tests passed with the private correction series. Installed tool fidelity and the dental compact-WASM datatype path retain exact open checks. [Highlight comparison](../../../working/medical-atlas/production-wave-32-intake/evidence/highlight-r17-parity/matched-r17-native-r1.json) · [SHACL replay](../../../working/medical-atlas/production-wave-32-intake/evidence/shacl/README.md)

## Wave 32 live atlas and additional native anatomy

R18 serves 193 indexed bindings, 83 interactive assets, 117 cutaways and three whole assemblies. The exact app passed 34 primary section cases, alternate resident cuts and all three whole assemblies. The separate live right shoulder lesson uses VibeScript to step through five recorded same-case scaption poses in both directions, compare rising and returning landmarks and reset. Its recorded samples remain discrete. [R18 browser receipt](../../../working/medical-atlas/production-wave-32-release/evidence/supporting/anatomy-wave23/library-demo/browser-r18-optical/receipt.json) · [Shoulder native, browser and live evidence](../../../working/medical-atlas/production-wave-32-release/evidence/shoulder-observed-trajectory/browser-handoff.json)

The detached optic chiasm, distal tibial nerve, biconcave right TMJ disc and intramural pancreaticobiliary common channel passed 15 additional exact browser cutaway cases. The channel retains separate wall and lumen identities. The tibial nerve requires a frame handedness resolution before atlas placement. [Exact cutaway checks](../../../working/medical-atlas/production-wave-32-release/evidence/adult-followup-optical-browser-a/qualia-bundle-stream.json)

The second-trimester maternal cervical-length reference passed independent native review for a 33 mm measurement chord with two os endpoints and three field cuts. Its radial contour and closure planes are authored. Gestational anatomy and clinical placement remain separate review gates. [Maternal independent review](../../../working/medical-atlas/production-wave-32-release/evidence/supervisor/maternal-cervical-length-native-a/README.md)

The detached week-25 fetal thymus passed independent morphology, field and cutaway checks using five source MRI measurements. Canonical intake is held because the r3 seal names an undefined job. The two osseous symphyseal faces passed independent native placement in their shared LibHip m1 mesh frame. Disc association and anatomical contact remain open. [Fetal thymus review](../../../working/medical-atlas/production-wave-32-release/evidence/supervisor/ga25-fetal-thymus-r3-native-a/review-index.json) · [Same-source bony pair](../../../working/medical-atlas/production-wave-32-release/evidence/supervisor/libhip-m1-pair-native-a/review-index.json)

## Wave 32 root, maternal reference and same-source pelvic cutaways

The corrected aortic root passed all three exact browser cuts with both wall and lumen addresses. Its earlier semantic seal is held for conflating leaflet effective height with the authored sinus cut location. The detached maternal cervical reference passed all three exact browser cuts with a 33 mm landmark chord. These bounded teaching models require independent anatomical placement, calibrated appearance and qualified clinical review. [Aortic root browser checks](../../../working/medical-atlas/production-wave-32-visitor/evidence/aortic-root-optical-browser-a/qualia-bundle-stream.json) · [Maternal cervical browser checks](../../../working/medical-atlas/production-wave-32-visitor/evidence/maternal-cervical-optical-browser-a/qualia-bundle-stream.json)

The two original osseous faces rendered together in the same LibHip m1 mesh frame. Both one-sided cuts retained the opposite surface, and the tagged local tissues resolved in their documented slots. The bony assembly remains separate from the male and female cohort disc comparison pending a validated anatomical relationship. [Pelvic browser observation](../../../working/medical-atlas/production-wave-32-visitor/evidence/supervisor/libhip-m1-pair-native-a/optical-r18-cutaway-observation.json)

The week-25 fetal thymus r4 uses the canonical midgestation job in both Q42 volumes. Independent replay demonstrated byte-identical geometry, field and cut descriptors compared with r3. All three exact signed cutaways and semantic addresses passed Optical R2. Tissue hierarchy, physical selection, mediastinal placement and growth remain open. [Fetal thymus browser checks](../../../working/medical-atlas/production-wave-32-visitor/evidence/ga25-thymus-optical-browser-a/qualia-bundle-stream.json)

## Wave 32 R19 atlas visitor

R19 serves 201 indexed bindings, 91 interactive assets, 144 reviewed cutaways and three whole assemblies. The paired LibHip bone cuts, maternal cervical reference, corrected week-25 thymus and aortic root now open in the atlas. The browser acceptance checked the linked recorded shoulder trajectory and guarded gallbladder lessons. Whole atlas registration, continuous biomechanics, clinical acceptance and comprehensive staged development remain open. [App browser receipt](../../../working/medical-atlas/production-wave-32-live/evidence/supporting/anatomy-wave23/library-demo/browser-r19-optical/receipt.json) · [Live digest readback](../../../working/medical-atlas/production-wave-32-live/evidence/library-r19-live.json)

## Wave 33 placement evidence and interactive corrections

The shoulder trajectory lesson now uses source-correct anterior, superior and lateral labels. Its measured coordinates and geometry are unchanged. The separate adult interpubic disc viewer passed all seven cuts, 12 landmark controls, and direct tissue and landmark picking on both sides. The same-source LibHip bone viewer passed pointer and keyboard interaction over three cuts and a whole-pair display. [Shoulder R2](../../../working/medical-atlas/production-wave-33-lessons/evidence/shoulder-observed-trajectory-r2/browser-handoff.json) · [Interpubic browser receipt](../../../working/medical-atlas/production-wave-33-lessons/evidence/interpubic-optical-comparison/browser-c/receipt.json) · [Bony-pair browser receipt](../../../working/medical-atlas/production-wave-33-lessons/evidence/libhip-pair-visitor/qa-browser-r19-b/receipt.json)

The source-local pelvic registry verifies two placed bony regions and ten datums. All ten exact F01 dry runs remain unresolved without qualified identities and valid patient or atlas-frame correspondence. The new abdominal total subcutaneous fat comparison passed native review as a site-specific pooled depth reference, with illustrative boundaries. [F01 dry run](../../../working/medical-atlas/production-wave-33-lessons/evidence/body-registration/libhip-f01-placement-registry/r1/occurrence-dry-run.json) · [Adipose comparison review](../../../working/medical-atlas/production-wave-33-lessons/evidence/supervisor/abdominal-sat-depth-comparison-native-a/review-index.json)

## Wave 33 exact anatomy and variation intake

The Optical R2 visitor passed 19 new standalone cutaways across six independently reviewed Synth assets. These include the intrapancreatic common bile duct, intracanalicular optic nerve, mandibular condylar head, the right distal tibial nerve with the corrected local basis, and separate right femoral ossification-centre models at CRL-estimated weeks 24 and 30. The femoral fields use separate specimen cohorts. Their reviewed native comparison preserves both exact source fields. [Standalone browser receipt](../../../working/medical-atlas/production-wave-33-intake/evidence/standalone-core-browser-a/qualia-bundle-stream.json) · [Femoral source comparison](../../../working/medical-atlas/production-wave-33-intake/evidence/supervisor/femoral-ossification-comparison-native-a/review-index.json)

Three additional signed browser cutaways passed for the native abdominal subcutaneous fat depth comparison. Both pooled depth anchors retain distinct tissue addresses and every selective cut preserves the adjacent exterior. Individual body placement, calibration of tissue appearance, region-specific plane fitting and qualified clinical review remain open. [Adipose browser receipt](../../../working/medical-atlas/production-wave-33-intake/evidence/adipose-pair-optical-browser-a/qualia-bundle-stream.json)

## Wave 33 knee landmark replay and follow-up native anatomy

R20 serves 209 indexed bindings, 98 interactive assets, 166 reviewed cutaways and three whole assemblies. The separately served TF005 knee lesson passed exact time, point, play, pause, reverse and rejection controls across a 35.208-second recorded interval. Its interpolation display covers three landmarks. Continuous registered bone geometry and clinical interpretation remain separate gates. [R20 browser receipt](../../../working/medical-atlas/production-wave-33-followup/evidence/supporting/anatomy-wave23/library-demo/browser-r20-optical/receipt.json) · [Knee lesson evidence](../../../working/medical-atlas/production-wave-33-followup/evidence/oks001-measured-interval/browser-handoff.json)

Twelve new exact browser cuts passed for the left coronary ostium, the corrected vastus intermedius attachment reference, and the native Achilles control and focal thickening outlines. Six browser cuts passed on the same-source three-region LibHip assembly, with its local placement and authored trim boundaries explicitly tagged. The whole-body and qualified clinical gates remain open. [Standalone browser cuts](../../../working/medical-atlas/production-wave-33-followup/evidence/standalone-expanded-browser-a/qualia-bundle-stream.json) · [Pelvic assembly cuts](../../../working/medical-atlas/production-wave-33-followup/evidence/supervisor/libhip-m1-three-crop-browser-a/qualia-bundle-stream.json)

The fetal femoral lesson renders the two CRL-estimated age cohorts at a common metric scale. Typed switching from week 24 to 30 and back restored the original image. The unsupported week 27 preserved the state and the native geometry without a request. All six cuts and both direct native tissue picks passed. [Fetal browser receipt](../../../working/medical-atlas/production-wave-33-followup/evidence/femoral-ossification-visitor/qa-browser-b/receipt.json) · [Live readback](../../../working/medical-atlas/production-wave-33-followup/evidence/femoral-ossification-visitor/live-9019-a.json)

## Wave 33 R21 atlas visitor

R21 serves 215 indexed bindings, 103 interactive assets, 184 signed cutaways and three whole assemblies. Chrome verified the new coronary, Achilles, thigh attachment and three-crop pelvic views alongside the earlier release controls. The atlas links the recorded knee landmark player and the separate fetal femoral cohorts at a shared scale. Canonical whole-body placement, clinical interpretation, calibrated tissue optics and longitudinal development remain open. [App browser receipt](../../../working/medical-atlas/production-wave-33-live/evidence/supporting/anatomy-wave23/library-demo/browser-r21-optical/receipt.json) · [Live digest readback](../../../working/medical-atlas/production-wave-33-live/evidence/library-r21-live.json)

## Wave 33 Achilles comparison

The guarded comparison replays six signed sections using the reviewed Synth HMC and pinned Optical R2 runtime. Chrome picked the tagged tendon envelope in both central sections. Compare and Reset retained the selected plane and camera. Both sections outside the local edit matched across cohorts. Rejected actions preserved state, and invalid cold routes loaded no geometry or Portal runtime. The two source cohorts were measured at different anatomic levels. The shared plane is a teaching alignment. Registration to adjacent anatomy, calibrated tissue optics, and clinical review remain open. [Browser receipt](../../../working/medical-atlas/production-wave-33-achilles/evidence/conditions/achilles-guarded-visitor/browser-r1/receipt.json)

## Wave 34 whole pelvis and source gates

The exact Optical R2 runtime rendered all three reviewed LibHip m1 pelvic crops together in their shared source frame. This checkpoint records the three-leaf mount, nonblank image and missing-member rejection. It also records the independent right pubis terminology crosswalk and rejects promotion of the bounded body crop to a canonical whole pubis. [Whole assembly evidence](../../../working/medical-atlas/production-wave-34-evidence/evidence/whole-admission/assembly-browser-review.json) · [F01 source review](../../../working/medical-atlas/production-wave-34-evidence/evidence/f01-evidence/right-pubis-r1/supervisor-handoff.json)

The thoracic junction first-cut failure reproduced on installed Synth. The Achilles appearance packet verified primary tendon spectral measurements and demonstrated a site mismatch and a transfer limitation in the current browser path. Registered anatomy, qualified clinical review and calibrated rendering remain open. [Junction replay](../../../working/medical-atlas/production-wave-34-evidence/evidence/respiratory/junction-recheck/isolated-first-cut.json) · [Native optical contract replay](../../../working/medical-atlas/production-wave-34-evidence/evidence/optics/native-contract-failure.json)

## Wave 34 R22 live visitor

R22 serves 215 indexed entries, 103 interactive assets, 184 signed cutaways and four whole regional assemblies. All three LibHip bone crops now mount together in the atlas. Returning to a signed cut reuses the loaded package. The guarded Achilles lesson is linked from the atlas. [Browser receipt](../../../working/medical-atlas/production-wave-34-live/evidence/supporting/anatomy-wave23/library-demo/browser-r22-optical/receipt.json) · [Live release readback](../../../working/medical-atlas/production-wave-34-live/evidence/library-r22-live.json)

The independent coverage audit verified each indexed package and leaf digest and enumerated sixteen next preflights. The audited evidence provides no approved binding to the complete canonical clinical release inventory. [Coverage summary](../../../working/medical-atlas/production-wave-34-live/evidence/supervisor/coverage-a/coverage-summary.json) · [Next preflights](../../../working/medical-atlas/production-wave-34-live/evidence/supervisor/coverage-a/next-ready.json)

## Wave 34 new native assets and cutaways

Seventeen signed browser cutaways passed across five independently reviewed Synth packages. The new subjects include the Carnegie stage 18 cochlear duct envelope, right talar trochlea, right suprascrotal ductus deferens, left rectus capitis posterior minor and left main bronchus. Each browser cut rechecked its exact geometry and reversible semantic bindings. [Independent review index](../../../working/medical-atlas/production-wave-34-intake/evidence/standalone-review-index.json) · [Browser intake](../../../working/medical-atlas/production-wave-34-intake/evidence/standalone-browser-a/qualia-bundle-stream.json)

Four more native-reviewed entries cover the two parathyroid size references and two observers' measurements from the same non-gravid P031 pelvic MRI. Their browser review is separate. [All nine native review rows](../../../working/medical-atlas/production-wave-34-intake/evidence/intake-review-index.json)

The independently reviewed right lateral geniculate body r2 is held for four nonmanifold edges detected after exact-coordinate welding. The native preview audit reproduced a separate camera clearance problem in very small models and isolated the automatic-fit helper. [Geniculate findings](../../../working/medical-atlas/production-wave-34-intake/evidence/supervisor/neuro-and-development-native-a/neuro/exact-weld-localization.json) · [Camera audit](../../../working/medical-atlas/production-wave-34-intake/evidence/supporting/anatomy-wave35/preview-camera-a/audit.json)

## Wave 34 R23 live visitor

R23 serves 224 indexed entries, 108 interactive assets, 201 signed cutaways and four whole regional assemblies. The new cutaways show the Carnegie stage 18 cochlear duct envelope, right talar trochlea, right suprascrotal ductus deferens, left rectus capitis posterior minor and left main bronchus. The independently reviewed P031 and parathyroid pairs are indexed while their own live visitor checks are open. [Browser release receipt](../../../working/medical-atlas/production-wave-34-r23/evidence/supporting/anatomy-wave23/library-demo/browser-r23-optical/receipt.json) · [Live digest readback](../../../working/medical-atlas/production-wave-34-r23/evidence/library-r23-live.json)

## Wave 34 recorded knee bone playback

The local OKS001 knee lesson rendered all 387 measured poses in their recorded order using the same two Synth-authored bone leaves. Chrome verified both endpoint renderings, both shard boundaries, one distinct paint tick per recorded row, and rejection of an invalid selection. The 35.208-second source interval took 175.563 seconds on the tested software WebGL2 renderer. Playback uses recorded frames only. [Full playback evidence](../../../working/medical-atlas/production-wave-34-motion/evidence/oks001-bone-track/browser-full-a/receipt.json) · [Live lesson](http://127.0.0.1:9021/)

The proof covers the cropped bones and lab acquisition for a single specimen. Joint contact, whole-body placement, clinical interpretation and qualification remain open. [Native handoff](../../../working/medical-atlas/production-wave-34-motion/evidence/oks001-bone-track/candidate-handoff.json) · [Live readback](../../../working/medical-atlas/production-wave-34-motion/evidence/oks001-bone-track/live.json)

## Wave 35 thoracic and repaired brain native review

Independent native review passed separate Synth packages for male T6, female T1 and female T12, each with continuous signed canal paths and exact semantic cutaway bindings. The revised right lateral geniculate body passed five signed cuts and the repaired exact-coordinate topology. The revised right pisiform and left capitate passed native outward orientation and four cutaways each. All six passed reproducible reopens. Their browser and qualified clinical gates remain open. [Native review index](../../../working/medical-atlas/production-wave-35-native/evidence/native-review-index.json) · [Thoracic optical preflight](../../../working/medical-atlas/production-wave-35-native/evidence/supervisor/thoracic-native-a/browser-preflight.json)

The independent packed-topology preflight detects original inverted shells and coincident-vertex failures after packing. Corrected leaves reproduce their passing orientation and topology. [Controlled preflight](../../../working/medical-atlas/production-wave-35-native/evidence/supervisor/packed-topology-preflight-a/audit.json)

## Wave 35 guarded parathyroid comparison

The two adult parathyroid teaching outlines now switch at a common metric scale in a local Qualia lesson. Chrome passed four signed cutaways, real tissue picks, the background miss and invalid state controls. The two transverse cuts show the same modeled thickness on screen. The source measurements describe two separate reference observations. [Local comparison](http://127.0.0.1:9022/) · [Browser evidence](../../../working/medical-atlas/production-wave-35-parathyroid/evidence/supporting/anatomy-wave34/gland-variation/guarded-visitor/qa-browser-a/receipt.json)

Clinical interpretation, gland rank, neck placement and calibrated optics remain open. [Independent native review](../../../working/medical-atlas/production-wave-34-intake/evidence/supervisor/parathyroid-native-a/review-index.json)

The female left first rib, male right twelfth rib and female left fibula passed independent native review and 11 sealed cutaway checks. Their browser gates remain open. [Bone review index](../../../working/medical-atlas/production-wave-35-parathyroid/evidence/supervisor/rib-fibula-native-a/review-index.json)

## Wave 35 optical acceptance and companion viewers

All 41 exact signed cutaways passed on the pinned Optical R2 runtime. The 11 tested assets cover thoracic vertebrae, wrist bones, ribs, fibula, the repaired lateral geniculate body and both parathyroid outlines. The replay checks exact semantic addresses. [Cutaway evidence](../../../working/medical-atlas/production-wave-35-optical/evidence/standalone-browser-a/qualia-bundle-stream.json)

The main bronchus, cochlear duct, fetal renal envelope and talar trochlea also passed intact signed-field rendering, the original cut, restored pixels and direct tagged picking. Both P031 observer views rendered their eight native instances and passed all 12 landmark selections and five signed cuts. The P031 case is non-gravid and keeps gravid placement and soft-tissue registration open. [Intact anatomy viewer](http://127.0.0.1:9024/) · [P031 pelvic measurements](http://127.0.0.1:9023/) · [Intact evidence](../../../working/medical-atlas/production-wave-35-optical/evidence/intact-leaf-visitor/chrome-a/intact-leaf-browser-review.json)

## Wave 35 R24 live anatomy atlas

R24 serves 233 indexed entries, 119 interactive assets, 242 signed cutaways, four whole regional assemblies and four intact signed-field leaves. Chrome verified all eight complete views. Each new intact view passed a direct tissue pick, a background miss and a fixed-camera switch to its reviewed cut. The atlas links to the verified recorded knee, parathyroid and non-gravid pelvic lessons. [Atlas](http://127.0.0.1:8934/) · [Browser receipt](../../../working/medical-atlas/production-wave-35-r24/evidence/supporting/anatomy-wave23/library-demo/browser-r24-optical/receipt.json)

The independent coverage audit and newly compiled maternal dating oracle preserve the unresolved source placement, matched developmental transition and clinical gates. [Coverage matrix](../../../working/medical-atlas/production-wave-35-r24/evidence/supporting/anatomy-wave36/acceptance/review-matrix.json) · [Maternal evidence](../../../working/medical-atlas/production-wave-35-r24/evidence/supporting/anatomy-wave36/maternal-evidence/supervisor-handoff.json)

## Wave 36 viscera and resident measured movement

The new terminal ileum, anterior mitral leaflet and adult pineal signed cutaways passed independent native and Optical R2 section verification. The three models retain their measured and illustrative scope. The palpebral lobule's sealed engineering checks passed, and metric source admission and browser promotion remain held pending its corrigendum. [Native review index](../../../working/medical-atlas/production-wave-36-viscera/evidence/viscera-optical-index.json) · [Optical cutaways](../../../working/medical-atlas/production-wave-36-viscera/evidence/viscera-optical-browser-a/qualia-bundle-stream.json)

The resident knee lesson replayed all 387 exact measured poses in 35.228 seconds for the 35.208-second source interval. Both intact bone fields remained in one native upload. The demonstrated playback uses a 475 × 317 moving buffer and restores a 766 × 512 paused view. Both whole bone picks resolved to typed occurrence evidence. Full-resolution timing and moving cut selections remain open. [Local knee lesson](http://127.0.0.1:9025/) · [Live readback](../../../working/medical-atlas/production-wave-36-viscera/evidence/resident-motion/live.json)

## Wave 36 source and placement evidence

Separate female and male C1 source observations now record five provisional landmarks each. Superior facet centroids, canonical identity decisions and source-to-atlas transforms remain withheld. The separate female same-donor C7/T1 source measurement verified 35 facing-bone intervals. Exact disc geometry, physical contact and atlas placement remain withheld. [C1 decision matrix](../../../working/medical-atlas/production-wave-36-source/evidence/c1-evidence/reviewer-decisions.json) · [C7–T1 Q42 handoff](../../../working/medical-atlas/production-wave-36-source/evidence/c7-t1-evidence/review-handoff.json)

The paired obstetric intake verified its Q42 evidence and forged-frame controls. The reported same-acquisition observation has no admitted public frame, attachment landmark correspondence, and processing authority for a coupled scene. The matched maternal and fetal assembly remains held. [Paired intake handoff](../../../working/medical-atlas/production-wave-36-source/evidence/matched-pregnancy/r1-native/supervisor-handoff.json)

## Wave 36 developmental and skeletal signed surfaces

Independent browser checks passed 20 exact signed cutaways across six new Synth leaves. They cover the right stapes, female talus, male cuboid, detached late-pregnancy anterior uterine wall thickness reference, and two reported fetal spleen cohorts. The right stapes aperture remains open in the signed slice. The fetal cohorts support distinct reference selections. [Skeletal cuts](../../../working/medical-atlas/production-wave-36-surface/evidence/bone-optical-browser-a/qualia-bundle-stream.json) · [Developmental cuts](../../../working/medical-atlas/production-wave-36-surface/evidence/development-optical-browser-a/qualia-bundle-stream.json) · [Independent native index](../../../working/medical-atlas/production-wave-36-surface/evidence/late-optical-index.json)

The separately reviewed female same-donor T1/T12 case-local assembly is indexed with its engineering anchor spacing, exact leaf and cut receipts. Its browser check is separate. Source-to-atlas placement, pregnancy attachment correspondence and qualified clinical gates remain open. [Thoracic assembly review](../../../working/medical-atlas/production-wave-36-surface/evidence/supervisor/female-thoracic-native-a/stage-graph-review-index.json)

The maternal measurement lesson verifies all four published windows. The late UT4 window supports the exact signed thickness patch. The discrete developmental guard preserves the existing venous and renal reference selections and holds unsupported growth. [Maternal lesson](http://127.0.0.1:9026/) · [Live verification](../../../working/medical-atlas/production-wave-36-surface/evidence/maternal-stage-visitor/live-verification.json)

Nine R24 leaves passed additional intact signed-field browser review, with direct picking and fixed-camera cut switching. All 45 exact captures are retained in the proof. [Intact review](../../../working/medical-atlas/production-wave-36-surface/evidence/intact-expansion/chrome-a/portable/intact-leaf-browser-review.json)

## Wave 36 R25 live anatomy atlas

R25 serves 243 indexed entries, 128 interactive assets, 272 signed cutaways, four whole regional assemblies and thirteen intact signed-field views. The integrated browser replay confirmed the intact tissue addresses, paired camera behavior, exact packaged data and application bytes. [Live atlas](http://127.0.0.1:8934/) · [Browser acceptance](../../../working/medical-atlas/production-wave-36-r25/evidence/supporting/anatomy-wave23/library-demo/browser-r25-optical-b/receipt.json)

The new signed controls cover the adult mitral leaflet, terminal ileum, pineal, right stapes, case-specific foot examples, late uterine wall thickness and two discrete fetal spleen references. The local links expose the separately verified maternal ultrasound measurements and measured knee playback. Whole-body fit, gravid attachment correspondence, developmental interpolation, calibrated tissue optics and qualified clinical release remain open. [Maternal lesson](http://127.0.0.1:9026/) · [Recorded knee playback](http://127.0.0.1:9025/)

## Wave 37 verified thoracic visitor and pineal EMF fixture

The T1/T12 visitor renders two signed same-donor reference bones at their verified case-local anchor spacing. The browser physically picked both whole surfaces, both signed cut walls and both canal openings. The exact live visitor passed all thirteen route checks. The two levels retain their bounded source frame and clinical review holds. [Thoracic visitor](http://127.0.0.1:9027/) · [Browser evidence](../../../working/medical-atlas/production-wave-37-thoracic-emf/evidence/supporting/anatomy-wave36/female-thoracic-visitor/r2/browser-a/receipt.json)

The pineal fixture shows an illustrative Synth EMF tint on the original intact and cut anatomy fields in stock Optical R2. The exact disabled, displaced and cleared controls agree. The experiment verifies local presentation and unchanged geometry. Photometric calibration and broader atlas integration remain open. [Colour acceptance](../../../working/medical-atlas/production-wave-37-thoracic-emf/evidence/emf-tissue/browser-acceptance-c/pixel-acceptance.json)

The revised female C7 signed leaf passed native review and five browser cutaways. Its vertebral canal is supported by continuous signed-field probes. Fine facets, lateral foramina and matched C7–T1 placement remain open. [C7 browser checks](../../../working/medical-atlas/production-wave-37-thoracic-emf/evidence/c7-optical-browser-a/qualia-bundle-stream.json)

The fetal spleen comparison verifies two discrete cohort envelopes at the same physical scale, six signed cutaways, exact biological picks and guarded rejection of unsupported age, growth and placement. The pineal colour lesson verifies the user-controlled illustrative EMF tint on the intact surface and exact cutaway. Installed native SHACL still fails the pinned release replay. See the [lesson and SHACL checkpoint](../../../working/medical-atlas/production-wave-37-lessons/queue.q42).

## Wave 38 intact and appearance intake

Eleven cleared-state intact signed-field views passed physical tissue selection, a background miss and a fixed-camera signed cut switch. The graph also pins the independently tested Synth pineal appearance HMC for the existing intact gland and midsagittal view. These are separate from calibrated tissue appearance and qualified anatomy release. [Intact review](../../../working/medical-atlas/production-wave-38-visual/evidence/intact-expansion/chrome-a/portable/intact-leaf-browser-review.json) · [Wave dispatch](../../../working/medical-atlas/production-wave-38-visual/evidence/dispatch.json)

## Wave 38 atlas R26 and native review

R26 streams 129 interactive Synth assets with 277 signed cutaways, 24 intact signed-field leaves and four regional assemblies. Its reviewed pineal control demonstrates exact reversible illustrative colour on the intact gland and midsagittal section. Independent review also advanced new detached adult, developmental and regional teaching anatomy. [Live atlas](http://127.0.0.1:8934/) · [Browser acceptance](../../../working/medical-atlas/production-wave-38-native/evidence/supporting/anatomy-wave23/library-demo/browser-r26-optical-c/receipt.json)

The isolated QualiaDB correction passed all 39 pinned clinical atlas SHACL controls. The installed Synth release must integrate the correction and pass the same fixture suite. The matched pregnancy source survey admits five measured labour observations, while the common prenatal 3D frame and qualified review remain open. [SHACL handoff](../../../working/medical-atlas/production-wave-38-native/evidence/native-shacl/handoff.json) · [Pregnancy evidence](../../../working/medical-atlas/production-wave-38-native/evidence/pregnancy-evidence/supervisor-handoff-r3.json)

## Wave 38 cervical and wrist evidence

Female C7 r3 preserves the central canal and source-supported left transverse passage in the exact signed field. Independent native review regenerated eight byte-identical cut descriptors and retained the distinction between two Q42 opening identities and the shared native pick address. The wrist capsule preserves 15 source-clocked poses and exact source-frame witnesses for original Synth radial and scaphoid geometry. These results precede body registration, articular contact and qualified clinical decisions. [C7 review](../../../working/medical-atlas/production-wave-38-field/evidence/supervisor/c7-r3-native-a/stage-graph-review-index.json) · [Wrist evidence](../../../working/medical-atlas/production-wave-38-field/evidence/motion-evidence/mayo-wrist/supervisor-handoff.json)

## Wave 38 atlas R27

R27 streams seven additional Synth anatomy references and 27 additional cutaways. The library now includes distinct parotid comparison states, the adult hilar duct junction, the late fetal gallbladder outline, the female T6 canal reference, the adult vaginal compartment and the right ventricular moderator band. The exact terminal ileum and pineal EMF teaching tints are available on their intact signed fields and reviewed sections. Local browser acceptance checked native tissue picks and clearing both tints. [Live atlas](http://127.0.0.1:8934/) · [R27 browser acceptance](../../../working/medical-atlas/production-wave-38-r27/evidence/supporting/anatomy-wave23/library-demo/browser-r27-optical/receipt.json)

A separate browser run passed all eight exact female C7 r3 cuts, including the three oriented to the source-supported left transverse passage. The live atlas continues to show its previously verified C7 r2 views while r3 integration, more specific aperture picking and clinical review remain open. [C7 browser evidence](../../../working/medical-atlas/production-wave-38-r27/evidence/c7-r3-optical-a/qualia-bundle-stream.json)

The live skin microscope shows the independently selectable epidermis and papillary dermis, four signed cuts, reading-scale labels and masks that hold the inactive sibling whole. [Local skin lesson](http://127.0.0.1:9030/) · [Browser acceptance](../../../working/medical-atlas/production-wave-38-r27/evidence/skin-microscope/chrome-d/approved-browser-proof.json)

## Wave 39 scaphoid and production dispatch

The independently reviewed same-case adult female right scaphoid passed four guarded browser cutaways with verified source-coordinate scope. Measured wrist poses, same-frame assembly, and articular contact retain distinct acceptance gates. Parallel work covers developmental renal anatomy, female thoracic anatomy, an additional optic nerve region, renal artery variation and atlas lesson integration. [Scaphoid browser proof](../../../working/medical-atlas/production-wave-39-scaphoid/evidence/scaphoid-optical/qualia-bundle-stream.json) · [Wave assignments](../../../working/medical-atlas/production-wave-39-scaphoid/evidence/dispatch.json)

## Wave 39 regional models and visitor evidence

The same-case female right distal radius passed five signed cuts. The nominal week 21 right fetal kidney teaching envelope passed three. The female T1, T6 and T12 case-local assembly passed intact native selection, signed cut selection and missing-member tests. A staged microscope and three staged condition routes passed separate browser checks. Whole-body placement, tissue fidelity limits, growth correspondence and qualified review remain explicit in the queue.

## Wave 39 independent native review and C7 selection

Six additional scoped assets passed independent native review. They cover the right wrist motion assembly, female T3, two optic nerve measurement surfaces and two detached renal artery patterns. A separate browser pilot resolved distinct C7 aperture pointers with signed field selection and pixel checks. Browser admission for the six native candidates, qualified clinical review and body placement retain their own gates where applicable. Wave 40 work is linked in the graph.

## Wave 39 live atlas R28

R28 is live on the local atlas. It adds C7 r3, the female right scaphoid and distal radius, the nominal week 21 right fetal kidney envelope, the female T1/T6/T12 case-local assembly, and the same-origin skin microscope. Three exact selections open the guarded gallbladder or Achilles lesson baseline. Chrome passed 92 registered section cases, all 29 whole views and both illustrative EMF fields with no runtime exceptions. The accompanying graph pins five same-export thoracic stations and keeps body placement, contact, exact native C7 aperture IDs and qualified clinical review open. [Live atlas](http://127.0.0.1:8934/) · [Skin microscope](http://127.0.0.1:8934/lessons/skin-microscope/)

## Wave 40 field and appearance checkpoint

Guarded Optical R2 verified the existing right retrobulbar optic core and sheath measurement surfaces, female T3, and detached renal branching patterns. New signed cutaways for the infraorbital nerve teaching span, pancreatic body and duct teaching section, closed fossa ovalis, female T9 and right ejaculatory duct advanced from independent native review into browser verification. The optional left main bronchus teaching tint passed aligned, disjoint, off and clear tests on its signed intact view and carina-near cut. The graph retains material, placement, detailed anatomical correspondence and qualified clinical review gates.

## Wave 40 developmental and vascular cuts and wrist lesson

Twelve additional browser cuts passed across the detached week 24 and 30 fetal bladder lumen references and the two documented aortic stem variation clips. The separate live Qualia wrist lesson passed native pose and signed cut selection, exact sample timing and restoration of the full-resolution native viewer. Source cohort limits, whole-body registration, joint contact, installed validation and qualified clinical gates stay recorded in the graph. [Wrist lesson](http://127.0.0.1:9032/)

## Wave 40 live atlas R30

R30 streams 156 interactive entries and 379 signed cutaways from 272 indexed bindings. It includes the two fetal bladder stages, the renal and aortic variant clips, additional thoracic canal references, the optional left main bronchus tint and the same-origin C7 openings lesson. Exact main browser QA passed 106 selected section cases, all 29 whole views, all three illustrative tints, the skin microscope and the three typed condition links. The review adds separately verified native results for the five-station thoracic and right talar-body teaching assets. [Live atlas](http://127.0.0.1:8934/) · [C7 openings](http://127.0.0.1:8934/lessons/c7-r3-openings/) · [Wrist motion](http://127.0.0.1:9032/)

## Wave 41 browser and placement evidence

The right talar-body teaching window passed three native signed Chrome cuts. The optional fibula tint passed exact foreground, background, native selection and clear-state verification. The five-station thoracic run passed the intact checks and reproduced the T9 signed opening, with a focused-view pick still under review. The cervical handoff records the exact HOLO proxy branch and the work required to verify true raymarch pixels across all levels. A male body-frame audit pins the source rib chirality problem and prepares the corrective r2 scope for independent review.

## Wave 41 regional review and staged R31

The corrective male right twelfth rib passed independent source-handedness and native cut review. Its proximal holdout exceeds the placement tolerance. The five-station thoracic visitor passed its intact checks and four of five physical section views, with T12 camera occlusion held. The R31 atlas package reproduced exactly and passed its 16 same-origin wrist HTTP checks. Live promotion depends on the integrated visitor replay.

## Wave 41 live atlas R31

R31 now serves 158 interactive entries and 382 signed cutaways from 274 indexed entries. Chrome passed 107 signed cutaway cases, all 29 whole views, all four illustrative EMF cues, the two C7 apertures, the skin microscope and the three condition links. The integrated wrist lesson passed 15 measured poses, six signed sections and native restoration after clocked playback. The graph also records exact true-scale placental capillary and corrective rib browser cuts, plus a targeted pass on the T12 physical section. Whole-body placement, full clinical acceptance and strict cervical HOLO raymarch verification remain open. [Live atlas](http://127.0.0.1:8934/) · [Right wrist motion](http://127.0.0.1:8934/lessons/mayo-p3-wrist-motion/)

## Wave 42 completion checkpoint

Independent Wave 42 review on Synth 0.0.41.21 accepted seven scoped teaching leaves and recorded two fails. The graph is mixed and not promoted. Native authoring rework remains on `AX-THORACIC`, `AX-LUMBAR`, `AX-CERVICOTHORACIC` and `AX-PELVIS-BASE`.

Pass-scoped original packages: Carnegie stage 19 and 23 femoral morphology; Dietz 2005 resting levator hiatus; Haaksma 2022 right midaxillary and midclavicular costal diaphragm patches; HIVE NonAD_03 inferior calcaneal and distal tibial windows. Each passed independent strict reopen, HOLO v2 `0x0306`, SDFB, CBLD and embedded Q42 readback.

The Visible Human Male T6 plus right 12th rib r3 two-instance `seal_leaf_assembly_10d` frame failed independent review (no assembly SDFB, zero cutaways, 12-triangle scaffold preview). Independent Optical R2 WebGL2 rendered the rib-r3 longitudinal-bow cutaway and failed bidirectional semantic pick of `#bone-envelope`. Producer and supervisor receipts disagree; the supervisor fail is retained.

CPU mesh-free HOLO oracle passed 28 of 28 C1–C7 cases, 84 of 84 aperture seeds and 21 of 21 LoD occupancy flips. GPU framebuffer qualification remains 0 of 28. An isolated `load_holo_strict` wasm kit was compiled without touching `target`, `target-studio` or `target-prod`.

Queue counts: blocked 1, reviewed-draft 7, partial 76, waiting 16, evidence-preflight 1, pending-release-review 3, future 1. Candidate bindings 243. Verified library bindings 40. [Activity](../../../working/medical-atlas/production-wave-42/activity.json) · [Queue](../../../working/medical-atlas/production-wave-42/queue.json) · [Q42](../../../working/medical-atlas/production-wave-42/queue.q42) · [Readback](../../../working/medical-atlas/production-wave-42/query-verification.json)

## Wave 43 overhaul checkpoint

Wave 43 is the live production queue. Synth 0.0.41.21 native parametric leaves advanced four Track A rework jobs without flipping `nativeAuthoring`. FOUND-IDS stays blocked. FOUND-LEDGER stays partial at 19 of 39 installed native SHACL controls, unchanged from 0.0.41.20.

Pass-scoped engineering candidates: female T2/T4/T5 teaching envelopes; T7/T8 closed-arch native-b leaves; native-b L1–L5 through-canal leaves; C7–T1 disc leaf; L5–S1 native-c through-going nucleus; sacrum, right hip and left hip native-a leaves; NonAD_03 right ankle capsule/retinaculum sleeve. Two-tier AREF/INST frames, the Wave 42 T6 plus rib-12 assembly, and organs teaching envelopes are withheld from candidate assets.

Queue counts: blocked 1, reviewed-draft 7, partial 78, waiting 14, evidence-preflight 1, pending-release-review 3, future 1. Candidate bindings 259. Verified library bindings 40. Waiting dropped 16 to 14 because `AX-LUMBOSACRAL` and `LIMB-ANKLE-JOINTS` became partial. [Activity](../../../working/medical-atlas/production-wave-43/activity.json) · [Queue](../../../working/medical-atlas/production-wave-43/queue.json) · [Q42](../../../working/medical-atlas/production-wave-43/queue.q42) · [Readback](../../../working/medical-atlas/production-wave-43/query-verification.json)

## Wave 44 remainder checkpoint

Wave 44 is the live production queue. Synth 0.0.41.21 CLI (`SHA-256: 8f482ddbda9bf10644d927b88e6f6a25159f6f4ace2f8bcd087a06382a177e04`) compiled `queue.n3` to `queue.q42` (`quin_count` 21206, `lex_terms` 16383). SPARQL readback against `C:/github/synth/production/wave44-queue.q42` confirmed `FOUND-IDS` blocked, `nativeAuthoring` rework on the four Track A jobs, and the new partial overlays. MCP `synth-mcp.exe` remains 0.0.41.20; its companion compile `anatomy-wave44-queue.q42` is not the canonical vault.

Pass-scoped engineering candidates added this wave: female T10/T11 closed-arch native-b leaves; C7–T4 disc chain completion (T1–T2 native-c, T2–T3, T3–T4); alveolar-septal-capillary r1 teaching leaf; right elbow capsule/annular sleeve and distal-humerus teaching envelope. Two-tier AREF/INST frames, the Wave 42 T6 plus rib-12 assembly, the bony-pelvis station chart, and the elbow station chart remain withheld. `nativeAuthoring` stays rework.

Queue counts: blocked 1, reviewed-draft 7, partial 80, waiting 12, evidence-preflight 1, pending-release-review 3, future 1. Candidate bindings 267. Verified library bindings 40. Waiting dropped 14 to 12 because `CARD-MICRO` and `LIMB-ELBOW-JOINTS` became partial. [Activity](../../../working/medical-atlas/production-wave-44/activity.json) · [Queue](../../../working/medical-atlas/production-wave-44/queue.json) · [Q42](../../../working/medical-atlas/production-wave-44/queue.q42) · [Readback](../../../working/medical-atlas/production-wave-44/query-verification.json)

## Wave 45 remainder checkpoint

Wave 45 is the live production queue. Synth 0.0.41.21 CLI (`SHA-256: 8f482ddbda9bf10644d927b88e6f6a25159f6f4ace2f8bcd087a06382a177e04`) compiled `queue.n3` to `queue.q42` (`quin_count` 21370, `lex_terms` 16518). SPARQL readback against `C:/github/synth/production/wave45-queue-r2.q42` confirmed `FOUND-IDS` blocked, `nativeAuthoring` rework on the four Track A jobs, T6 candidate replacement of the Wave 38 schematic (`ac535197`) with closed-arch native-b (`6250b39d`), and the new partial overlays. The first Wave 45 compile (`wave45-queue.q42`, `c974d326`) is superseded because `add_candidates` originally skipped the same-URI T6 row.

Pass-scoped engineering candidates added this wave: female T6 closed-arch native-b; female T4–T5 and T5–T6 through-going disc leaves; right deltoid teaching envelope. EMBRYO-01-06 CS01–CS06 stage records are partial with `geometryStatus=gap` and no `.hmc`/`.10d` candidate assets. Two-tier AREF/INST frames, the Wave 42 T6 plus rib-12 assembly, and disc station charts remain withheld. `nativeAuthoring` stays rework.

Queue counts: blocked 1, reviewed-draft 7, partial 83, waiting 9, evidence-preflight 1, pending-release-review 3, future 1. Candidate bindings 270. Verified library bindings 40. Waiting dropped 12 to 9 because `AX-THORACIC-JOINTS`, `MUSC-UPPER` and `EMBRYO-01-06` became partial. [Activity](../../../working/medical-atlas/production-wave-45/activity.json) · [Queue](../../../working/medical-atlas/production-wave-45/queue.json) · [Q42](../../../working/medical-atlas/production-wave-45/queue.q42) · [Readback](../../../working/medical-atlas/production-wave-45/query-verification.json)

## Wave 46 remainder checkpoint

Wave 46 is the live production queue. Synth 0.0.41.21 CLI compiled `queue.n3` to `queue.q42` (`quin_count` 21467, `lex_terms` 16601). SPARQL readback against `C:/github/synth/production/wave46-queue.q42` confirmed `FOUND-IDS` blocked, `nativeAuthoring` rework on the four Track A jobs, and in-place replacement of the Wave 43 boxy T2/T4/T5 teaching envelopes with closed-arch native-b leaves.

Pass-scoped engineering candidates this wave: female T2 (`d9117188`, axial lumen 2152, FMA `fma9187`), T4 (`c2cfc7e4`, 2106, `fma9248`) and T5 (`a5eb558b`, 1876, `fma9922`) closed-arch native-b; female T6–T7 through-going disc (`c4ebdb2d`, 12362, `fma13503`) bound to Wave 45 T6 native-b (`6250b39d`). AX-THORACIC stays 16 candidates (replace-by-id). AX-THORACIC-JOINTS has 3 candidates. Station-chart AREF/INST frames remain withheld. `nativeAuthoring` stays rework. T7–T8 disc native-c is in independent review and is not in this snapshot.

Queue counts: blocked 1, reviewed-draft 7, partial 83, waiting 9, evidence-preflight 1, pending-release-review 3, future 1. Candidate bindings 271. Verified library bindings 40. [Activity](../../../working/medical-atlas/production-wave-46/activity.json) · [Queue](../../../working/medical-atlas/production-wave-46/queue.json) · [Q42](../../../working/medical-atlas/production-wave-46/queue.q42) · [Readback](../../../working/medical-atlas/production-wave-46/query-verification.json)

## Wave 47 remainder checkpoint

Wave 47 is the live production queue. Synth 0.0.41.21 CLI compiled `queue.n3` to `queue.q42` (`quin_count` 21500, `lex_terms` 16629). SPARQL readback against `C:/github/synth/production/wave47-queue.q42` confirmed `AX-THORACIC-JOINTS` partial with four disc candidates and `nativeAuthoring` rework on the four Track A jobs.

Pass-scoped this wave: female T7–T8 through-going disc native-c (`511bf76f`, axial lumen 12313, FMA `fma13504`) bound to T7/T8 closed-arch native-b (`868987ab` / `b336296a`). Station-chart withheld. T8–T9 disc is in production and is not in this snapshot.

Queue counts: blocked 1, reviewed-draft 7, partial 83, waiting 9, evidence-preflight 1, pending-release-review 3, future 1. Candidate bindings 272. Verified library bindings 40. [Activity](../../../working/medical-atlas/production-wave-47/activity.json) · [Queue](../../../working/medical-atlas/production-wave-47/queue.json) · [Q42](../../../working/medical-atlas/production-wave-47/queue.q42) · [Readback](../../../working/medical-atlas/production-wave-47/query-verification.json)

## Wave 48 remainder checkpoint

Wave 48 is the live production queue. Synth 0.0.41.21 CLI compiled `queue.n3` to `queue.q42` (`quin_count` 21576, `lex_terms` 16681). SPARQL readback against `C:/github/synth/production/wave48-queue.q42` confirmed `AX-THORACIC-JOINTS` partial with five disc candidates, `AX-THORACIC` reviewed-draft with 16 candidates after in-place T9 replace-by-id, `FOUND-IDS` blocked, and `nativeAuthoring` rework on the four Track A jobs. Prefixed predicates bind; candidate facts live on `job:…:candidate:N` nodes.

Pass-scoped this wave: female T8–T9 through-going disc native-c (`98a9506b`, axial lumen 12934, FMA `fma13505`) bound to T8 closed-arch native-b (`b336296a`); female T9 closed-arch native-b (`d80f9167`, axial lumen 1376, FMA `fma10014`) replacing the Wave 40 import_mesh schematic (`183e40ee`). Station-chart withheld. Gallbladder teaching envelope independently pass-scoped and withheld (`b9d574e4`; mesh AABB 67.14 mm; `bbox_diagonal_m` 1.829 m is field-brick/KLOD scaleFail openScope). `nativeAuthoring` stays rework.

Queue counts: blocked 1, reviewed-draft 7, partial 83, waiting 9, evidence-preflight 1, pending-release-review 3, future 1. Candidate bindings 273. Verified library bindings 40. [Activity](../../../working/medical-atlas/production-wave-48/activity.json) · [Queue](../../../working/medical-atlas/production-wave-48/queue.json) · [Q42](../../../working/medical-atlas/production-wave-48/queue.q42) · [Readback](../../../working/medical-atlas/production-wave-48/query-verification.json)

## Wave 49 remainder checkpoint

Wave 49 is the live production queue. Synth 0.0.41.21 CLI compiled `queue.n3` to `queue.q42` (`quin_count` 21686, `lex_terms` 16755). SPARQL readback against `C:/github/synth/production/wave49-queue.q42` confirmed `AX-THORACIC-JOINTS` partial with six disc candidates, `AX-THORACIC` reviewed-draft with 17 candidates after appending the T6 costal-facet overlay, `FOUND-IDS` blocked, `PILOTS` waiting with zero candidate assets, and `nativeAuthoring` rework on the four Track A jobs. Prefixed predicates bind on `SELECT ?p ?o`; candidate facts live on `job:…:candidate:N` nodes. `AX-THORACIC` `a:state` needs `--limit 200`.

Pass-scoped this wave: female T9–T10 through-going disc native-c (`0174b3a0`, axial lumen 12942, FMA `fma13506`) bound to Wave 48 T9 closed-arch native-b (`d80f9167`) and T10 closed-arch native-b (`e43fb32a`); female T6 costal-facet overlay native-a (`a0985158`, FMA `fma9945` facets `fma12040`–`fma12043` / `fma11868`–`fma11869`) bound to T6 native-b (`6250b39d`) without rewriting that leaf. Station-chart and T6 AREF/INST binding withheld. PILOTS X01 inventory independently pass-scoped and withheld. Gallbladder teaching envelope stays withheld. `nativeAuthoring` stays rework.

Queue counts: blocked 1, reviewed-draft 7, partial 83, waiting 9, evidence-preflight 1, pending-release-review 3, future 1. Candidate bindings 275. Verified library bindings 40. [Activity](../../../working/medical-atlas/production-wave-49/activity.json) · [Queue](../../../working/medical-atlas/production-wave-49/queue.json) · [Q42](../../../working/medical-atlas/production-wave-49/queue.q42) · [Readback](../../../working/medical-atlas/production-wave-49/query-verification.json)

## Wave 50 remainder checkpoint

Wave 50 is the live production queue. Synth 0.0.41.21 CLI compiled `queue.n3` to `queue.q42` (`quin_count` 21759, `lex_terms` 16807). SPARQL readback against `C:/github/synth/production/wave50-queue.q42` confirmed `AX-THORACIC-JOINTS` partial with seven disc candidates, `AX-THORACIC` reviewed-draft with 17 candidates after in-place T12 replace-by-id, `FOUND-IDS` blocked, `PILOTS` waiting with zero candidate assets, and `nativeAuthoring` rework on the four Track A jobs.

Pass-scoped this wave: female T10–T11 through-going disc native-c (`207078c4`, axial lumen 13197, FMA `fma13507`) bound to T10 closed-arch native-b (`e43fb32a`) and T11 closed-arch native-b (`b2342b17`); female T12 closed-arch native-b (`7b6fcad1`, axial lumen 2504, FMA `fma10081`) replacing the Wave 35 schematic (`bba6dd77`). Station-chart withheld. `nativeAuthoring` stays rework.

Queue counts: blocked 1, reviewed-draft 7, partial 83, waiting 9, evidence-preflight 1, pending-release-review 3, future 1. Candidate bindings 276. Verified library bindings 40. [Activity](../../../working/medical-atlas/production-wave-50/activity.json) · [Queue](../../../working/medical-atlas/production-wave-50/queue.json) · [Q42](../../../working/medical-atlas/production-wave-50/queue.q42) · [Readback](../../../working/medical-atlas/production-wave-50/query-verification.json)

## Wave 51 remainder checkpoint

Wave 51 is the live production queue. Synth 0.0.41.21 CLI compiled `queue.n3` to `queue.q42` (`quin_count` 21789, `lex_terms` 16835). SPARQL readback against `C:/github/synth/production/wave51-queue.q42` confirmed `AX-THORACIC-JOINTS` partial with eight disc candidates, `AX-THORACIC` reviewed-draft with 17 candidates, `FOUND-IDS` blocked, `PILOTS` waiting with zero candidate assets, and `nativeAuthoring` rework on the four Track A jobs.

Pass-scoped this wave: female T11–T12 through-going disc native-c (`21bbce43`, axial lumen 13471, FMA `fma13508`) bound to T11 closed-arch native-b (`b2342b17`) and T12 closed-arch native-b (`7b6fcad1`). Station-chart withheld. Polar boolean stair-step teeth remain openScope. `nativeAuthoring` stays rework.

Queue counts: blocked 1, reviewed-draft 7, partial 83, waiting 9, evidence-preflight 1, pending-release-review 3, future 1. Candidate bindings 277. Verified library bindings 40. [Activity](../../../working/medical-atlas/production-wave-51/activity.json) · [Queue](../../../working/medical-atlas/production-wave-51/queue.json) · [Q42](../../../working/medical-atlas/production-wave-51/queue.q42) · [Readback](../../../working/medical-atlas/production-wave-51/query-verification.json)

## Wave 52 remainder checkpoint

Wave 52 is the live production queue. Synth 0.0.41.21 CLI compiled `queue.n3` to `queue.q42` (`quin_count` 21819, `lex_terms` 16863). SPARQL readback against `C:/github/synth/production/wave52-queue.q42` confirmed `AX-THORACIC-JOINTS` partial with nine disc candidates, `AX-THORACIC` reviewed-draft with 17 candidates, `FOUND-IDS` blocked, `PILOTS` waiting with zero candidate assets, and `nativeAuthoring` rework on the four Track A jobs.

Pass-scoped this wave: female T12–L1 through-going disc native-c (`292fcb1f`, axial lumen 13388, FMA `fma13509`) bound to T12 closed-arch native-b (`7b6fcad1`) and L1 native-b (`15521604`). Station-chart withheld. Polar boolean stair-step teeth remain openScope. `nativeAuthoring` stays rework.

Queue counts: blocked 1, reviewed-draft 7, partial 83, waiting 9, evidence-preflight 1, pending-release-review 3, future 1. Candidate bindings 278. Verified library bindings 40. [Activity](../../../working/medical-atlas/production-wave-52/activity.json) · [Queue](../../../working/medical-atlas/production-wave-52/queue.json) · [Q42](../../../working/medical-atlas/production-wave-52/queue.q42) · [Readback](../../../working/medical-atlas/production-wave-52/query-verification.json)

## Wave 53 remainder checkpoint

Wave 53 is the live production queue. Synth 0.0.41.21 CLI compiled `queue.n3` to `queue.q42` (`quin_count` 21856, `lex_terms` 16898). SPARQL readback against `C:/github/synth/production/wave53-queue.q42` confirmed `AX-LUMBAR` reviewed-draft with seven candidates (Wave 43 L1–L5 native-b retained plus L2/L4 pedicle-facet native-c), `AX-THORACIC-JOINTS` partial with nine disc candidates including T12–L1, `FOUND-IDS` blocked, `PILOTS` waiting with zero candidate assets, and `nativeAuthoring` rework on the four Track A jobs.

Pass-scoped this wave: female L2 pedicle/facet native-c (`5d01ad9f`, axial canal 2264, FMA `fma13073`) and female L4 pedicle/facet native-c (`8e776a27`, axial canal 1932, FMA `fma13075`) bound to Wave 43 native-b leaves (`f46d4ea6` / `5343f3b1`). Canal-rim boolean spikes remain openScope. `nativeAuthoring` stays rework.

Queue counts: blocked 1, reviewed-draft 7, partial 83, waiting 9, evidence-preflight 1, pending-release-review 3, future 1. Candidate bindings 280. Verified library bindings 40. [Activity](../../../working/medical-atlas/production-wave-53/activity.json) · [Queue](../../../working/medical-atlas/production-wave-53/queue.json) · [Q42](../../../working/medical-atlas/production-wave-53/queue.q42) · [Readback](../../../working/medical-atlas/production-wave-53/query-verification.json)

## Wave 54 remainder checkpoint

Wave 54 is the live production queue. Synth 0.0.41.21 CLI compiled `queue.n3` to `queue.q42` (`quin_count` 21909, `lex_terms` 16946). SPARQL readback against `C:/github/synth/production/wave54-queue.q42` confirmed `AX-LUMBAR` reviewed-draft with ten candidates (Wave 43 L1–L5 native-b retained, L2/L4 pedicle-facet native-c retained, plus L1/L3/L5 pedicle-facet native-c), `AX-THORACIC-JOINTS` partial with nine disc candidates including T12–L1, `FOUND-IDS` blocked, `PILOTS` waiting with zero candidate assets, and `nativeAuthoring` rework on the four Track A jobs.

Pass-scoped this wave: female L1 pedicle/facet native-c (`492a72df`, axial canal 2350, FMA `fma13072`), female L3 pedicle/facet native-c (`46255769`, axial canal 2150, FMA `fma13074`), and female L5 pedicle/facet native-c (`8cb95ded`, axial canal 2140, FMA `fma13076`) bound to Wave 43 native-b leaves (`15521604` / `683b1a5f` / `110610d4`). L3 recovered E701 by sequential envelope∪child unions. L5 recovered E701 by unioning facets before pedicles. Canal-rim boolean spikes remain openScope. L1/L5 sagittal/coronal lumen 0 with patent superior shots remain openScope. `nativeAuthoring` stays rework.

Queue counts: blocked 1, reviewed-draft 7, partial 83, waiting 9, evidence-preflight 1, pending-release-review 3, future 1. Candidate bindings 283. Verified library bindings 40. [Activity](../../../working/medical-atlas/production-wave-54/activity.json) · [Queue](../../../working/medical-atlas/production-wave-54/queue.json) · [Q42](../../../working/medical-atlas/production-wave-54/queue.q42) · [Readback](../../../working/medical-atlas/production-wave-54/query-verification.json)

## Wave 56 remainder checkpoint

Wave 56 is the live production queue. Synth 0.0.41.21 CLI compiled `queue.n3` to `queue.q42` (`quin_count` 22305, `lex_terms` 17197). SPARQL readback against `C:/github/synth/production/anatomy-wave56-queue.q42` confirmed `105/105` job parity, `FOUND-IDS` blocked, and `nativeAuthoring` rework on `AX-THORACIC`, `AX-LUMBAR`, `AX-CERVICOTHORACIC`, and `AX-PELVIS-BASE`.

Nine independently pass-scoped candidates were appended (Wave 45/46 T2/T4/T5/T6 native-b leaves retained; Wave 55 right-hip r2 retained). L1/L5 `:r3` native-e and native-f independently failed canal-rim boolean icicles and were not staged. Remaining Track A geometry/SKL2 openScope keeps `nativeAuthoring` at rework.

Queue counts: blocked 1, reviewed-draft 7, partial 83, waiting 9, evidence-preflight 1, pending-release-review 3, future 1. Candidate bindings 295. Verified library bindings 40. [Activity](../../../working/medical-atlas/production-wave-56/activity.json) · [Queue](../../../working/medical-atlas/production-wave-56/queue.json) · [Q42](../../../working/medical-atlas/production-wave-56/queue.q42) · [Readback](../../../working/medical-atlas/production-wave-56/query-verification.json)

## Wave 57 remainder checkpoint

Wave 57 is the live production queue. Synth 0.0.41.21 CLI compiled `queue.n3` to `queue.q42` (`quin_count` 22717, `lex_terms` 17428). SPARQL readback against `C:/github/synth/production/anatomy-wave57-queue.q42` confirmed `105/105` job parity, `FOUND-IDS` blocked, and `nativeAuthoring` rework on `AX-THORACIC`, `AX-LUMBAR`, `AX-CERVICOTHORACIC`, and `AX-PELVIS-BASE`.

Eight independently pass-scoped candidates were appended (Wave 56 leaves retained; neurocranium native-b staged, native-a receipt kept as superseded evidence). All eight Wave 57 packages are teaching-solid or teaching-primitive overlays/bones. Remaining Track A geometry/SKL2 openScope keeps `nativeAuthoring` at rework.

Queue counts: blocked 1, evidence-preflight 1, future 1, partial 83, pending-release-review 3, reviewed-draft 7, waiting 9. Candidate bindings 303. [Activity](../../../working/medical-atlas/production-wave-57/activity.json) · [Queue](../../../working/medical-atlas/production-wave-57/queue.json) · [Q42](../../../working/medical-atlas/production-wave-57/queue.q42) · [Readback](../../../working/medical-atlas/production-wave-57/query-verification.json)

## Wave 58 remainder checkpoint

Wave 58 Track A closure sealed with unique vault `C:\\github\\synth\\production\\anatomy-wave58-queue.q42`. SPARQL 105/105. Staged pass/pass-scoped packages: T6 :r3, T5–T12 facet SKL2, L1 :r4 / L4 :r3 / L5 :r4 canal, L1–L5 interlocking facets :r2, C7–T5 ligaments, right hip :r4, SI+pubic :r2. Sacrum :r4 independently failed (S3/S4 faceted rims) and was not staged. Track A `nativeAuthoring` stays `rework` (L2/L3 canals, T2/T4/T5 envelopes, nuchae cranial to C7, pelvis cotyloid/S3-S4/pubic-pick).

## Wave 59 remainder checkpoint

Wave 59 sealed with unique vault `C:/github/synth/production/anatomy-wave59-queue.q42`. Staged pass/pass-scoped: C0-C1-C2 native-b, neurocranium r3, viscerocranium r3, L5-S1 r3, embryo CS01-CS06 r1. Fail-not-staged (rewrites live): ankle native-b ovoid, wrist IRI collapse, enteric ovoid. Track A nativeAuthoring stays rework. FOUND-IDS blocked.

## Dispatch and review

1. Pick independent ready jobs, freeze a bounded element slice, and record the exact input revisions, worker, owned output directory and required evidence. Resolve Q42 labels from the local biomedical reference volumes and bind external references as evidence.
2. Author geometry with Synth operations in editable VibeScript. Control coordinates, measured bounds and independent tests can come from scripts. A Vibe that only emits precomputed vertices and faces is a technical reference pending native reauthoring. Retain each native leaf independently, with landmarks, member digests and a reference-only assembly where the job involves registration, motion or multiple elements. Verify the embedded license and the attribution and source bindings. On the current build, the ordinary seal carries a license and source fingerprint. The provenance-aware path also binds authoring metadata.
3. Run the relevant mechanical and structural checks on sealed outputs. Through-canals and lumens need section or continuous-path evidence. Articulation needs nominal and moved positions, plus clear scope for contacts and tolerances. Capture registered native views and actual runtime receipts for visitor claims.
4. A supervisor checks a worker's output against the pinned source and receipts, inspects the visual evidence, and records precise findings. Rework creates a new staged revision. Preserve previous candidates and proof.
5. Pass along compatible engineering-reviewed drafts for scoped downstream work. Keep parent release gates for anatomy, clinical education, development, provenance and field-only behavior. The atlas audit checks every applicable per-element row and every job in release scope.

Wave 13 adds 13 independently checked field leaves in 10 original Synth HMCs, including two detached fetal pons anchors. A fourteenth leaf, the renal narrowing teaching revision, passed independent package, section and semantic checks and awaits browser review. The staged browser tests for thirteen leaves passed field, section and semantic checks on directly reported WebGL2. The shell’s WebGPU display label was incorrect. An exact EMF pilot carries a queryable field binding and displays a grayscale diagnostic. The surface images stayed identical before and after EMF load, keeping colour open. Five adult tissue jobs and further reproductive and placental leaves are in production. [Supervisory receipts](../../../working/medical-atlas/production-wave-13/independent-review/review-index-thirteen.json) · [EMF pilot](../../../working/medical-atlas/production-wave-13/spectral/review.md) · [Review readback](../../../working/medical-atlas/production-wave-15-world/query-verification.json)

The graph has separate states for active production, rework, partial and complete draft engineering review, evidence preflight, a concrete blocker, and future work. Record verified and open scope explicitly when a job delivers a subset. Downstream jobs that need the whole assignment remain waiting for that handoff. `a:hasCandidateAsset` records staged exact HMC and 10D bindings while review remains open. `a:hasVerifiedAsset` records the existing reviewed library bindings. `a:nativeAuthoring` keeps native geometry rework visible even when an older reference passed its technical checks. Such rework holds atlas coverage review. Current field-only failures remain attached to the platform job and do not stop unrelated original asset authoring.

Run the [queue builder](build_production_queue.py) with a wave activity JSON and a new snapshot directory. It checks all parent assignments, dependencies, evidence paths, and reviewer attribution. Compile the emitted N3 data with Synth's Turtle-compatible format and query the Q42 snapshot with the installed CLI. The parent release-plan receipts continue to be evaluated by [packet_status.py](packet_status.py).

## Wave 60 checkpoint

Wave 60 binds 370 assets (40 verified and 330 candidates). The eight reviewed packages passed coordinator and independent review for the scopes in their receipts. JSON and sealed Q42 agree on all 105 jobs. Queue SHA-256: `4f31c22cf081dd442e6d75d26208e47b7af2f30a70243232fa7ea114581af281`.

Copyright (c) 2026 Timothy Charles Holborn · CC BY-NC-ND 4.0 https://creativecommons.org/licenses/by-nc-nd/4.0/

## Wave 61 checkpoint

Wave 61 binds 378 assets (40 verified and 338 candidates). The eight reviewed packages passed coordinator and independent review for the scopes in their receipts. JSON and sealed Q42 agree on all 105 jobs. Queue SHA-256: `6d9120f429af29dea06cdfe50818aa661a46db4adcc846fc41f0726aa4ecb7c9`.

Copyright (c) 2026 Timothy Charles Holborn · CC BY-NC-ND 4.0 https://creativecommons.org/licenses/by-nc-nd/4.0/

## Wave 62 checkpoint

Wave 62 adds eight distinct assets with thirteen job bindings. The queue has 391 asset-to-job bindings (40 verified and 351 candidates). The eight reviewed packages passed coordinator and independent review for the scopes in their receipts. JSON and sealed Q42 agree on all 105 jobs. Queue SHA-256: `5d5e52e01efa8512ff11ca45dee5beecbba0ab583c18eadec841f76b06008ac5`.

Copyright (c) 2026 Timothy Charles Holborn · CC BY-NC-ND 4.0 https://creativecommons.org/licenses/by-nc-nd/4.0/

## Wave 63 checkpoint

Wave 63 binds 399 assets (46 verified and 353 candidates). The eight reviewed packages passed coordinator and independent review for the scopes in their receipts. JSON and sealed Q42 agree on all 105 jobs. Queue SHA-256: `1e3597b0da5437213e7bdbe6ffe8a8d34ad7fc31012f9c5bbd6f8583e0294659`.

Copyright (c) 2026 Timothy Charles Holborn · CC BY-NC-ND 4.0 https://creativecommons.org/licenses/by-nc-nd/4.0/

## Wave 64 checkpoint

Wave 64 binds 407 assets (46 verified and 361 candidates). The eight reviewed packages passed coordinator and independent review for the scopes in their receipts. JSON and sealed Q42 agree on all 105 jobs. Queue SHA-256: `2b3ff897fc52b7cda2460f13eae2e27d9d0db22a5d7408046ee44af88fb63339`.

Copyright (c) 2026 Timothy Charles Holborn · CC BY-NC-ND 4.0 https://creativecommons.org/licenses/by-nc-nd/4.0/

## Wave 65 checkpoint

Wave 65 binds 415 assets (46 verified and 369 candidates). The eight reviewed packages passed coordinator and independent review for the scopes in their receipts. JSON and sealed Q42 agree on all 105 jobs. Queue SHA-256: `507dfa589c563d821038e7e8d29713b8e754a3d4dc48bd27bce2a747acfdd6b9`.

Copyright (c) 2026 Timothy Charles Holborn · CC BY-NC-ND 4.0 https://creativecommons.org/licenses/by-nc-nd/4.0/

## Wave 66 checkpoint

Wave 66 binds 423 assets (46 verified and 377 candidates). The eight reviewed packages passed coordinator and independent review for the scopes in their receipts. JSON and sealed Q42 agree on all 105 jobs. Queue SHA-256: `54c00310576e3a7e3933faf656c360cedb33955dfa65415415cb24fee8e7e3ac`.

Copyright (c) 2026 Timothy Charles Holborn · CC BY-NC-ND 4.0 https://creativecommons.org/licenses/by-nc-nd/4.0/

## Wave 67 checkpoint

Wave 67 binds 431 assets (46 verified and 385 candidates). The eight reviewed packages passed coordinator and independent review for the scopes in their receipts. JSON and sealed Q42 agree on all 105 jobs. Queue SHA-256: `efd05ed1d9128d490f58fce2f7851e77e751ff2bbe83e55b434f7cbcb575c4a3`.

Copyright (c) 2026 Timothy Charles Holborn · CC BY-NC-ND 4.0 https://creativecommons.org/licenses/by-nc-nd/4.0/

## Wave 68 checkpoint

Wave 68 binds 441 assets (46 verified and 395 candidates). The eight reviewed packages passed coordinator and independent review for the scopes in their receipts. JSON and sealed Q42 agree on all 105 jobs. Queue SHA-256: `2033f8d4c28590a7e5d54495063e8cd60cbd8aa804cefdfed36cfc9d2ccab8a7`.

Copyright (c) 2026 Timothy Charles Holborn · CC BY-NC-ND 4.0 https://creativecommons.org/licenses/by-nc-nd/4.0/

## Wave 69 checkpoint

Wave 69 binds 464 assets (46 verified and 418 candidates). All 105 jobs have a checked canonical active representative. The release inventory and historical naming exceptions are recorded separately. JSON and sealed Q42 agree on all 105 jobs. Queue SHA-256: `5d82dea2e5dfc98449888e7e7b7e88b3e5c5ac86e0868b34414546ec61965cc9`.

Copyright (c) 2026 Timothy Charles Holborn · CC BY-NC-ND 4.0 https://creativecommons.org/licenses/by-nc-nd/4.0/

## Wave 70 checkpoint

Wave 70 binds 472 assets (46 verified and 426 candidates). The 105 jobs map to 101 distinct canonical packages. Clinical release is held pending qualified review. The release inventory and historical naming exceptions are recorded separately. JSON and sealed Q42 agree on all 105 jobs. Queue SHA-256: `126be528ae0142422173aa9b885297f2ef0c92dafba1e0587d112524aa9d9d15`.

Copyright (c) 2026 Timothy Charles Holborn · CC BY-NC-ND 4.0 https://creativecommons.org/licenses/by-nc-nd/4.0/

## Wave 71 checkpoint

Wave 71 binds 479 assets (46 verified and 433 candidates). The 105 jobs map to 105 distinct canonical packages. Clinical release is held pending qualified review. The release inventory and historical naming exceptions are recorded separately. JSON and sealed Q42 agree on all 105 jobs. Queue SHA-256: `0120012e54644cde54d6a4cc6abf4e2bdfbf6399c5d4b574722a1aeed795e536`.

Copyright (c) 2026 Timothy Charles Holborn · CC BY-NC-ND 4.0 https://creativecommons.org/licenses/by-nc-nd/4.0/

## Wave 72 checkpoint

Wave 72 binds 479 assets (46 verified and 433 candidates). The 105 jobs map to 105 distinct canonical packages. Clinical release is held pending qualified review. The release inventory and historical naming exceptions are recorded separately. JSON and sealed Q42 agree on all 105 jobs. Queue SHA-256: `8f5997ab096a82afbb8c0bfbdb05ac1d915e96f2f3c3b9dcaf456397b0f50f84`.

Copyright (c) 2026 Timothy Charles Holborn · CC BY-NC-ND 4.0 https://creativecommons.org/licenses/by-nc-nd/4.0/

## Wave 73 checkpoint

Wave 73 binds 487 assets (46 verified and 441 candidates). The 105 jobs map to 105 distinct canonical packages. Clinical release is held pending qualified review. The release inventory and historical naming exceptions are recorded separately. JSON and sealed Q42 agree on all 105 jobs. Queue SHA-256: `dea3a03a94937aa85aa1d2ad31f52425fe690a4394b41ebbb0c672f8eb7b3384`.

Copyright (c) 2026 Timothy Charles Holborn · CC BY-NC-ND 4.0 https://creativecommons.org/licenses/by-nc-nd/4.0/

## Wave 74 checkpoint

Wave 74 binds 495 assets (46 verified and 449 candidates). The 105 jobs map to 105 distinct canonical packages. Clinical release is held pending qualified review. The release inventory and historical naming exceptions are recorded separately. JSON and sealed Q42 agree on all 105 jobs. Queue SHA-256: `121bf75621ef52b00353e93de9d0c6132ba4b21669d3c6439683c13258b21101`.

Copyright (c) 2026 Timothy Charles Holborn · CC BY-NC-ND 4.0 https://creativecommons.org/licenses/by-nc-nd/4.0/

## Wave 75 checkpoint

Wave 75 binds 498 assets (148 verified and 350 candidates). The 105 jobs map to 105 distinct canonical packages. Clinical release is held pending qualified review. The release inventory and historical naming exceptions are recorded separately. JSON and sealed Q42 agree on all 105 jobs. Queue SHA-256: `aa791644820ed8da1cf1b7291a6764202a466f1b4bcb4a90899db0ecb4b52f71`.

Copyright (c) 2026 Timothy Charles Holborn · CC BY-NC-ND 4.0 https://creativecommons.org/licenses/by-nc-nd/4.0/

## Wave 76 checkpoint

Wave 76 binds 506 assets (156 verified and 350 candidates). The 105 jobs map to 105 distinct canonical packages. Clinical release is held pending qualified review. The release inventory and historical naming exceptions are recorded separately. JSON and sealed Q42 agree on all 105 jobs. Queue SHA-256: `96756f3d8473b4d71a16d5439aa872c18601d8e1c4a479d4db8a880965d3450b`.

Copyright (c) 2026 Timothy Charles Holborn · CC BY-NC-ND 4.0 https://creativecommons.org/licenses/by-nc-nd/4.0/

## Wave 77 checkpoint

Wave 77 binds 514 assets (164 verified and 350 candidates). The 105 jobs map to 105 distinct canonical packages. Clinical release is held pending qualified review. The release inventory and historical naming exceptions are recorded separately. JSON and sealed Q42 agree on all 105 jobs. Queue SHA-256: `6e8e5cf9ca1a7c29b5be142af37f072c7b58ffb8ee10f84e4b06dbc1a3096f8f`.

Copyright (c) 2026 Timothy Charles Holborn · CC BY-NC-ND 4.0 https://creativecommons.org/licenses/by-nc-nd/4.0/

## Wave 78 checkpoint

Wave 78 binds 518 assets (183 verified and 335 candidates). The 105 jobs map to 105 distinct canonical packages. Clinical release is held pending qualified review. The release inventory and historical naming exceptions are recorded separately. JSON and sealed Q42 agree on all 105 jobs. Queue SHA-256: `cc0915cc61c5e4abfead073fed073dd2a855a219614809df7881a05f489b2ed2`.

Copyright (c) 2026 Timothy Charles Holborn · CC BY-NC-ND 4.0 https://creativecommons.org/licenses/by-nc-nd/4.0/

## Wave 79 checkpoint

Wave 79 binds 526 assets (191 verified and 335 candidates). The 105 jobs map to 105 distinct canonical packages. Clinical release is held pending qualified review. The release inventory and historical naming exceptions are recorded separately. JSON and sealed Q42 agree on all 105 jobs. Queue SHA-256: `1df425a4c94ca9e18bfc6dcad211360d3938f0d2f14581aa59e2da45f17501dd`.

Copyright (c) 2026 Timothy Charles Holborn · CC BY-NC-ND 4.0 https://creativecommons.org/licenses/by-nc-nd/4.0/

## Wave 80 checkpoint

Wave 80 binds 534 assets (199 verified and 335 candidates). The 105 jobs map to 105 distinct canonical packages. Clinical release is held pending qualified review. The release inventory and historical naming exceptions are recorded separately. JSON and sealed Q42 agree on all 105 jobs. Queue SHA-256: `511dbd43a9d64420aed2e477d6309a058da59a4103886e24acd41d639125cd72`.

Copyright (c) 2026 Timothy Charles Holborn · CC BY-NC-ND 4.0 https://creativecommons.org/licenses/by-nc-nd/4.0/

## Wave 81 checkpoint

Wave 81 binds 538 assets (203 verified and 335 candidates). The 105 jobs map to 105 distinct canonical packages. Clinical release is held pending qualified review. The release inventory and historical naming exceptions are recorded separately. JSON and sealed Q42 agree on all 105 jobs. The final Q42 SHA-256 is `77318484b269fa1e0641ea0a5548b195e2c4794270a1301c14374160aba03e8e`.

All 48 upgraded jobs retain their original regional five-file sets. The development and runtime indexes bind 101 final five-file sets each, the coverage index binds 103, and the master index binds 104. The queue resolves all 235 historical naming exceptions. [Active release](../../../working/medical-atlas/production-wave-81/active-release.json) · [Receipt integrity](../../../working/medical-atlas/production-wave-81/receipt-integrity.json)

Copyright (c) 2026 Timothy Charles Holborn · CC BY-NC-ND 4.0 https://creativecommons.org/licenses/by-nc-nd/4.0/

## Wave 82 checkpoint

Wave 82 binds 546 assets (211 verified and 335 candidates). The 105 jobs map to 105 distinct canonical packages. Clinical release is held pending qualified review. The release inventory and historical naming exceptions are recorded separately. JSON and sealed Q42 agree on all 105 jobs. Queue SHA-256: `14ec9eb5b739c28e4075bcb4a67d8ab4e688d503c908420bf64cf295238a7067`.

Copyright (c) 2026 Timothy Charles Holborn · CC BY-NC-ND 4.0 https://creativecommons.org/licenses/by-nc-nd/4.0/

## Wave 83 checkpoint

Wave 83 binds 554 assets (219 verified and 335 candidates). The 105 jobs map to 105 distinct canonical packages. Clinical release is held pending qualified review. The release inventory and historical naming exceptions are recorded separately. JSON and sealed Q42 agree on all 105 jobs. Queue SHA-256: `f1f2086f0f3a6d8b764bb84d2e544dec542f27984d80982433441d39bd034a0a`.

Copyright (c) 2026 Timothy Charles Holborn · CC BY-NC-ND 4.0 https://creativecommons.org/licenses/by-nc-nd/4.0/

## Wave 84 checkpoint

Wave 84 binds 559 assets (224 verified and 335 candidates). The 105 jobs map to 105 distinct canonical packages. Clinical release is held pending qualified review. The release inventory and historical naming exceptions are recorded separately. JSON and sealed Q42 agree on all 105 jobs. The final Q42 SHA-256 is `decb8a1d5bf18cc571260cb8b46da7bdf63daf5c322b6d686953bb1fa18d1cdb`.

All 64 upgraded jobs retain their original regional five-file sets. The development and runtime indexes bind 101 final five-file sets each, the coverage index binds 103, and the master index binds 104. The current ledger and queue resolve 235 historical identities to their primary successors, with 147 retained regional components and 88 retained primary snapshots. [Default queue](../../../working/medical-atlas/production-wave-84/queue.json) · [Active release](../../../working/medical-atlas/production-wave-84/active-release.json) · [Receipt integrity](../../../working/medical-atlas/production-wave-84/receipt-integrity.json)

Copyright (c) 2026 Timothy Charles Holborn · CC BY-NC-ND 4.0 https://creativecommons.org/licenses/by-nc-nd/4.0/

## Wave 84 distribution

The [publication inventory](../../../distribution/medical-atlas/distribution-active-release.json) resolves all 105 primary and 64 regional packages under distribution paths. The [readiness receipt](../../../distribution/medical-atlas/publication-readiness-receipt.json) records the native hashes, viewer checks and hosting limits.
