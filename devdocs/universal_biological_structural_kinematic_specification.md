# RFC Specification & Comprehensive Implementation Plan: Universal Biological Structural, Kinematic, Densitometric & Morphological Calibration Framework

* **Status:** Comprehensive Architectural Specification & Engineering Implementation Plan (v2.0)
* **Target Subsystems:**
  * `QualiaDB` (`crates/qualia-core-db`, `crates/qualia-cooperative-core`, `crates/wellfare-core`, `crates/qualia-seal-10d`, `crates/qualia-client-core` — `.q42` 48-byte `NQuin`s, CBOR-LD, N3/SHACL)
  * `Etalon` (`crates/etalon-render`, `crates/etalon-core`, `prism` — WebGPU / WGSL, `.10d` `SKL2`, `.m64` Mode `0x05`)
  * `Hypermedia-Production` & `Synth` (`crates/asset-production-vibe` — `.hmc`, 148-morphism catalog, `living_world_anatomy`)
  * `Poet` & `VibeScript` (Human-first co-authoring, `aura`/`pulse` neuromuscular channels, Epistemic & Densitometric Viewport Lenses)
  * `Anatomy` (`C:\github\anatomy` — SHACL ontologies, clinical/comparative research, `.vibe` organ & full-body production masters)
* **Domain Scope:** Human Clinical, Geriatric, Orthopedic, Obstetric & Ergonomic Anatomy; Comparative Vertebrate & Invertebrate Fauna; Paleobiology; and Vascular Flora (FSPM)

---

## 1. Purpose, Philosophy & Architectural Mandate

### 1.1 Human & Ecological Empowerment
The primary purpose of modeling anatomy, biomechanics, and tissue constitution across `QualiaDB` and `Etalon` is human-centric understanding and scientific clarity: enabling individuals, clinicians, researchers, educators, and creators to understand how their own bodies work, how aging, disease, or injury alter bone density, muscle quality, and functional mobility, how rehabilitation or surgical interventions restore function, and how living (and extinct) organisms inhabit and respond to the physical world around them.

To uphold that mission, biological models must never operate as opaque black boxes or brittle visual puppets. Every structural element, joint limit, and tissue property must carry transparent epistemic provenance, physical truthfulness, and clear semantic meaning so that a person inspecting a clinical scan or self-measured body profile in `poet`, or simulating an ecosystem via `synth`, can distinguish directly measured reality from measurement-derived inference, clinical record extraction, statistical priors, or creative exploration.

### 1.2 Why Unify Human Clinical Anatomy and General Fauna/Flora?
Conventional software splits biological representation into two incompatible worlds:
1. **Entertainment & Hypermedia Pipelines:** Rely on ad-hoc, artist-rigged acyclic joint trees and surface-mesh skin weights (Linear Blend Skinning / Dual Quaternion Skinning) that lack internal anatomical truth, closed kinematic loops, bone/muscle density distributions, or cross-species homology.
2. **Clinical & STEM Biomechanics:** Rely on isolated, computationally heavy Finite Element Method (FEM) meshes or human-only musculoskeletal definitions that cannot scale to interactive real-time environments, personal longitudinal health tracking, or comparative biology.

Maintaining a separate "Human Anatomy Engine" alongside a separate "Fauna/Flora Skeleton Engine" across `QualiaDB` and `Etalon` would duplicate WGSL physics kernels, fracture cross-species evolutionary reasoning, and force `synth` (agent-driven synthesis) and `poet` (human-led co-authoring) to maintain dual `.hmc` (Hypermedia Container) pipelines.

**Core Architectural Mandate:**  
All biological load-bearing, articulatory, constitutive, and locomotive systems—spanning humans, terrestrial tetrapods, teleost and cartilaginous fishes, arthropods, hydrostatic invertebrates, extinct paleobiological taxa, and vascular flora—shall share a single **Universal Structural, Kinematic, Densitometric & Morphological Calibration Framework**. Within this unified architecture, the **Human Anatomy & Clinical Mobility Mandate** serves as the flagship high-resolution clinical, biomechanical, and physiological specialization layered directly onto the universal biological substrate.

---

## 2. Normative Terminology & Four-Layer Architecture

To keep epistemological semantics cleanly separated from real-time GPU math, the architecture enforces strict terminology and four repository boundaries:

* **Canonical Reference Prior:** The baseline ontological graph, topological landmark atlas, and statistical geometric/constitutive archetype for a given taxon (e.g., *Homo sapiens*, *Macropus rufus*, *Salmo salar*, *Eucalyptus regnans*) stored in `QualiaDB`.
* **Empirical Grounding:** The process of anchoring a model to real-world physical measurements (such as flexible tape-measure circumferences, clinical DEXA/CT/MRI/ultrasound imaging, veterinary radiographs, paleontological micro-CT, or botanical LiDAR) with explicit instrument, date, and uncertainty provenance.
* **Morphological & Constitutive Calibration:** The non-destructive geometric, kinematic, and densitometric adaptation of a Canonical Reference Prior to match an individual subject's proportions, bone mineral density ($\text{BMD}$), muscle density/quality, body mass distribution, developmental/gestational stage, injury, or pathology.
* **Epistemic Provenance:** Explicit multi-dimensional metadata attached to every structural assertion recording *how* that structure is known, *when* it was observed vs. recorded, *what instrument or document* supplied it, and *how fast* its biological validity decays over time.

| Layer | Subsystem & Formats | Core Theoretical Responsibility | Primary Consumers |
| :--- | :--- | :--- | :--- |
| **L1: Ontological, Homological & Epistemic Graph** | `QualiaDB` (`.q42` 48-byte `NQuin`s, CBOR-LD, N3/SHACL) | Taxonomic priors, evolutionary homology, cyclic joint connectivity, 7-tier epistemic provenance, observation methods, 4-axis temporal validity | `synth` validation, `poet` semantic inspection, clinical/STEM queries |
| **L2: Constitutive Matter, Densitometry & Spatial Fields** | `QualiaDB` / `Etalon` (`.m64` Mode `0x05`, `.10d` `SKL2` / `SSM1`) | Cortical/trabecular bone density ($\rho_{\text{app}}, \text{BV/TV}$), muscle density ($\text{HU}_{\text{muscle}}, \text{IMAT}$), fiber fields $\mathbf{a}_0(\mathbf{X})$, SDF fascia, SSM deltas | Parametric asset generation, surgical/clinical tissue & fracture modeling |
| **L3: Biomechanical, Constitutive & Kinematic Compute** | `Etalon` (WGSL Compute Kernels) | Parallel Featherstone DCA dynamics, Cosserat rods, soft-tissue VBD/XPBD, Hill muscles, Mechanostat remodeling, mobility & fracture-risk evaluation | Real-time viewport physics, inverse dynamics, gait, load & fall-risk simulation |
| **L4: Hypermedia & Co-Authoring Runtime** | `.hmc`, `VibeScript`, `synth`, `poet` | `did:q42` element addressing, `aura`/`pulse` neuromuscular actuation, progressive LOD streaming, Epistemic & Densitometric viewport lenses | Human-first authoring (`poet`) and agent-assisted synthesis (`synth`) |

---

## 3. Ontological Logic & Cross-Species Homology (`QualiaDB`)

### 3.1 Generalizing Beyond Rigid "Bones"
Defining a skeleton strictly as an internal tree of mineralized bones fails across cartilaginous fishes, flexible dermal fin rays, insect exoskeletons, octopuses, and woody plants. In `QualiaDB`, the upper structural ontology defines four foundational primitives:
1. **`bio:StructuralSupportElement`:** Any biological volume, strut network, or shell capable of bearing compressive, tensile, bending, torsional, or hydrostatic pressure loads (`EndoskeletalBone`, `CartilageElement`, `CalcifiedTesseraeCartilage`, `CosseratAxialElement`, `ExoskeletalSclerite`, `HydrostaticChamber`, `FascialAponeurosisSheet`, `LignifiedMetamer`).
2. **`bio:KinematicArticulation`:** Any topological boundary, synovial cavity, or compliant zone governing relative motion and force transmission between structural elements (`SynovialDiarthrosis`, `CartilaginousSymphysis`, `FibrousSuture`, `ArthrodialCuticularHinge`, `CompliantFlexuralZone`, `ScapulothoracicGlidingPlane`, `ClosedLoopConstraint`).
3. **`bio:ActuationPathway`:** Any contractile, hydraulic, or turgor-driven mechanism applying wrench/torque across articulations via defined topological attachment landmarks (`PennateSkeletalMuscle`, `SmoothMuscleSheet`, `CardiacMyocardium`, `ApodemeFiberBundle`, `HydrostaticMuscularHydrostat`, `TurgorReactionWoodZone`, `PassiveLigamentRetinaculum`).
4. **`bio:ConstitutiveTissueDomain`:** The spatially varying material and metabolic state of a structural or contractile element—capturing cortical/trabecular bone mineral density, trabecular microarchitecture, cartilage proteoglycan/water state, muscle myofibrillar density vs. fatty infiltration (myosteatosis), and wood heartwood/sapwood lignification.

### 3.2 Alignment with Open Comparative & Clinical Anatomy Standards
`.q42` schemas align via CBOR-LD context mappings with established biological and clinical ontologies:
* **Uberon & VSAO (Vertebrate Skeletal Anatomy Ontology):** Unifies skeletal, cartilaginous, and dermal bone hierarchies across mammals, birds, reptiles, amphibians, and fishes. Models skeletal elements independently of fixed joint assumptions—allowing N3 rules to reason cleanly across homologous transformations (e.g., tetrapod forelimbs and fish pectoral fins, or developmental fusion of sacral vertebrae).
* **Foundational Model of Anatomy (FMA), RadLex & LOINC/SNOMED Clinical Overlay:** Satisfies the **Human Anatomy & Clinical Mandate** by extending vertebrate base classes with high-density human clinical landmarks, cranial sutures, synovial bursae, neurovascular foramina, dental phenomics, ISB joint coordinate systems, RadLex imaging descriptors (`C:\github\anatomy\master\knowledge\shapes\radlex-anatomy.shacl.ttl`), DICOM study/series metadata (`dicom-healthcare.shacl.ttl`), and LOINC/UCUM clinical observation codes.
* **Invertebrate & Exoskeletal Extensions (CARO / Arthropod Ontologies):** Captures cuticular sclerites, arthrodial hinge membranes, internal muscle-attachment invaginations (apodemes/endosternites), cuticular biomineralization ($\text{CaCO}_3$ calcified vs. uncalcified chitin), and pressurized coelomic/hemolymph chambers.
* **Functional-Structural Plant Models (Plant Ontology / FSPM):** Represents trunks, branches, petioles, and roots as serial lignified metamers driven by cambial secondary growth, xylem hydraulic conductance, and cellular turgor.

### 3.3 Cyclic Property Graphs & Topological Landmarks Over Parent-Child Trees
Standard animation rigs force skeletons into Directed Acyclic Trees, breaking natural closed kinematic loops and baking muscle attachments to fragile vertex indices. In `.q42` and `.10d` `SKL2`:
* **Cyclic Property Graph:** Structural connectivity is stored using directional predicates (`bio:articulatesWith`, `bio:hasLoopClosureConstraint`, `bio:hasOriginLandmark`, `bio:hasInsertionLandmark`, `bio:hasViaPointLandmark`, `bio:wrapsAroundSurface`, `bio:enclosesCavity`, `bio:developsFrom`). Spanning trees and loop-closure constraints are compiled deterministically for `Etalon` at runtime, preserving anatomical fidelity for the human ribcage-sternum-clavicle-scapula complex, radius-ulna radioulnar linkage, pelvic ring, avian furcula, and teleost/arthropod four-bar linkages.
* **Resolution-Independent Topological Landmarks (`did:q42` Surface Anchors):** Every osteological landmark (e.g., `lesser_trochanter`, `gluteal_tuberosity`, `coracoid_process`), articular facet boundary, and retinacular pulley is addressed by a canonical `did:q42` identifier mapped to surface patch barycentric coordinates `(element_id, primitive_id, u, v, normal_offset_m)`. Remeshing, LOD decimation, or subject-specific NRICP deformation preserves every attachment without manual re-rigging.

---

## 4. Epistemic Provenance, Observational Modality & Temporal Validity

When helping a patient understand an MRI-derived joint model, a DEXA bone density scan, or a self-measured anthropometric fit, guiding a veterinarian through an orthopedic plan, or reconstructing a fossil taxon, the system must never conflate direct physical readouts, measurement-derived 3D inferences, documentary transcriptions, statistical priors, or artistic choices.

### 4.1 Seven-Tier Epistemic Provenance Lattice
A single flat `epistemic:Observed` flag is inadequate because a 3D anatomical parameter inferred from a tape-measure circumference, a bone surface segmented directly from a 3T clinical MRI, and a measurement transcribed from an older clinical discharge summary have fundamentally different error structures and provenance chains. Leveraging `QualiaDB`'s 48-byte `NQuin` architecture and context graphs, every `did:q42` structural assertion and morphological/constitutive calibration delta carries one of **seven normative Epistemic Provenance states**:

```mermaid
flowchart LR
    subgraph Raw["1. Empirical / Documentary Inputs"]
        R1["Direct Sensor / Imaging\n(CT, MRI, DEXA, Ultrasound, LiDAR)"]
        R2["Physical Anthropometry\n(Tape Measure, Caliper, Scale, Goniometer)"]
        R3["Clinical Record / Document\n(FHIR, Narrative Report, Literature Table)"]
    end

    subgraph Epistemic["2. Normative Epistemic Tier (.q42)"]
        E1["epistemic:DirectlyObserved\n(1:1 physical quantity readout)"]
        E2["epistemic:InferredFromObservation\n(Computed from subject observations\nvia named transfer formula)"]
        E3["epistemic:ExtractedFromRecord\n(Parsed/transcribed from document\n+ reported underlying modality)"]
        E4["epistemic:LongitudinallyProjected\n(Time-projected via growth, healing,\ngestation, or remodeling kinetics)"]
        E5["epistemic:StatisticallyCalibrated\n(Population SSM / allometric prior)"]
        E6["epistemic:PhylogeneticallyBracketed\n(Witmer EPB Level I / II / III)"]
        E7["epistemic:AuthorialIntent\n(Deliberate clinical test or creative pose)"]
    end

    R1 --> E1
    R2 --> E1
    E1 -->|"Transfer Formula\n(e.g. Tape->SSM, HU->E)"| E2
    R3 --> E3
    E3 -->|"If used as input to\n3D/constitutive formula"| E2
    E1 & E2 & E3 -->|"Elapsed Δt + Decay/Growth Model"| E4
```

1. **`epistemic:DirectlyObserved`**  
   The asserted anatomical, kinematic, or densitometric quantity is a direct physical readout of that same quantity (e.g., a 3D bone surface segmented directly from a clinical CT/MRI DICOM series, an areal BMD value from a DEXA scan, a 6-DoF bone trajectory from biplanar X-ray fluoroscopy [XROMM], or a raw waist circumference scalar measured with a flexible anthropometric tape). Requires `phenomenonTime`, `acquisitionTime`, `hasObservationMethod`, `observerRole`, and `uncertaintyInterval`.
2. **`epistemic:InferredFromObservation`**  
   A 3D geometric, kinematic, or constitutive parameter computed deterministically from one or more `DirectlyObserved` (or `ExtractedFromRecord`) measurements of *this specific subject* via a named transfer function or inverse model—for example:
   * Inferring 3D abdominal/pelvic soft-tissue contours and SSM shape weights ($\mathbf{b}$) from physical tape-measure waist/hip/limb circumferences and gravimetric scale mass;
   * Inferring local orthotropic bone elastic modulus $E(\mathbf{X})$ and yield stress $\sigma_{\text{yield}}(\mathbf{X})$ from quantitative CT Hounsfield Units ($\text{HU} \to \rho_{\text{app}} \to E$);
   * Inferring functional muscle maximum isometric stress from CT muscle radiodensity ($\text{HU}_{\text{muscle}}$) or MRI fat fraction ($\text{PDFF}$);
   * Inferring internal joint rotation centers or muscle forces from external optical motion-capture markers and force plates.
   Requires `derivedFromObservation` (linking 1..N source assertions), `hasInferenceFormula` (canonical IRI/hash of the equation), and `propagatedUncertainty`.
3. **`epistemic:ExtractedFromRecord`**  
   An observation or anatomical parameter obtained indirectly from a clinical health record (EHR/FHIR), radiology narrative report, surgical note, pathology report, museum catalog, or published scientific table rather than direct sensor ingest. Records a two-stage provenance chain: the documentary extraction provenance (`extractedFromDocument`, `documentDate`, `extractionMethod`, `claimLifecycleStatus` from `wellfare_core::clinical::ClaimStatus`) *plus* the underlying reported clinical/measurement modality (`reportedPhenomenonDate`, `reportedObservationMethod`).
4. **`epistemic:LongitudinallyProjected`**  
   A subject-specific parameter projected forward or backward in time from an earlier observation of the *same individual* using a deterministic biological progression, gestational, ontogenetic growth, fracture-healing, or bone/muscle remodeling model (`projectedFromObservation`, `temporalDeltaSeconds`, `projectionModelIri`, `freshnessConfidence`).
5. **`epistemic:StatisticallyCalibrated`**  
   Completed, regularised, or interpolated using population-validated Statistical Shape/Density Models (SSMs/SDMs) or allometric scaling laws ($Y = Y_0 M^b$) where subject-specific measurements are absent or partial (e.g., estimating distal femur condyles when a clinical hip scan has a truncated field of view, accompanied by `sourcePopulationCohort`, `sampleSize`, and confidence intervals).
6. **`epistemic:PhylogeneticallyBracketed`**  
   Reconstructed across evolutionary homologs using Witmer's Extant Phylogenetic Bracket (`epbLevel` I, II, or III)—for example, inferring missing theropod dinosaur articular cartilage thickness, pneumatic bone cavities, or muscle attachment sites from living crocodilian and avian sister taxa (`bracketTaxa`, `osteologicalCorrelateLandmark`).
7. **`epistemic:AuthorialIntent`**  
   Deliberately posed, sculpted, stylized, or hypothetically modified in `poet` or generated by `synth` (e.g., simulating a proposed surgical osteotomy angle, testing a hypothetical weight-loss or resistance-training target, or crafting a fictional creature).

### 4.2 Observation Method, Instrument & Documentary Taxonomy (`q42:ObservationMethod`)
Every empirical assertion must specify its acquisition method under `https://ns.webizen.org/epistemic/method#` (`q42m:`) and its `q42:ObserverRole` (`SelfMeasured`, `PeerMeasured`, `ClinicianMeasured`, `ISAKCertified`, `AutomatedSensor`, `CuratorExtracted`):

| Category | Canonical Method IRIs (`q42m:*`) | Required / Typical Protocol Metadata |
| :--- | :--- | :--- |
| **1. Direct Physical Anthropometry** (`q42m:PhysicalAnthropometry`) | `FlexibleTapeCircumference`, `LinearAnthropometry_Stadiometer`, `InfantLengthBoard`, `OsteometricBoard`, `SlidingCaliper`, `SpreadingCaliper`, `SkinfoldCaliper`, `GravimetricScale`, `BioelectricalImpedance_BIA`, `ClinicalGoniometer`, `DigitalInclinometer` | Anatomical landmark site (e.g. ISAK waist/hip/mid-thigh), posture (`StandingErect`, `Supine`, `Seated`), tape tension, calibration tolerance, `ObserverRole`. |
| **2. Volumetric, Planar & Densitometric Imaging** (`q42m:VolumetricAndPlanarImaging`) | `DEXA_ArealDensitometry`, `ClinicalCT_Quantitative_QCT`, `ClinicalCT_Standard`, `HR_pQCT_Microarchitecture`, `MicroCT_Synchrotron`, `ClinicalMRI_Structural` (`T1w`/`T2w`/`PD`), `ClinicalMRI_DixonPDFF` (fat fraction), `ClinicalMRI_DTI` (fiber tractography), `DiagnosticUltrasound_2D`, `DiagnosticUltrasound_3D`, `ShearWaveElastography`, `QuantitativeUltrasound_Calcaneal`, `PlanarRadiograph_XRay`, `EOS_SlotScanningBiplanar`, `BiplanarFluoroscopy_XROMM`, `Optical3DSurfaceScan`, `MultiViewPhotogrammetry`, `TerrestrialLiDAR_TLS` | DICOM `FrameOfReferenceUID` (verified via `anatomy_reg.rs`), voxel spacing ($\text{mm}$), kVp / TE / TR, reconstruction kernel, synchronous/asynchronous hydroxyapatite ($\text{HA}$) calibration phantom reference. |
| **3. Kinematic, Kinetic & Myoelectric Telemetry** (`q42m:BiomechanicalTelemetry`) | `OpticalMarkerMoCap`, `MarkerlessMultiViewPose`, `InertialIMU_Array`, `ForcePlate_GRF`, `InShoePressureInsole`, `IsokineticDynamometry`, `HandgripDynamometry`, `SurfaceEMG_sEMG`, `FineWireEMG`, `Spirometry`, `WearablePPG_Smartwatch`, `Electrocardiography_ECG` | Sampling frequency ($\text{Hz}$), filter cutoff, MVC normalization protocol, sensor placement landmark (`SENIAM` / `ISB`). |
| **4. Clinical Records, Lab Assays & Documentary Sources** (`q42m:DocumentaryAndRecordExtraction`) | `ElectronicHealthRecord_FHIR`, `HL7v2_ClinicalFeed`, `DICOM_StructuredReport`, `ClinicalLaboratoryAssay` (serum $\text{Ca}^{2+}$, $25(\text{OH})\text{D}$, $\text{PTH}$, creatinine/eGFR, bone turnover markers $\text{CTX}$ / $\text{P1NP}$), `ClinicalNarrativeDocument` (radiology report, surgical note, discharge summary, pathology report), `PublishedScientificLiterature`, `MuseumSpecimenRegister`, `SubjectSelfReport_Questionnaire` | Content-addressed attachment BLAKE3/SHA-256 hash (`AttachmentMeta`), `ClaimStatus` (`Draft`, `Submitted`, `ClinicianConfirmed`, `Disputed`, `Superseded`), underlying `reportedObservationMethod`. |

### 4.3 Four-Axis Temporal Provenance & Biological Freshness Decay
Because living organisms grow, remodel bone and muscle, gestate, heal from injury, and fluctuate physiologically, an undated observation is scientifically incomplete. Every observational assertion in `.q42` distinguishes **four timestamps** alongside a **Temporal Stability Class**:

1. **`epistemic:phenomenonTime` (`observed_at_unix` / ISO 8601 interval):** When the physical state actually existed in the organism (paired with `subjectOntogeneticAgeSeconds` and, where applicable, `gestationalAgeDays` or `postInjuryDays`).
2. **`epistemic:acquisitionTime` (`recorded_at_unix`):** When the sensor, imaging study, lab assay, or clinician captured the measurement.
3. **`epistemic:extractionTime` (`extracted_at_unix`):** When the datum was parsed or transcribed from a clinical document, record, or dataset.
4. **`epistemic:calibrationTime` (`asserted_at_unix`):** When the assertion was compiled into the `.q42` / `.10d` / `.m64` model.
5. **`epistemic:TemporalStabilityClass` & Half-Life Decay ($t_{1/2}$):**
   * `AcutePhysiological` ($t_{1/2} \sim 10^1\text{–}10^3\text{ s}$): Heart rate, respiratory rate, EMG activation, acute posture, acute blood pressure.
   * `SubacuteMetabolicGravidAndHealing` ($t_{1/2} \sim 10^5\text{–}10^6\text{ s}$, days to weeks): Tape-measured waist/abdominal/limb girth, body weight, pregnancy progression, fracture callus soft-to-hard transition, post-operative edema, acute disuse atrophy.
   * `OntogeneticAndSkeletalRemodeling` ($t_{1/2} \sim 10^7\text{–}10^8\text{ s}$, months to years): Cortical and trabecular bone mineral density ($\text{aBMD}$, $\text{vBMD}$), muscle PCSA and myosteatosis ($\text{HU}_{\text{muscle}}$), pediatric bone length growth, orthodontic/alveolar remodeling.
   * `SkeletallyMatureInvariant` ($t_{1/2} > 10^9\text{ s}$, barring trauma/surgery): Adult diaphyseal bone length, fixed osteological landmark topology, dental crown morphology, fossil specimen geometry.

At evaluation time $t_{\text{eval}}$, the effective observational weight decays as:
$$w_{\text{eff}}(\Delta t) = w_0 \cdot 2^{-\max(0,\, t_{\text{eval}} - t_{\text{phenomenon}}) / t_{1/2}(\text{class})}$$
When $w_{\text{eff}}(\Delta t)$ falls below the staleness threshold, `QualiaDB` and `Etalon` retain the historical observation in the longitudinal timeline while transitioning active solver parameters smoothly toward `epistemic:LongitudinallyProjected` or `epistemic:StatisticallyCalibrated` priors.

---

## 5. Skeletal & Tissue Densitometry, Pathology, Remodeling & Coupled Mobility Evaluation

A core requirement of this framework is full support for **bone and skeletal density considerations** across humans and comparative species—capturing aging, metabolic/endocrine disease, disuse, injury/fracture healing, and species-specific ecological adaptations—and coupling those skeletal properties directly to **muscle density/quality, body weight distribution, joint loading, and functional mobility**.

```mermaid
flowchart TD
    subgraph Inputs["Biomedical, Ecological & Anthropometric Inputs"]
        I_BMD["Bone Densitometry\n(DEXA aBMD / T-score / Z-score,\nQCT vBMD, HR-pQCT BV/TV, Fracture Callus)"]
        I_MUS["Muscle Volume & Quality\n(MRI/CT PCSA, Muscle Attenuation HU,\nDixon PDFF / IMAT Myosteatosis, Grip/Dynamometry)"]
        I_MASS["Body Mass & Regional Distribution\n(Scale Weight, Tape Girths -> Segment Mass M_i,\nCoM_i, Inertial Tensor I_i, Trochanteric Pad h_troch)"]
        I_CLIN["Systemic & Biomedical Context\n(Age, Sex, Menopause/Endocrine, eGFR/CKD-MBD,\nVit D/Osteomalacia, Injury/Surgical Hardware)"]
    end

    subgraph Constitutive[".m64 Mode 0x05 & .10d SKL2 Constitutive Fields"]
        C_BONE["Anisotropic Bone Mechanics\nCortical (ρ_app, t_cort, φ_porosity)\nTrabecular (BV/TV, Tb.Th, Tb.Sp, Fabric Tensor M)\nElastic Tensor C(ρ_app, M) & Yield Surface σ_yield"]
        C_MUS["Effective Muscle Actuator Capacity\nF_max = PCSA · σ_0 · η_myo(HU_muscle, IMAT, age)\nPassive Stiffness & Fatigue Resistance"]
        C_INERTIA["Calibrated Segmental Inertial Dynamics\nUpdated Spatial Inertia I_i(ρ_bone, ρ_muscle, ρ_adipose)\n& Gravitational Joint Torques τ_grav(q)"]
    end

    subgraph Coupled["Etalon Coupled Biomechanical & Clinical Evaluations"]
        E_MOB["1. Functional Mobility & Effort Reserve\nGait Speed, Sit-to-Stand, Stair Ascent, Balance Margin (XCoM),\nJoint Relative Effort Ratio RER_j = |τ_req| / |τ_max|"]
        E_LOAD["2. Internal Joint & Cortical/Trabecular Stress\nMuscle + Gravitational Wrench -> Joint Reaction Force F_joint\n-> Local Bone Stress σ(X) vs Yield σ_yield(ρ_app)"]
        E_FRAC["3. Fracture Factor of Risk (Φ = σ_applied / σ_yield)\nVertebral Compression Risk (L1-L5 Flexion/Lifting)\nSideways Fall Hip Fracture Risk (Trochanteric Impact)"]
        E_REMOD["4. Longitudinal Mechanostat & Remodeling\nStrain Energy Density ψ(X) + Muscle Pull + Systemic Factors\n-> d(ρ_app)/dt & Callus Healing Progression"]
    end

    I_BMD & I_CLIN --> C_BONE
    I_MUS & I_CLIN --> C_MUS
    I_MASS & I_BMD & I_MUS --> C_INERTIA
    C_BONE & C_MUS & C_INERTIA --> E_MOB & E_LOAD & E_FRAC & E_REMOD
```

### 5.1 Multi-Scale Bone Density & Microarchitectural Mechanics (`.m64` & `.q42`)
Bone is neither homogeneous nor isotropic; its mechanical competence depends on both **mineral mass** and **microarchitectural organization** across two compartments:

1. **Cortical (Compact) Compartment:**
   * Parameterized by cortical shell thickness $t_{\text{cort}}(\mathbf{x}) \in [\text{mm}]$, intracortical Haversian porosity $\phi_{\text{cort}}(\mathbf{X}) \in [0, 1]$, apparent density $\rho_{\text{app}}(\mathbf{X}) \in [\text{g/cm}^3]$, mineral ash fraction $\alpha_{\text{ash}}$ (distinguishing well-mineralized bone from osteomalacic/rachitic hypomineralized osteoid), and primary osteon orientation $\mathbf{a}_0(\mathbf{X}) \in S^2$.
2. **Trabecular (Cancellous) Compartment:**
   * Parameterized by Bone Volume Fraction ($\text{BV/TV} \in [0, 1]$), Trabecular Thickness ($\text{Tb.Th}$ in $\mu\text{m}$), Trabecular Separation ($\text{Tb.Sp}$ in $\mu\text{m}$), Trabecular Number ($\text{Tb.N}$ in $\text{mm}^{-1}$), Connectivity Density ($\text{Conn.D}$), Structure Model Index ($\text{SMI}$, quantifying transition from resilient trabecular plates to fragile rods during aging/osteoporosis), and the symmetric positive-definite second-rank **Trabecular Fabric Tensor $\mathbf{M}_{\text{fabric}}(\mathbf{X})$** ($\text{tr}(\mathbf{M}_{\text{fabric}}) = 3$).
3. **Constitutive Density–Elasticity–Strength Power Laws (Carter & Hayes 1977; Morgan, Bayraktar & Keaveny 2003; Zysset 2003):**
   * Local orthotropic stiffness tensor $\mathbb{C}(\mathbf{X})$ and compressive/tensile/shear yield strengths $\sigma_{\text{yield}}(\mathbf{X})$ are evaluated directly from apparent density $\rho_{\text{app}}$ (in $\text{g/cm}^3$), mineralization degree $\mu_{\text{min}} \in [0, 1]$, and fabric eigenvalues $m_i$:
     $$E_i(\mathbf{X}) = E_0 \, \mu_{\text{min}} \, \left(\frac{\rho_{\text{app}}(\mathbf{X})}{\rho_0}\right)^{\gamma_E} m_i^{2 k_E} \, \dot{\varepsilon}^{0.06}, \qquad \sigma_{\text{yield}, i}(\mathbf{X}) = \sigma_0 \, \mu_{\text{min}} \, \left(\frac{\rho_{\text{app}}(\mathbf{X})}{\rho_0}\right)^{\gamma_\sigma} m_i^{2 k_\sigma}$$
     where anatomic site-specific exponents ($\gamma_E \in [1.49, 2.57]$, $\gamma_\sigma \in [1.80, 2.20]$; e.g., Morgan et al. 2003 site-specific equations for human femoral neck, greater trochanter, vertebral body, and proximal tibia) capture the **nonlinear fragility cliff**: a $30\%$ drop in trabecular $\rho_{\text{app}}$ accompanied by plate-to-rod perforation reduces buckling/yield strength by $55\%\text{–}65\%$.
4. **Clinical Densitometry Mappings (DEXA, QCT, QUS):**
   * **QCT / HR-pQCT / Micro-CT:** Maps voxel Hounsfield Units directly to hydroxyapatite-equivalent volumetric density $\rho_{\text{QCT}} = \alpha_{\text{phantom}} \cdot \text{HU} + \beta_{\text{phantom}}$ ($\text{mg/cm}^3$), which converts to wet apparent density $\rho_{\text{app}}$.
   * **Areal DEXA ($\text{aBMD}$ in $\text{g/cm}^2$, T-score, Z-score, Trabecular Bone Score $\text{TBS}$):** When 3D QCT is unavailable, site-specific DEXA $\text{aBMD}$ (femoral neck, total hip, lumbar L1–L4, forearm) calibrates the 3D bone's cortical thickness $t_{\text{cort}}$ and interior trabecular $\rho_{\text{app}}$ distribution via a Statistical Density Model (SDM) conditioned on projected bone area, age, sex, and $\text{TBS}$ (`epistemic:InferredFromObservation`).

### 5.2 Comparative & Ecological Skeletal Density Specializations Across Species
The exact same `.m64` and `.q42` density parameters generalize across non-human vertebrate, invertebrate, and botanical taxa:

* **Avian & Volant Vertebrates (Pneumatized Skeletons):** High cortical mineralization ($\mu_{\text{min}}$) paired with thin cortices ($t_{\text{cort}}$), air-sac diverticula (`MAT_PNEUMATIC_LUMEN`), and high-aspect-ratio internal Warren-truss trabecular struts oriented along principal wing/beak bending and torsional trajectories.
* **Aquatic Tetrapods — Ballast Pachyostosis vs. Deep-Diving Spongiosa:**
  * *Sirenians (dugongs/manatees), hippopotamids, and benthic walkers:* Exhibit **pachyosteosclerosis**—medullary cavities completely infilled with dense cortical bone ($\rho_{\text{app}} \approx 1.9\text{–}2.1\text{ g/cm}^3$, $\text{BV/TV} \to 0.95$) providing passive negative-buoyancy trim in `.10d` fluid-structure coupling.
  * *Pelagic Cetaceans & Deep Divers:* Exhibit thin outer cortices and lipid-saturated, highly porous cancellous bone ($\text{BV/TV} \approx 0.15\text{–}0.25$) preventing barotrauma under hydrostatic compression.
* **Mammalian Antlers & Horns:** Cervid antlers model rapid seasonal endochondral growth and lower mineral ash fraction ($\alpha_{\text{ash}} \approx 0.55$), yielding high post-yield toughness and work-to-fracture during intraspecific impact combat compared to hyper-mineralized bovid horn cores or tympanic bullae ($\alpha_{\text{ash}} > 0.80$, high stiffness $E$ but brittle).
* **Chondrichthyans (Sharks & Rays):** Uncalcified viscoelastic hyaline-like cartilage core ($\rho \approx 1.1\text{ g/cm}^3, E \approx 5\text{–}20\text{ MPa}$) armored by a surface mosaic of mineralized hydroxyapatite tiles (*tesserae*, $E \approx 2\text{–}5\text{ GPa}$) connected by fibrous intertesseral joints.
* **Arthropods & Crustaceans (Cuticular Sclerotization & Calcification):** Cuticle shell records (`M64ShellRecord` + `M64BioTissueRecord`) parameterize exocuticle/endocuticle thickness, chitin-protein cross-linking (sclerotization), and $\text{CaCO}_3$ mineral fraction—supporting both heavily calcified crustacean chelae (crabs/lobsters) and soft post-molt (*ecdysis*) states.
* **Vascular Flora (Wood Basic Density & Reaction Wood):** Parameterizes oven-dry mass per green volume ($\rho_{\text{basic}} \in [150, 1200]\text{ kg/m}^3$), microfibril angle ($\text{MFA}$), moisture content relative to fiber saturation point ($\text{FSP}$), and internal fungal heart-rot cavitation (`MAT_DECAY_CAVITY`) for tree biomechanics and windthrow risk evaluation.

### 5.3 Human Biomedical Circumstances: Aging, Disease, Injury & Fracture Healing
In human clinical and welfare applications, `.q42` longitudinal contexts and `.m64` constitutive fields explicitly model:

1. **Age-Related & Endocrine Remodeling (Osteopenia & Osteoporosis):**
   * Models trabecular thinning, loss of horizontal cross-struts (increasing buckling length $L_{\text{eff}}$), endosteal cortical resorption (expanding medullary diameter while thinning $t_{\text{cort}}$), and intracortical porosity $\phi_{\text{cort}}$.
   * Integrates systemic clinical modifiers from `QualiaDB` (`clinical_formulas.rs` / laboratory `EvidencedAssertion`s): estrogen/androgen status, serum $25(\text{OH})\text{D}$, parathyroid hormone ($\text{PTH}$), glucocorticoid exposure, and renal function (`egfr_ckd_epi_2021` for $\text{CKD-MBD}$ renal osteodystrophy).
2. **Osteomalacia & Rickets (Mineralization Deficit):**
   * Distinguishes low mineral-to-matrix ratio ($\mu_{\text{min}} \ll 1.0$) from low bone volume ($\text{BV/TV}$), allowing `Etalon` to simulate greenstick bowing deformities under chronic weight-bearing loads.
3. **Focal Lesions, Osteoarthritis & Orthopedic Implants:**
   * Represents focal osteolytic/blastic lesions, avascular necrosis (femoral head subchondral collapse), osteoarthritic subchondral bone plate sclerosis + cartilage thinning, and implanted metallic/polymer hardware (plates, screws, intramedullary rods, total hip/knee stems) with periprosthetic **stress-shielding** remodeling.
4. **Bone Injury, Fracture Mechanics & Four-Stage Callus Healing:**
   * Fractures are represented as topological/constitutive discontinuities across a `StructuralSupportElement` governed by a time- and strain-dependent **Mechanobiological Healing State Machine** (Claes & Heigele 1999):
     * **Stage 0 — Acute Fracture / Hematoma:** Discontinuous bone cortex; local callus modulus $E_{\text{callus}} \approx 0.1\text{–}1\text{ MPa}$; triggers nociceptive pain-guarding coactivation in `aura` and weight-bearing restriction.
     * **Stage 1 — Intramembranous & Endochondral Soft Callus:** Fibrous tissue and fibrocartilage bridge the gap ($E_{\text{callus}} \approx 10\text{–}500\text{ MPa}$) where hydrostatic pressure and octahedral shear strain fall within the chondrogenic window.
     * **Stage 2 — Mineralizing Woven-Bone Hard Callus:** Endochondral ossification increases local $\rho_{\text{app}}$ and callus cross-sectional moment of inertia ($E_{\text{callus}} \approx 1\text{–}5\text{ GPa}$), restoring clinical weight-bearing stability.
     * **Stage 3 — Lamellar Cortical Remodeling:** Osteoclast/osteoblast coupling resorbs excess external callus and aligns Haversian osteons $\mathbf{a}_0(\mathbf{X})$ along principal stress trajectories ($E \to 12\text{–}20\text{ GPa}$).

### 5.4 Coupled Multi-Factor Evaluation: Bone Density $\leftrightarrow$ Muscle Density $\leftrightarrow$ Body Weight $\leftrightarrow$ Mobility
Bone density never acts in isolation. A person's (or animal's) fracture risk, joint longevity, and physical mobility emerge from the closed biomechanical loop linking **skeletal density**, **muscle density and strength**, **body mass distribution**, and **neuromuscular control**:

1. **Muscle Density, Myosteatosis & Sarcopenia ($\eta_{\text{myo}}$):**
   * External limb girth or total muscle volume ($\text{ACSA}$) can mask severe functional weakness when muscle fibers are replaced by inter- and intramuscular adipose tissue (**myosteatosis**) or fibrosis—common in aging, diabetes, glucocorticoid therapy, and chronic immobilization.
   * Each `ActuationPathway` in `.q42` and `.m64` stores both geometric **Physiological Cross-Sectional Area ($\text{PCSA} = \frac{V_{\text{muscle}} \cos\alpha_0}{\ell_{\text{opt}}}$)** and **Muscle Tissue Quality / Density**:
     * **Muscle Radiodensity ($\text{HU}_{\text{muscle}}$ from CT):** Normal healthy skeletal muscle attenuates at $+40$ to $+60\text{ HU}$; myosteatotic muscle drops below $+30\text{ HU}$.
     * **Proton Density Fat Fraction ($\text{PDFF} \in [0, 1]$ from Dixon MRI) / Echo Intensity (from Ultrasound):** Quantifies non-contractile lipid/fibrous fraction $f_{\text{non-contractile}}$.
   * Effective peak isometric muscle force is modulated directly by muscle quality:
     $$F_{\max, m} = \text{PCSA}_m \cdot \sigma_{0,\text{intrinsic}} \cdot \underbrace{(1 - f_{\text{IMAT}}) \cdot \phi_{\text{neural}}(\text{age}, \text{fatigue}, \text{denervation})}_{\eta_{\text{myo}} \in [0, 1]}$$
2. **Segmental Mass, Adipose Distribution & Inertial Coupling:**
   * Integrating voxel densities $\rho(\mathbf{X})$ across bone ($\rho_{\text{bone}} \approx 1.1\text{–}1.95\text{ g/cm}^3$), skeletal muscle ($\rho_{\text{muscle}} \approx 1.06\text{ g/cm}^3$), visceral/subcutaneous adipose ($\rho_{\text{adipose}} \approx 0.90\text{ g/cm}^3$), and organs yields exact per-segment mass $M_i$, center of mass $\mathbf{c}_i$, and spatial inertia tensor $\mathbf{I}_i \in \mathbb{R}^{6 \times 6}$ in `StructuralBodyBuffer`.
   * Changes in total body weight, pregnancy/fetal mass, limb edema, or external load carriage immediately update gravitational joint torques $\boldsymbol{\tau}_{\text{grav}}(\mathbf{q})$ and dynamic inertial demands $\mathbf{M}(\mathbf{q})\ddot{\mathbf{q}} + \mathbf{C}(\mathbf{q}, \dot{\mathbf{q}})$.
3. **Frost's Mechanostat & Osteosarcopenic Coupling:**
   * Because anatomical muscle moment arms $\mathbf{J}_m(\mathbf{q})$ are short ($2\text{–}6\text{ cm}$) compared to external load lever arms, **internal muscle forces generate $>70\%$ of the peak bending and compressive loads on bones**.
   * In longitudinal simulations, local bone remodeling rate $\frac{d\rho_{\text{app}}(\mathbf{X})}{dt}$ is driven by the daily mechanical strain stimulus $\Psi(\mathbf{X}) = \left(\sum_{\text{activities}} n_k \, \varepsilon_{\text{eff}, k}^m(\mathbf{X})\right)^{1/m}$ relative to Frost's disuse ($\varepsilon_{\text{MES,r}} \approx 100\text{–}300\,\mu\varepsilon$), physiological maintenance, modeling ($\varepsilon_{\text{MES,m}} \approx 1000\text{–}1500\,\mu\varepsilon$), and microdamage ($\varepsilon_{\text{MES,p}} > 3000\,\mu\varepsilon$) thresholds—modulated by systemic endocrine/renal/nutritional factors.
   * Consequently, **sarcopenia/myosteatosis ($\downarrow F_{\max, m}$) directly accelerates disuse bone loss ($\downarrow \rho_{\text{app}}$)**, while **obesity ($\uparrow M_i$) paired with osteosarcopenia** creates a high-risk mismatch between high gravitational/impact loads and degraded muscular/skeletal capacity.
4. **Standardized Functional Mobility & Biomechanical Safety Evaluations:**
   `Etalon` and `QualiaDB` expose a deterministic suite of coupled evaluations over any calibrated `.hmc` subject:
   * **Joint Relative Effort Ratio ($\text{RER}_j(\mathbf{q}, \dot{\mathbf{q}}) = |\tau_{\text{req}, j}| / |\tau_{\max, j}|$):** Evaluates whether the subject's calibrated muscle PCSA and muscle density $\eta_{\text{myo}}$ can generate the torques required for **Sit-to-Stand chair rise**, **Stair Ascent/Descent**, **Incline Walking**, or **Carrying a Specified Load**, identifying exact limiting muscle groups (e.g., quadriceps or hip abductor insufficiency causing Trendelenburg gait).
   * **Dynamic Balance & Postural Stability Margin ($\text{MoS}$):** Computes the Hof **Margin of Stability** between the Extrapolated Center of Mass ($\mathbf{XCoM} = \mathbf{p}_{\text{CoM}} + \dot{\mathbf{p}}_{\text{CoM}} / \sqrt{g / \ell_{\text{pendulum}}}$) and the foot Base of Support ($\text{BoS}$), accounting for ankle/hip torque rate-of-force development ($\dot{F}_{\max}$) and proprioceptive reflex delay in `pulse`.
   * **Skeletal Structural Factor of Risk ($\Phi(\mathbf{X}) = \sigma_{\text{applied}}(\mathbf{X}) / \sigma_{\text{yield}}(\rho_{\text{app}}(\mathbf{X}), \mathbf{M}_{\text{fabric}})$):**
     * *Vertebral Compression Evaluation:* Computes anterior/posterior L1–L5 vertebral body compressive stress during forward trunk flexion or lifting, flagging when osteopenic/osteoporotic trabecular vBMD causes $\Phi_{\text{vertebra}} \ge 1.0$.
     * *Sideways Fall Hip Fracture Evaluation:* Computes peak impact force at the greater trochanter during a sideways fall ($F_{\text{impact}} = f(M_{\text{body}}, h_{\text{CoM}}, \text{protective stepping reflex})$, attenuated by calibrated trochanteric soft-tissue thickness $h_{\text{troch}}$) and evaluates the resulting femoral neck bending/compressive stress against the subject's calibrated femoral neck cortical thickness and trabecular density ($\Phi_{\text{femoral\_neck}}$).

### 5.5 Ontogenetic & Biological Age, Sex/Endocrine Continuum, Laterality & Multi-Factor Context
Skeletal geometry, bone mineral density, joint laxity, muscle quality, and mobility cannot be calibrated accurately without modeling **age/ontogeny**, **chromosomal/anatomical sex & the endocrine/reproductive continuum**, **bilateral dominance**, and **environmental/lifestyle modulators**—while strictly preserving `wellfare-core`'s architectural boundary between *biological-substrate attributes* and *personal identity* (`crates/wellfare-core/src/anatomy/model.rs` & `knowledge_context.rs`):

1. **Chromosomal / Anatomical Dimorphism & The Endocrine–Reproductive Continuum (`model.rs` & `physiology.rs`):**
   * **Biological-Substrate Reference Selection vs. Gender Identity:** In `wellfare-core`, declared chromosomal basis (`Karyotype::Xy` / `Xx` selecting `VH_Male` / `VH_Female` CCF reference sets, extensible to intersex/aneuploidy substrate variations) is a biological-substrate attribute, never collapsed into personal gender identity. At the same time, both endogenous and exogenous hormone profiles (estrogen, testosterone, progesterone, relaxin, hormone-replacement or gender-affirming hormone therapy) independently modulate bone turnover, muscle PCSA, and fat distribution over time.
   * **Skeletal & Kinematic Sexual Dimorphism:** Captures pelvic inlet/outlet morphology, subpubic angle, greater sciatic notch width, acetabular version/inclination, femoral neck-shaft angle and **quadriceps angle ($Q$-angle)**, elbow carrying angle, ribcage/thoracic slope, laryngeal cartilage mineralization, and whole-body center-of-mass height ($\sim 56\%$ vs. $\sim 54\%$ of standing stature)—as well as comparative sexual dimorphism across fauna (cervid antlers, bovid horn cores, sexual size dimorphism, avian medullary calcium-storage bone during oviposition).
   * **Reproductive Continuum & Maternal–Fetal Dyad (`ReproductiveState`, `CyclePhase`, `Trimester`, `StateModulator`):**
     * *Cyclical & Gestational Ligamentous Laxity:* Ovulatory estrogen peaks and gestational **relaxin** surges (`Trimester::First/Second/Third`) increase compliance and widen Swing-Twist cone margins at the pubic symphysis, sacroiliac joints, and peripheral ligaments (e.g., ACL), altering pelvic stability and gait mechanics.
     * *Gestational & Lactational Calcium Mobilization:* Models physiological maternal trabecular calcium mobilization during late gestation and **lactation** (`ReproductiveState::Lactation`, transient $3\%\text{–}8\%$ axial trabecular BMD drawdown followed by post-weaning osteoblastic recovery), distinct from pathological osteoporosis.
     * *Maternal–Fetal Dyad Biomechanics (`anatomy_dyad.rs`):* Models progressive anterior-inferior abdominal mass shift, compensating lumbar lordosis increase, thoracic ribcage flaring, and volumetric loading on the pelvic floor (`levator ani` and endopelvic fascia in Regime IV).
     * *Perimenopause, Menopause & Andropause:* Models the steep estrogen-withdrawal remodeling window across `Perimenopause` and `Menopause` (accelerated trabecular plate perforation and intracortical porosity) vs. gradual age-related cortical/trabecular decline.
2. **Multi-Axis Age & Ontogenetic Maturation (`age_months`, Skeletal Bone Age & `OntogeneticStateHeader`):**
   * Separates **Chronological Age** (`age_months` / post-hatch age), **Skeletal Maturation Age (Bone Age)**, and **Tissue Biological Age**:
     * *Fetal, Neonatal & Pediatric Ontogeny (0–240 months):* Models unfused cranial fontanelles and sutures (`FibrousSuture` compliance), primary/secondary ossification centers, and cartilaginous **epiphyseal growth plates (physes)**. Until physeal closure (governed by sex- and endocrine-dependent maturation schedules), growth plates drive longitudinal bone growth via Hueter–Volkmann mechanical strain modulation and represent shear/torsion vulnerability zones (Salter–Harris fracture mechanics). Pediatric cortical bone carries a lower mineralization ratio $\mu_{\text{min}}$, exhibiting lower elastic modulus $E$ but higher plastic work-to-fracture (torus/buckle and greenstick bending). Pediatric inertial parameters reflect higher cephalic mass ratios ($\sim 25\%$ in infants vs. $\sim 8\%$ in adults).
     * *Young Adult Peak Bone & Muscle Mass (20–35 years):* Establishes Peak Bone Mass ($\text{PBM}$, the reference baseline for DEXA T-scores) and peak type-II fast-twitch myofibrillar cross-sectional area.
     * *Senescence & Geriatric Remodeling (`Stage::Senescent`):* Models intervertebral disc nucleus pulposus dehydration (loss of proteoglycan osmotic turgor in `.m64`, reducing disc height and increasing thoracic kyphosis), costal cartilage calcification (stiffening the closed-loop ribcage), cortical endosteal resorption with periosteal apposition, and preferential type-II motor-unit denervation (reducing peak rate of force development $\dot{F}_{\max}$ needed for balance recovery).
3. **Laterality, Activity History, Nutrition, Hydration & Knowledge Context:**
   * **Limb Dominance (`DominantSide` in `constitution.rs`):** Accounts for physiological bilateral asymmetry ($+5\%\text{–}15\%$ humeral/radial cortical thickness, cross-sectional moment of inertia, and muscle PCSA on the dominant side).
   * **Mechanical Loading & Activity Profile:** Habitual impact/resistance loading vs. sedentary behavior, occupational lifting, cast immobilization, spinal cord injury, or microgravity continuously shifts the Mechanostat remodeling equilibrium $\Psi(\mathbf{X})$.
   * **Hydration, Energy & Nutritional Substrate (`hydration_permill`, `energy_permill` in `OntogeneticStateHeader`):** Modulates articular cartilage and intervertebral disc viscoelastic creep, muscle fascicle passive stiffness, fatigue rate, and botanical cell turgor.
   * **Ethnicity & Genetic Ancestry Context (`SubjectKnowledgeContext` in `knowledge_context.rs`):** Self-identified ethnicity and explicitly imported genetic ancestry are never used to stereotype 3D mesh geometry or invent appearance; they operate strictly as transparent, hypothesis-level (`EpistemicStatus::Hypothesis` / `StatisticallyCalibrated`) reference-cohort selectors when evaluating population-matched DEXA Z-scores, anthropometric percentiles, or pharmacogenomic/clinical screening edges.

---

## 6. Unified Biomechanical Regimes & `Etalon` WGSL Theory

To simulate all organisms within a unified GPU pipeline, `Etalon` maps `.q42` graphs, `.10d` `SKL2` topologies, and `.m64` constitutive descriptors onto four coordinated physical regimes:

### 6.1 Regime I: Articulated Multibody Endoskeletons
* **Applicable Taxa:** Humans, terrestrial mammals, birds, reptiles, amphibians, and mineralized extinct vertebrates.
* **Solver Theory:** Classical serial Featherstone Articulated-Body Algorithms scale linearly at $O(N)$ depth, underutilizing GPU parallelism. `Etalon` employs **Featherstone's Divide-and-Conquer Articulated-Body Algorithm (DCA)** structured over balanced binary assembly trees for $O(\log N)$ parallel forward dynamics in WGSL, paired with analytical spatial-algebra derivatives (GRiD) for inverse dynamics.
* **Closed Loops & Synovial Contact:** Closed kinematic loops (ribcages, radius-ulna, pelvic rings, four-bar cranial linkages) and non-ideal biological joints (such as rolling-sliding human tibiofemoral condyles or scapulothoracic gliding) are resolved via constraint Jacobian projection ($\mathbf{J}_{\text{loop}}\dot{\mathbf{q}} = \mathbf{0}$) and compliant articular-cartilage contact potentials parameterized from `.m64`.

### 6.2 Regime II: Compliant Axial Chains, Fin Rays & Botanical Metamers
* **Applicable Taxa:** Teleost and chondrichthyan (shark/ray) fishes, snakes, flexible tails, and vascular plant canopies.
* **Solver Theory:** Modeling 100+ serial fish vertebrae, hydroelastic bilaminar dermal fin rays (*lepidotrichia*), or wind-loaded branches as discrete rigid bodies introduces severe numerical stiffness. `Etalon` models continuous axial structures as **Geometrically Exact Cosserat Rods** parameterized along arc-length $s \in [0, L]$ by centerline position $\mathbf{r}(s) \in \mathbb{R}^3$ and material frame orientation $\mathbf{q}(s) \in SO(3)$.
* **Darboux Strain Formulation:** Bending and twist strains are computed via the material Darboux vector $\boldsymbol{\Omega} = \mathbf{q}^* \circ \partial_s \mathbf{q}$, coupled to diagonal or anisotropic stiffness matrices $\mathbf{K}_{\text{bend/twist}}$ derived from `.m64` bone/cartilage mineralization or wood basic density $\rho_{\text{basic}}$.
* **Environmental Coupling:** In `.10d` space, Cosserat elements couple natively with ambient water currents and wind fields via anisotropic drag and added-mass tensors.

### 6.3 Regime III: Inverted Cuticular Exoskeletons
* **Applicable Taxa:** Insects, arachnids, crustaceans.
* **Solver Theory:** Reuses the parallel DCA solver of Regime I, but inverts the spatial attachment topology. Load-bearing cuticular sclerite shells (`M64ShellRecord`) form the exterior boundary connected by compliant arthrodial membrane hinge lines (1-DoF or constrained bicondylar axes), while contractile actuators route *internally* between invaginated apodeme/endosternite landmarks subject to internal hemolymph/coelomic cavity volume and shell self-collision constraints.

### 6.4 Regime IV: Volumetric Soft Tissue, Fascia & Hydrostatic Skeletons
* **Applicable Taxa:** Cephalopods, annelids, cnidarians, *plus* the volumetric skeletal muscles, adipose layers, organs, and fascia enveloping vertebrate endoskeletons.
* **Solver Theory:** Biological soft tissues and hydrostatic coelomic chambers rely on **quasi-incompressibility** ($\det(\mathbf{F}) \approx 1$), where axial muscular contraction induces radial bulging that transmits force or shapes surface anatomy. `Etalon` utilizes **Extended Position-Based Dynamics (XPBD)** and **Vertex Block Descent (VBD)**—performing parallel vertex-local coordinate descent across graph-colored volumetric stencils in WGSL for unconditionally stable real-time elasticity and sliding fascial contact.
* **Active Muscle Mechanics:** Both 1D line-of-action actuators (for fast crowd/ecological LODs) and 3D volumetric muscles (for clinical/hero LODs) implement transversely isotropic hyperelasticity governed by **Hill-type active and passive force-length-velocity relationships** modulated by muscle density/quality $\eta_{\text{myo}}$ along internal fiber vector fields $\mathbf{a}_0(\mathbf{X})$ stored in `.m64`:
  $$\boldsymbol{\sigma}_{\text{muscle}} = \boldsymbol{\sigma}_{\text{passive}}(\mathbf{F}) + a(t) \, \eta_{\text{myo}} \, \sigma_{0,\max} \, f_L(\lambda) \, f_V(\dot{\lambda}) \, (\mathbf{a} \otimes \mathbf{a})$$
  where $\lambda = \|\mathbf{F}\mathbf{a}_0\|$ represents local fiber stretch and $a(t) \in [0, 1]$ represents neuromuscular activation.

---

## 7. Empirical Grounding & Subject-Specific Morphological Calibration

To support clinical healthcare, personal health tracking, veterinary medicine, paleobiology, and ecological fieldwork, canonical priors in `QualiaDB` adapt to real-world individuals through a deterministic four-stage calibration pipeline:

### 7.1 Joint Statistical Shape & Density Space (SSDM) Calibration
For taxa with population morphometrics (especially humans and domestic/veterinary species), `QualiaDB` stores mean Procrustes landmark/surface configurations $\bar{\mathbf{x}}$, mean constitutive density fields $\bar{\boldsymbol{\rho}}$, and orthonormal principal shape/density modes $(\boldsymbol{\phi}_i^{\text{geom}}, \boldsymbol{\phi}_i^{\text{dens}})$ alongside ontogenetic/age trajectories:
$$\mathbf{x}(\mathbf{b}, \boldsymbol{\delta}) = \bar{\mathbf{x}} + \sum_{i=1}^{m} b_i \boldsymbol{\phi}_i^{\text{geom}} + \boldsymbol{\delta}_{\text{subject}}^{\text{geom}}(\mathbf{X}), \qquad \rho_{\text{app}}(\mathbf{b}, \mathbf{c}, \boldsymbol{\delta}) = \bar{\rho}(\mathbf{X}) + \sum_{j=1}^{k} c_j \boldsymbol{\phi}_j^{\text{dens}}(\mathbf{X}) + \delta_{\text{subject}}^{\text{dens}}(\mathbf{X})$$
When provided with sparse or partial inputs—such as flexible tape-measure circumferences, scale weight, DEXA areal BMD, biplanar X-rays, regional MRI/CT slices, or optical body scans—`Etalon` optimizes mode weights $(\mathbf{b}, \mathbf{c})$ via GPU-accelerated Non-Rigid Iterative Closest Point (NRICP) and regularized least-squares to calibrate the complete skeletal and soft-tissue structure while isolating localized anatomical variations, fractures, or lesions in the residual fields $\boldsymbol{\delta}_{\text{subject}}$.

### 7.2 Structure-Preserving Tissue & Attachment Co-Calibration
Because muscle origins, insertions, ligaments, and joint capsules attach to topological `did:q42` surface landmarks rather than frozen world-space vertex indices, calibrating skeletal geometry warps surrounding soft tissues smoothly via **Harmonic Coordinates** or **Thin-Plate Spline (TPS)** radial basis fields:
* `Etalon` automatically updates muscle moment-arm Jacobians and physiological cross-sectional areas:
  $$\mathbf{J}_m(\mathbf{q}) = \frac{\partial \ell_m(\mathbf{q})}{\partial \mathbf{q}}, \qquad \text{PCSA}_m = \frac{V_{\text{muscle}, m}(\mathbf{b}) \cos\alpha_0}{\ell_{\text{opt}, m}(\mathbf{b})}$$
* Consequently, if a clinician or individual calibrates a model to hip dysplasia, age-related kyphosis, osteosarcopenia, pregnancy, or a corrective osteotomy in `poet`, altered joint leverage, muscle effort ratios ($\text{RER}_j$), and bone stress distributions ($\Phi(\mathbf{X})$) emerge directly from physics without manual re-rigging.

### 7.3 Constitutive Densitometry Mapping (`.m64` Mode `0x05`)
Imaging intensities and clinical measurements map non-destructively into `.m64` physical matter fields rather than discarded vertex colors:
* **Clinical & Veterinary CT / QCT / HR-pQCT:** Hounsfield Units ($\text{HU}$) calibrate local cortical and trabecular apparent bone mineral density $\rho_{\text{app}}$, trabecular fabric $\mathbf{M}_{\text{fabric}}$, and orthotropic elastic moduli/yield strengths, capturing osteoporotic thinning, subchondral sclerosis, or healing fracture calluses, while simultaneously calibrating skeletal muscle radiodensity ($\text{HU}_{\text{muscle}}$) for myosteatosis.
* **DEXA & Calcaneal QUS:** Areal BMD ($\text{g/cm}^2$), T-scores, Z-scores, and TBS calibrate compartmental cortical thickness and trabecular density priors across the axial and appendicular skeleton.
* **MRI / Ultrasound / Shear-Wave Elastography:** Calibrates muscle PCSA, Dixon fat fraction ($\text{PDFF}$ / $\text{IMAT}$), tendon cross-sectional area, and in-vivo shear modulus $G(\mathbf{X})$.
* **Botanical LiDAR, Photogrammetry & Increment Cores:** Calibrates trunk taper, branch bifurcation angles, sapwood/heartwood basic density $\rho_{\text{basic}}$, and internal acoustic tomography decay cavities.

### 7.4 Taphonomic Retrodeformation for Extinct Taxa
Fossils frequently exhibit plastic geological shear, compaction, and brittle faulting. Before biomechanical evaluation in `Etalon`, paleobiological calibration applies bilateral landmark SVD strain-reversal tensors (**retrodeformation**) and fault-block restoration to fossil micro-CT volumes, followed by phylogenetically bracketed (`epistemic:PhylogeneticallyBracketed`) articular cartilage and pneumatic/medullary density restoration so joint range-of-motion (ROM), bone stress factors, and gait tests remain physically falsifiable.

---

## 8. Hypermedia Co-Authoring: `synth`, `poet`, `.hmc` & `VibeScript`

### 8.1 Zero-Weight-Painting Volumetric Enveloping
Legacy character pipelines lose massive engineering and artistic effort to painting skin weights per vertex. Within `.hmc` containers, `.m64` matter volumes carry Signed Distance Field (SDF) bindings and anatomical fascia layers anchored to `did:q42` structural elements. Both `synth` and `poet` gain artifact-free joint bending, volume preservation, and skin sliding automatically across any calibrated morphology.

### 8.2 Hierarchical Neuromuscular Actuation in `VibeScript` (`aura` & `pulse`)
To bridge high-level creative or clinical intent with low-level muscle physics and tissue density constraints, `VibeScript` separates motor control into two complementary channels inspired by biological neurophysiology:

* **`aura` (Postural Impedance, Tone, Guarding & Physiological State):**  
  Modulates baseline **agonist-antagonist coactivation** (joint stiffness/compliance), metabolic fatigue, nociceptive pain-avoidance guarding (e.g., unloading a fractured or osteoarthritic limb), tremor/rigidity, buoyancy state, or autonomic readiness. Adjusting coactivation allows an organism to brace naturally against external forces—while reflecting the increased joint contact force that coactivation imposes on underlying bone and cartilage.
* **`pulse` (Rhythmic, Reflexive & Voluntary Neuromuscular Signaling):**  
  Drives Central Pattern Generators (CPGs) for cyclic locomotion (walking, running, swimming, flying), proprioceptive stretch and Golgi tendon reflexes (muscle spindle length $\ell_m$, velocity $\dot{\ell}_m$, and force $F_m$ feedback loops with physiological neural conduction latency), protective stepping/balance recovery reflexes, and discrete voluntary motor actions.

### 8.3 Division of Labor Between `poet` and `synth` & Viewport Lenses
* **In `poet` (Human-First Co-Authoring & Clinical/Biomechanical Exploration):** Empowered human users—whether an individual exploring their own body constitution and mobility, a clinician evaluating osteoporotic fracture risk or rehabilitation, a paleontologist testing jaw mechanics, or a director staging a hypermedia scene—work with meaningful anatomical concepts, trajectories, and physical goals. `poet` provides three specialized interactive viewport lenses:
  1. **Epistemic Provenance & Freshness Lens:** Color-codes structures by the 7-tier `EpistemicStatus` and shades saturation by temporal freshness $w_{\text{eff}}(\Delta t)$, with click-to-inspect cards showing `ObservationMethod` (e.g., *Flexible Tape Measure* vs. *DEXA* vs. *3T MRI* vs. *Clinical Narrative Record*), dates, inference formulas, and confidence intervals.
  2. **Skeletal & Muscle Densitometry Lens:** Visualizes cortical thickness $t_{\text{cort}}$, trabecular $\rho_{\text{app}}$ / T-score / Z-score heatmaps, fracture callus healing stage, and muscle density / myosteatosis ($\text{HU}_{\text{muscle}}$ / $\text{IMAT}$).
  3. **Mobility, Effort & Fracture-Risk Lens:** Visualizes per-muscle Relative Effort Ratios ($\text{RER}_j \in [0, 1+]$), Margin of Stability ($\text{MoS}$), and local bone Structural Factor of Risk ($\Phi(\mathbf{X}) = \sigma_{\text{applied}} / \sigma_{\text{yield}}$) under live or simulated tasks.
* **In `synth` (Agent-Driven Synthesis):** Autonomous agents instantiate taxonomically valid organisms from `QualiaDB`, verify anatomical and epistemic integrity against N3/SHACL constraints, transfer locomotive controllers across homologous limb topologies, and compile deterministic multi-tier `.hmc` containers.

### 8.4 Continuous Kinematic & Volumetric LODs
Every `.hmc` container supports continuous structural Level-of-Detail across identical `did:q42` identifiers:
* **Tier 0 (Clinical / Hero Close-Up):** Full 206+ bone human clinical articulation (or complete species osteology up to 256+ elements), synovial contact surfaces, `.m64` cortical/trabecular densitometry, and 3D VBD volumetric muscles/fascia.
* **Tier 1 (Interactive Mid-Range):** Articulated DCA rigid chains + Cosserat axial spines (32–64 elements) driven by 1D Hill-type muscle lines of action (with calibrated PCSA and $\eta_{\text{myo}}$) and volumetric SDF skinning.
* **Tier 2 (Ecological / Crowd Horizon):** Fused multi-vertebra segments (18–24 elements) and reduced-coordinate center-of-mass momentum proxies preserving calibrated total mass and mobility speed bounds.

---

## 9. Binary Container Schemas, Ontology & GPU Compute Contracts

### 9.1 Ontological Prefixes & Core Predicates (`QualiaDB` / N3 / `.q42`)
```turtle
@prefix q42:       <did:q42:> .
@prefix uberon:    <http://purl.obolibrary.org/obo/UBERON_> .
@prefix fma:       <http://purl.org/sig/ont/fma/fma> .
@prefix loinc:     <http://loinc.org/rdf/> .
@prefix qudt:      <http://qudt.org/vocab/unit/> .
@prefix bio:       <https://schema.qualiadb.org/biostruct#> .
@prefix dens:      <https://schema.qualiadb.org/densitometry#> .
@prefix epistemic: <https://schema.qualiadb.org/epistemic#> .
@prefix q42m:      <https://ns.webizen.org/epistemic/method#> .

# 1. Structural, Articulatory & Actuation Primitives
bio:StructuralSupportElement a rdfs:Class .
bio:EndoskeletalBone         rdfs:subClassOf bio:StructuralSupportElement .
bio:CartilageElement         rdfs:subClassOf bio:StructuralSupportElement .
bio:CosseratAxialElement     rdfs:subClassOf bio:StructuralSupportElement .
bio:ExoskeletalSclerite      rdfs:subClassOf bio:StructuralSupportElement .
bio:HydrostaticChamber       rdfs:subClassOf bio:StructuralSupportElement .
bio:LignifiedMetamer         rdfs:subClassOf bio:StructuralSupportElement .

bio:articulatesWith          a rdf:Property ; rdfs:domain bio:StructuralSupportElement ; rdfs:range bio:StructuralSupportElement .
bio:hasLoopClosureConstraint a rdf:Property ; rdfs:domain bio:KinematicArticulation .
bio:hasSwingTwistReachCone   a rdf:Property ; rdfs:domain bio:KinematicArticulation .
bio:hasOriginLandmark        a rdf:Property ; rdfs:domain bio:ActuationPathway ; rdfs:range bio:AnatomicalLandmark .
bio:hasInsertionLandmark     a rdf:Property ; rdfs:domain bio:ActuationPathway ; rdfs:range bio:AnatomicalLandmark .
bio:hasViaPointLandmark      a rdf:Property ; rdfs:domain bio:ActuationPathway ; rdfs:range bio:AnatomicalLandmark .
bio:calibratedFromPrior      a rdf:Property .

# 2. Skeletal & Muscle Densitometry, Microarchitecture & Remodeling Predicates
dens:apparentBoneDensityGPerCm3   a rdf:Property ; rdfs:comment "Apparent wet/dry density ρ_app in g/cm³." .
dens:volumetricBmdMgHaPerCm3      a rdf:Property ; rdfs:comment "QCT/HR-pQCT volumetric BMD in mg HA/cm³." .
dens:arealBmdGPerCm2              a rdf:Property ; rdfs:comment "DEXA areal BMD in g/cm²." .
dens:dexaTScore                   a rdf:Property ; rdfs:comment "Standard deviations vs young-adult peak BMD reference." .
dens:dexaZScore                   a rdf:Property ; rdfs:comment "Standard deviations vs age-, sex-, and cohort-matched reference." .
dens:trabecularBoneVolumeFraction a rdf:Property ; rdfs:comment "BV/TV in [0.0, 1.0]." .
dens:corticalThicknessMm          a rdf:Property ; rdfs:comment "Cortical shell thickness in mm." .
dens:corticalPorosityRatio        a rdf:Property ; rdfs:comment "Intracortical Haversian/remodeling porosity in [0.0, 1.0]." .
dens:mineralizationDegreeRatio    a rdf:Property ; rdfs:comment "Matrix mineralization ratio μ_min (distinguishing osteomalacia)." .
dens:fractureHealingStage         a rdf:Property ; rdfs:comment "Intact, AcuteHematoma, SoftCallus, HardCallus, or Remodeling." .
dens:muscleRadiodensityHu         a rdf:Property ; rdfs:comment "Skeletal muscle CT attenuation in HU (myosteatosis indicator)." .
dens:intramuscularFatFraction     a rdf:Property ; rdfs:comment "MRI Dixon PDFF / IMAT non-contractile fraction in [0.0, 1.0]." .
dens:musclePcsaCm2                a rdf:Property ; rdfs:comment "Physiological Cross-Sectional Area in cm²." .
dens:effectiveMuscleQualityFactor a rdf:Property ; rdfs:comment "Contractile quality multiplier η_myo in [0.0, 1.0]." .
dens:structuralFactorOfRiskPhi    a rdf:Property ; rdfs:comment "Local load-to-strength ratio Φ = σ_applied / σ_yield." .

# 3. Age, Ontogeny, Sex/Endocrine Continuum, Laterality & Context Predicates
bio:chronologicalAgeMonths        a rdf:Property ; rdfs:comment "Chronological age in months (or post-hatch/germination seconds)." .
bio:skeletalMaturationBoneAge     a rdf:Property ; rdfs:comment "Epiphyseal/physeal maturation age (e.g., Greulich-Pyle / Tanner-Whitehouse)." .
bio:physealFusionStatus           a rdf:Property ; rdfs:comment "OpenCartilaginousPhysis, PartiallyFused, or ClosedMatureDiaphysis." .
bio:chromosomalSubstrateBasis     a rdf:Property ; rdfs:comment "Declared substrate karyotype (e.g. XY, XX, or curated variant) distinct from gender identity." .
bio:reproductiveContinuumState    a rdf:Property ; rdfs:comment "PreMenarche, Cyclical(CyclePhase), Conception, Pregnancy(Trimester), Postpartum, Lactation, Perimenopause, Menopause." .
bio:endocrineHormoneProfile       a rdf:Property ; rdfs:comment "Endogenous or exogenous estrogen/androgen/relaxin/corticosteroid/PTH modulator state." .
bio:dominantSideLaterality        a rdf:Property ; rdfs:comment "Left, Right, or Ambidextrous bilateral loading/hypertrophy asymmetry." .
bio:habitualMechanicalLoadingTier a rdf:Property ; rdfs:comment "UnloadedDisuse, Sedentary, AmbulatoryMaintenance, Endurance, or HighImpactResistance." .
bio:hydrationTurgorPermill        a rdf:Property ; rdfs:comment "Tissue/disc/cartilage/plant cellular hydration state in [0..1000]." .
bio:referencePopulationCohortIri  a rdf:Property ; rdfs:comment "Hypothesis-level cohort IRI for age/sex/ancestry-matched Z-score evaluation." .

# 4. Multi-Dimensional Epistemic, Method & Temporal Provenance Predicates
epistemic:hasEpistemicStatus        a rdf:Property . # 7-tier lattice
epistemic:hasObservationMethod      a rdf:Property ; rdfs:range q42m:ObservationMethod .
epistemic:hasObserverRole           a rdf:Property .
epistemic:derivedFromObservation    a rdf:Property .
epistemic:hasInferenceFormula       a rdf:Property .
epistemic:extractedFromDocument     a rdf:Property .
epistemic:reportedObservationMethod a rdf:Property ; rdfs:range q42m:ObservationMethod .
epistemic:phenomenonTime            a rdf:Property .
epistemic:acquisitionTime           a rdf:Property .
epistemic:extractionTime            a rdf:Property .
epistemic:calibrationTime           a rdf:Property .
epistemic:hasTemporalStabilityClass a rdf:Property .
```

### 9.2 `.m64` Mode `0x05`: 64-Byte Biological Constitutive & Densitometric Record (`M64BioTissueRecord`)
In `crates/qualia-core-db/src/q42/m64_matter/`, existing modes cover point clouds (`0x00`), botanical/holographic phase space (`0x01` `M64HoloRecord`), geological strata (`0x02` `M64StrataRecord`), phase junctures (`0x03`), and B-Rep shells (`0x04` `M64ShellRecord`). To represent spatially varying bone density, trabecular fabric, muscle fiber orientation, myosteatosis, and SDF fascia sliding in 64-byte cache-aligned bricks (`16×16×16` Hilbert bricks in `LRM3` anatomical micrometer coordinates), we introduce **Mode `0x05`: `M64BioTissueRecord`**:

```rust
/// Mode 0x05: Fixed 64-Byte Biological Constitutive, Densitometric & Fiber Record (`M64BioTissueRecord`).
/// Fits in a single CPU L1 cache line and maps 1:1 to WGSL `array<vec4<u32>, 4>`.
#[repr(C, align(64))]
#[derive(Copy, Clone, Debug, PartialEq, bytemuck::Pod, bytemuck::Zeroable)]
pub struct M64BioTissueRecord {
    // --- 1. Tissue Identity, Compartment & Epistemic Word (12B) ---
    /// 2B: Canonical anatomical tissue class (e.g. CorticalBone, TrabecularBone, HyalineCartilage,
    /// CalcifiedTesserae, CuticularSclerite, SkeletalMuscle, Myocardium, FasciaAponeurosis, Adipose).
    pub tissue_material_id: u16,
    /// 2B: Structural element index in the sibling .10d SKL2 section (0xFFFF = unattached).
    pub skl2_element_idx: u16,
    /// 4B: Packed 32-bit EpistemicProvenanceWord:
    /// [3b status | 5b method_class | 3b observer_role | 3b stability_class | 10b freshness_q10 | 8b confidence_q8]
    pub epistemic_provenance_word: u32,
    /// 4B: Index into the container's AssertionProvenanceTable (0 = canonical taxon prior).
    pub provenance_assertion_idx: u32,

    // --- 2. Skeletal & Soft-Tissue Densitometry & Microarchitecture (16B) ---
    /// 2B: Apparent wet density ρ_app in kg/m³ (e.g., 1850 for cortical bone, 1060 for muscle, 900 for adipose).
    pub apparent_density_kg_m3: u16,
    /// 2B: Mineralization / QCT vBMD in mg HA/cm³ (0..2000; or signed CT HU + 1024 for soft tissue).
    pub mineralization_vbm_or_hu_biased: u16,
    /// 1B: Trabecular Bone Volume Fraction (BV/TV) or Cuticular Calcification ratio (0..255 -> 0.0..1.0).
    pub bone_volume_fraction_u8: u8,
    /// 1B: Cortical Haversian porosity φ_cort OR Muscle Intramuscular Fat Fraction (IMAT/PDFF) (0..255 -> 0.0..1.0).
    pub porosity_or_imat_fraction_u8: u8,
    /// 2B: Cortical shell thickness in 0.01 mm units (0..655.35 mm) OR Trabecular thickness Tb.Th in µm.
    pub cortical_or_trabecular_thickness: u16,
    /// 2B: Principal longitudinal Young's modulus E_1 in f16 GPa (bone) or MPa (soft tissue, scaled by tissue_material_id).
    pub elastic_modulus_e1_f16: u16,
    /// 2B: Transverse/shear modulus ratio E_2/E_1 and G_12/E_1 packed as 2x u8 (0..255 -> 0.0..1.0).
    pub orthotropic_anisotropy_ratios: [u8; 2],
    /// 2B: Local compressive/tensile yield stress σ_yield in f16 MPa.
    pub yield_stress_mpa_f16: u16,
    /// 1B: Pathology / Remodeling / Healing state flags (Intact, Osteopenic, Osteoporotic, SoftCallus, HardCallus, Sclerotic, Implant).
    pub remodeling_pathology_flags: u8,
    /// 1B: Effective contractile muscle quality factor η_myo (0..255 -> 0.0..1.0; 255 for healthy muscle).
    pub muscle_quality_eta_u8: u8,

    // --- 3. Anisotropic Fiber / Osteon / Trabecular Fabric Orientation & Fascia SDF (20B) ---
    /// 6B: Primary material orientation unit vector a_0(X) in S^2 (osteon axis, muscle fascicle, collagen fiber) as 3x i16 SNORM.
    pub primary_fiber_dir_snorm16: [i16; 3],
    /// 6B: Secondary orthotropic/sheet axis b_0(X) in S^2 as 3x i16 SNORM.
    pub secondary_sheet_dir_snorm16: [i16; 3],
    /// 4B: Trabecular fabric eigenvalues (m_1, m_2) as 2x f16 (with m_3 = 3.0 - m_1 - m_2).
    pub fabric_eigenvalues_f16: [u16; 2],
    /// 2B: Signed Distance to nearest anatomical fascia/aponeurosis sliding plane in f16 mm.
    pub fascia_sdf_mm_f16: u16,
    /// 2B: Tangential fascial sliding friction coefficient μ_fascia (u8) + Pennation angle α_0 in degrees (u8).
    pub fascia_friction_and_pennation: [u8; 2],

    // --- 4. Provenance Authority & Integrity (16B) ---
    /// 8B: FNV-1a / BLAKE3 truncated 64-bit hash of the natural-person did:q42 subject/custodian context (human agency, sanctuary / selfhood).
    pub provenance_did_hash: u64,
    /// 4B: Subsurface optical/radiometric albedo + scattering index into Banked LUT.
    pub optical_lut_index: u32,
    /// 4B: CRC-32C checksum of bytes 0..59 (Total = 64B).
    pub record_crc32c: u32,
}
```

### 9.3 `.10d` `SKL2` Section & GPU Compute Buffer Layout (`Etalon` WGSL)
To maximize WebGPU SIMT occupancy and cache locality while supporting cyclic topologies, topological landmarks, densitometry, and epistemic provenance, `Etalon` flattens `.10d` `SKL2` and `.m64` Mode `0x05` into Structure-of-Arrays (SoA) storage buffers:
1. **`StructuralBodyBuffer`:** Calibrated mass $M_i$, center of mass $\mathbf{c}_i$, spatial inertia tensors $\mathbf{I}_i(\rho_{\text{bone}}, \rho_{\text{muscle}}, \rho_{\text{adipose}}) \in \mathbb{R}^{6 \times 6}$, PGA `Motor` world/local transforms, regime dispatch flags (`DCA_RIGID`, `COSSERAT_ROD`, `EXO_SHELL`, `HYDRO_CHAMBER`), compartmental density summary (`mean_cortical_bmd`, `mean_trabecular_bmd`, `min_yield_safety_factor`), and `.m64` brick directory indices.
2. **`ArticulationConstraintBuffer` (`SKL2`):** Spanning-tree PGA `Motor` joints, motion-subspace matrices $\mathbf{S}_j \in \mathbb{R}^{6 \times d_j}$, coupled physiological **Quaternion Swing-Twist reach cones** (or $SO(3)$ SDFs), synovial cartilage contact stiffness/damping, and explicit **Loop-Closure Constraint rows** (`joint_a`, `joint_b`, target relative `Motor`, $6 \times 6$ compliance matrix).
3. **`TopologicalLandmarkBuffer`:** Maps `did:q42` `u64` landmark hashes to `(element_id, triangle_index, barycentric_uv: [f32; 2], normal_offset_m: f32)` so muscle origins, insertions, and wrapping surfaces survive mesh remeshing and NRICP calibration.
4. **`ActuationPathwayBuffer`:** Landmark via-point indices, Hill-model physiological parameters ($F_{\max, m} = \text{PCSA}_m \cdot \sigma_0 \cdot \eta_{\text{myo}}$, optimal fiber length $\ell_{\text{opt}}$, tendon slack length $\ell_{\text{slack}}$, pennation angle $\alpha_0$, muscle radiodensity $\text{HU}_{\text{muscle}}$, $\text{IMAT}$ fraction), moment-arm Jacobians $\mathbf{J}_m(\mathbf{q})$, and incoming `VibeScript` `aura`/`pulse` excitations.
5. **`CalibrationDeltaBuffer` & `AssertionProvenanceTable`:** Compact SSDM shape/density mode weights $(\mathbf{b}, \mathbf{c})$, harmonic warp control cages, per-element/per-landmark 32-bit `EpistemicProvenanceWord`s, and the indexed `AssertionProvenanceTable` storing exact `phenomenonTime`, `acquisitionTime`, `extractionTime`, `ObservationMethod`, and uncertainty intervals.

---

## 10. Foundational SIGGRAPH, Biomechanics & Clinical Densitometry Research Anchors

| Focus Area | Key Literature & Venue | Architectural Relevance |
| :--- | :--- | :--- |
| **Bone Density, Microarchitecture & Anisotropic Elasticity** | Carter & Hayes (1977), *The Compressive Behavior of Bone as a Two-Phase Porous Structure* (JBJS); Cowin (1985), *The Relationship Between the Elasticity Tensor and the Fabric Tensor* (Mech. Mater.); Morgan, Bayraktar & Keaveny (2003), *Trabecular Bone Modulus–Density Relationships Depend on Anatomic Site* (J. Biomech.); Zysset (2003) | Establishes the power-law and fabric-tensor mappings from QCT/DEXA density ($\rho_{\text{app}}, \text{BV/TV}, \mathbf{M}_{\text{fabric}}$) to orthotropic stiffness $\mathbb{C}(\mathbf{X})$ and yield strength $\sigma_{\text{yield}}(\mathbf{X})$. |
| **Mechanostat, Fracture Healing & Osteosarcopenia** | Frost (1987, 2003), *Bone "Mass" and the "Mechanostat"* (Anat. Rec.); Claes & Heigele (1999), *Magnitudes of Local Stress and Strain Along Bony Surfaces Predict the Course and Type of Fracture Healing* (J. Biomech.); Kirk et al. (2020), *Osteosarcopenia: Epidemiology, Diagnosis, and Treatment* | Grounds longitudinal muscle-driven bone remodeling, 4-stage fracture callus mechanobiology, and the coupled bone-density / muscle-density / fall-fracture triad. |
| **Muscle Density (Myosteatosis) & Functional Mobility** | Goodpaster et al. (2000), *Skeletal Muscle Attenuation Determined by Computed Tomography Is Associated with Skeletal Muscle Lipid Content* (J. Appl. Physiol.); Hof, Gazendam & Sinke (2005), *The Condition for Dynamic Stability* (J. Biomech.) | Links CT muscle attenuation ($\text{HU}_{\text{muscle}}$) and MRI Dixon fat fraction ($\text{IMAT}$) to contractile specific tension $\eta_{\text{myo}}$, Margin of Stability ($\text{XCoM}$), and sit-to-stand/gait reserve. |
| **Volumetric Muscle & Visible Human** | Teran et al. (2003, 2005), *Finite Volume Methods for the Simulation of Skeletal Muscle* / *Creating and Simulating Skeletal Muscle from the Visible Human Data Set* (SIGGRAPH / IEEE TVCG) | Establishes B-spline muscle fiber fields, quasi-incompressible transversely isotropic hyperelasticity, and embedded simulation robust against extreme deformation. |
| **Neuromuscular Hierarchy & Coactivation** | Lee & Terzopoulos (2006), *Heads Up! Biomechanical Modeling and Neuromuscular Control of the Neck* (SIGGRAPH); Lee, Sifakis & Terzopoulos (2009), *Comprehensive Biomechanical Modeling and Simulation of the Upper Body* (ACM TOG) | Blueprint for separating voluntary feedforward tone/coactivation (`aura`) from proprioceptive stretch-reflex loops (`pulse`). |
| **Subject-Specific Morphological Calibration** | Ali-Hamadi et al. (2013), *Anatomy Transfer* (SIGGRAPH); Saito et al. (2015), *Computational Bodybuilding* (SIGGRAPH); Kadleček et al. (2016), *Reconstructing Personalized Anatomical Models for Physics-Based Body Animation* (SIGGRAPH Asia) | Mathematical foundations for calibrating canonical internal bone/muscle priors to external scans or medical volumes while preserving joint mechanics. |
| **Scalable Muscle-Actuated Control** | Geijtenbeek et al. (2013), *Flexible Muscle-Based Locomotion for Bipedal Creatures* (SIGGRAPH); Lee et al. (2019), *Scalable Muscle-Actuated Human Simulation and Control* (SIGGRAPH) | Demonstrates generalized muscle-routing optimization and policy learning across diverse creature morphologies and clinical gait conditions. |
| **GPU Soft-Tissue & Hydrostatic Solvers** | Macklin, Müller & Chentanez (2016), *XPBD: Position-Based Simulation of Compliant Constrained Dynamics* (MIG); Chen et al. (2024), *Vertex Block Descent* (SIGGRAPH 2024) | Provides unconditionally stable, massively parallel GPU soft-tissue, fascia sliding, and volume-preserving hydrostatic chamber resolution. |
| **Cosserat Rods for Spines, Fins & Flora** | Bergou et al. (2008), *Discrete Elastic Rods* (SIGGRAPH); Kugelstadt & Schömer (2016), *Position and Orientation Based Cosserat Rods* (SCA) | Unifies bending, twisting, and shear in quaternion/centerline coordinates ideal for teleost spines, fin rays, tails, and FSPM plant stems. |
| **Parallel GPU Multibody Dynamics** | Featherstone (1999), *A Divide-and-Conquer Articulated-Body Algorithm for Parallel $O(\log(n))$ Calculation of Rigid-Body Dynamics* (IJRR); Plancher et al. (2022), *GRiD: GPU-Accelerated Rigid Body Dynamics with Analytical Gradients* (ICRA) | Replaces serial CPU joint trees with parallel GPU binary-tree dynamics and analytical derivatives for inverse biomechanics. |
| **Comparative Ontologies & Paleobiology** | Mungall et al. (2012), *Uberon: An Integrative Multi-Species Anatomy Ontology* (Genome Biology); Witmer (1995), *The Extant Phylogenetic Bracket and the Importance of Reconstructing Soft Tissues in Fossils*; Gatesy et al. (2010), *XROMM* | Grounds cross-species homology reasoning, epistemic provenance for extinct taxa, and empirical 3D skeletal kinematics. |

---

## 11. Implementation Guardrails & Non-Negotiable Invariants

1. **Quaternion Swing-Twist Joint Limits Over Euler Angles:** Biological synovial and arthrodial joints exhibit coupled 3D reach cones (e.g., the human glenohumeral shoulder joint's circumduction envelope depends on axial humeral rotation). Always parameterize joint ROM limits using Swing-Twist quaternion decomposition or implicit spherical signed-distance fields on $SO(3)$ to prevent gimbal lock.
2. **Strict SI Physical Units & Multi-Scale Precision:** Standardize all `.m64` and `Etalon` quantities in SI units ($\text{m}$, $\text{kg}$, $\text{s}$, $\text{N}$, $\text{Pa}$). Because WebGPU relies primarily on 32-bit `f32` arithmetic—and biological subjects span from $10^{-3}\text{ m}$ insects to $3 \times 10^{1}\text{ m}$ whales, sauropods, and forest trees—execute local organism dynamics in body-centric floating-origin coordinates within `.10d` space (`LRM3` micrometer/millimeter frame) before world composition.
3. **Zero-Heap Hot-Path Execution & 42 MB Container Ceiling:** All real-time kinematic, Cosserat, XPBD/VBD, and mobility/fracture-risk evaluators in `Etalon` and `QualiaDB` must operate over caller-supplied slices or pre-allocated GPU buffers without per-frame heap allocation, and respect the 42 MB container admission gate (`skeletal_container.rs`).
4. **Honest Epistemics & Fail-Closed Clinical Calculators:** Following `wellfare_core::clinical` and `clinical_formulas.rs`, never launder a self-reported claim into clinician-confirmed evidence, never drop observation timestamps or methods when compiling `NQuin`s, and never fabricate a clinical/densitometric score when required inputs are absent—record `ClaimBasis::Unknown` or return a structured validation error.
5. **Differentiable Solver Design:** Keep WGSL kinematic, Cosserat, and XPBD/VBD kernels analytically or adjointly differentiable. Differentiability enables **non-invasive inverse biomechanics**—allowing clinicians, veterinarians, and biologists to estimate internal joint contact loads, muscle forces, and bone stress factors ($\Phi(\mathbf{X})$) from external video or motion capture without invasive sensors.
6. **Natural-Person Privacy on Biomedical Calibrations:** Because subject-specific human calibration graphs (`CalibrationDeltaBuffer`, DEXA/CT bone density maps, and `epistemic:DirectlyObserved` / `InferredFromObservation` clinical `NQuin`s) constitute deeply personal biometric signatures, `.hmc` containers calibrated to real individuals must isolate personal delta layers in encrypted `did:q42` (`SensitivityClass::Personal` / `Restricted`) context graphs under the natural person's human agency, human dignity, and sanctuary / selfhood, keeping canonical `QualiaDB` priors public (Permissive Commons) while keeping personal anatomy strictly under the individual's control, honouring the moral and material interests of the author.

---

## 12. Comprehensive Codebase Audit & Phased Engineering Implementation Plan

### 12.1 Summary of Audited Codebase Gaps Across Repositories

| Subsystem & File Path | Current State in Repository | Required Engineering Upgrade |
| :--- | :--- | :--- |
| **`qualia-cooperative-core`**<br>`crates/qualia-cooperative-core/src/contextual_evidence.rs` | `EvidenceDetail` defines `observed_at`, `valid_during`, `uncertainty`, and `media_region`, **but silently drops all four fields in `compile_to_quins()`** (lines 198–238). `ClaimBasis` has only 6 coarse variants (`Measured`, `Described`, `Derived`, `ModelAssumption`, `ArtisticChoice`, `Unknown`). | Emit all temporal, uncertainty, and media-region `NQuin`s; add 7-tier `EpistemicDerivationMode`, `ObservationMethodClass` (`q42m:*`), `ObserverRole`, `inference_formula_iri`, `extracted_at`, `reported_method_iri`, and `TemporalStabilityClass`. |
| **`wellfare-core` (Observations & Clinical)**<br>`crates/wellfare-core/src/anatomy/observations.rs`<br>`crates/wellfare-core/src/clinical.rs` | `BodyObservation` uses a 7-variant `InstrumentKind` (`Declared`, `Scale`, `Tape`, `Watch`, `ClinicalDevice`, `Camera`, `Other`) and a single `at_unix: u32`, disconnected from `EvidencedAssertion`. | Bridge `BodyObservation` and `ClinicalReport` (`ClaimStatus`) into `EvidencedAssertion` / `.q42` `NQuin`s; add bone density (DEXA `aBMD`, T/Z-score, QCT `vBMD`), muscle density (`HU`, `PDFF`, grip strength), and mobility observation codes. |
| **`wellfare-core` (Constitution & BodyFit)**<br>`crates/wellfare-core/src/anatomy/constitution.rs` | `BodyFit::transform_point` performs a 1D/radial bounding-box stretch (`y_norm` thresholds + pregnancy bump), ignoring bone topology, joint centers, bone/muscle density, and muscle moment arms. | Upgrade to 3-Stage SSDM + Stiffness-Penalized NRICP + Harmonic/TPS Co-Calibration; add `SkeletalMuscleDensityConstitution` (cortical/trabecular BMD, fracture healing stage, muscle PCSA/IMAT, segmental mass/inertia). |
| **`qualia-core-db` (Medical Computing)**<br>`crates/qualia-core-db/src/specialized_libs/medical_computing/clinical_formulas.rs` | Implements BMI, BSA, Devine IBW, CKD-EPI 2021 eGFR, MELD, Child-Pugh, QTc, CURB-65, CHA2DS2-VASc. No bone densitometry, muscle quality, Mechanostat, or fracture/mobility risk formulas. | Add deterministic, cited biomechanical & densitometric calculators: Carter-Hayes / Morgan-Keaveny bone modulus & yield stress, DEXA T/Z-score & WHO classification, PCSA & myosteatosis-adjusted $F_{\max}$, Hof Margin of Stability ($\text{XCoM}$), Relative Effort Ratio ($\text{RER}_j$), and Structural Factor of Risk ($\Phi_{\text{vertebra}}, \Phi_{\text{hip}}$). |
| **`qualia-core-db` (Fauna Rig)**<br>`crates/qualia-core-db/src/render/skeletal/fauna_rig.rs` | Hardcoded `FAUNA_MAX_JOINTS = 18`; **omits right forelimb (`RIGHT_SHOULDER`, `RIGHT_ELBOW`, `RIGHT_WRIST_WING`)**; maps arthropods/crustaceans/insects to vertebrate `MonotremeTeleostAmphibian`. | Fix bilateral symmetry immediately; replace fixed 18-joint ceiling with multi-tier (`Tier 0` up to 256 elements, `Tier 1` 32–64, `Tier 2` 18–24) `SKL2` topologies and native Regime III exoskeletal rigs. |
| **`qualia-core-db` (`.10d` Skeletal Section)**<br>`crates/qualia-core-db/src/container_10d/skeletal_section/mod.rs` | `SKL1` supports only an acyclic parent-index tree (`parent < idx`), 4-bone vertex skin weights, and motor keyframe clips. | Add `SKL2` payload format supporting `LoopClosureConstraint`s, `TopologicalLandmarkRecord`s (`did:q42` surface barycentrics), `SwingTwistConeRecord`s, `SSM1` shape/density modes, and `EpistemicProvenanceWord`s. |
| **`qualia-core-db` & `qualia-seal-10d` (`.m64`)**<br>`crates/qualia-core-db/src/q42/m64_matter/`<br>`crates/qualia-seal-10d/src/volume_m64.rs` | `volume_m64.rs` repurposes botanical `M64HoloRecord` (Mode `0x01`) for heart myocardium. No biological tissue/bone/muscle densitometry record exists in `m64_matter`. | Add Mode `0x05` `M64BioTissueRecord` (64B cache-aligned with CRC-32C) encoding $\rho_{\text{app}}$, $\text{vBMD}/\text{HU}$, $\text{BV/TV}$, cortical porosity / muscle $\text{IMAT}$, $E_1$, $\sigma_{\text{yield}}$, $\eta_{\text{myo}}$, fiber vectors $\mathbf{a}_0, \mathbf{b}_0$, trabecular fabric $\mathbf{M}$, and fascia SDF. |
| **`hypermedia-production` (Joint RoM & Anatomy)**<br>`crates/asset-production-vibe/src/living_world_anatomy/joint_rom.rs`<br>`human_welfare_anatomy.rs`<br>`behavioral_hooks.rs` | `joint_rom.rs` uses **decoupled 1D Euler bounds (`Flexion`, `Abduction`, `Rotation`)** on only the 18 fauna joint names. `human_welfare_anatomy.rs` emits ellipsoid scaffolds. `behavioral_hooks.rs` uses 22-token LLM joint offsets. | Replace Euler bounds with coupled `SwingTwistConeConstraint`s; compile VibeScript `aura` & `pulse` neuromuscular channels; add morphisms for densitometric calibration and coupled mobility/fracture-risk evaluation. |
| **`etalon` (`etalon-render`)**<br>`crates/etalon-render/src/skeletal/`<br>`crates/etalon-render/src/vegetation/metamer_fspm.rs` | Serial CPU FK, 2-bone IK & FABRIK, 4-bone DQS, 8 linear morph targets; static pipe-model FSPM trees. | Implement WGSL parallel binary-tree Featherstone DCA (Regime I), Geometrically Exact Cosserat Rods (Regime II), Cuticular Exoskeletons (Regime III), and Graph-Colored VBD / XPBD + Hill-type muscles (Regime IV). |
| **`C:\github\anatomy`**<br>`master/knowledge/shapes.shacl`<br>`master/production/*.vibe` | Split between `human_anatomy.vibe` (ellipsoid schematic) and isolated static single-organ `.vibe` CAD scripts (`heart.vibe`, `femur_left.vibe`). | Update SHACL shapes for 7-tier epistemics + densitometry; unify high-resolution CAD organ masters onto the articulated `SKL2` + `.m64` Mode `0x05` human assembly. |

---

### 12.2 Sub-Agent & Swarm Orchestration Architecture (Cost vs. Complexity Routing & Disjoint Ownership)

Following the ecosystem's agent-role routing policy (`C:\github\ecopunk\docs\planning\implementation-agent-roles.json` and `biosphere-work-packets.json`), implementation is decomposed into **12 bounded, file-disjoint work packets (`BIO-WP-01` through `BIO-WP-12`)** organized into **4 parallel execution waves**.

#### A. Sub-Agent Role Definitions & Model Cost/Complexity Routing
To optimize reasoning quality against token/compute cost, workers are pinned to explicit model tiers based on mathematical/architectural complexity:

| Role ID | Swarm / Sub-Agent Title | Model Tier (`invoke_subagent` / `swarm`) | Reasoning Effort | Cost vs. Complexity Rationale & Scope Boundary |
| :--- | :--- | :--- | :--- | :--- |
| **`inventory_shacl`** | Ontology, SHACL & Fixture Worker | `flash_lite` / `gpt-6-luna` | Medium | **Lowest Cost / Deterministic Declarative Work:** Authoring/updating Turtle/SHACL shapes (`shapes.shacl`), N3 predicate tables, LOINC/UCUM/q42 method IRI mappings, and deterministic test fixtures. Must escalate any Rust ABI or solver math ambiguity. |
| **`bounded_tools`** | Bounded Codec, Formula & Metadata Worker | `flash` / `gpt-6-luna` | High | **Low-to-Medium Cost / Well-Specified Structs & Pure Functions:** Implementing fixed 64-byte `#[repr(C, align(64))]` binary records (`M64BioTissueRecord`), published closed-form clinical/biomechanical calculators (`clinical_formulas.rs`), and `EvidencedAssertion` `NQuin` emission where the exact bit/formula specification is already fixed in Section 9. |
| **`cooperative_records`** | Epistemic & Welfare Profile Bridge Worker | `flash` / `gpt-6-luna` (or `pro` / `gpt-6.1-sol` for complex lifecycle merges) | High | **Medium Cost / Cross-Module State & Privacy Envelopes:** Bridging `wellfare-core` (`BodyObservation`, `ClinicalReport`, `BodyConstitution`, `ReproductiveState`, `SubjectKnowledgeContext`) with `qualia-cooperative-core` (`EvidencedAssertion`) while enforcing `SensitivityClass::Personal` / `Restricted` boundaries. |
| **`engine_integration`** | Container, PGA Kinematic & WGSL Solver Worker | `pro` / `gpt-6.1-sol` | High | **High Complexity / Zero-Heap Numerical & GPU Compute:** Implementing `.10d` `SKL2` cyclic topologies, Quaternion Swing-Twist reach-cone projection on $SO(3)$, 3-stage SSDM + NRICP + Harmonic/TPS co-calibration, and WGSL compute kernels (Featherstone DCA, Cosserat rods, VBD/XPBD + Hill muscles, coupled mobility/fracture-risk evaluator). |
| **`language_runtime`** | VibeScript Neuromuscular (`aura`/`pulse`) Worker | `pro` / `gpt-6.1-sol` | High | **High Complexity / Compiler & Morphism Dispatch:** Extending `asset-production-vibe` (`living_world_anatomy`) to compile `aura` (postural impedance/coactivation/guarding) and `pulse` (CPG/spindle stretch-reflex loops) and wiring new densitometry/calibration morphisms. |
| **`authoring_tools`** | `Poet` Viewport Lens & UI Worker | `pro` / `gpt-6.1-sol` | High | **High Complexity / Interactive 3D Viewport & Inspection:** Implementing the *Epistemic & Temporal Freshness Lens*, *Bone & Muscle Densitometry Lens*, and *Mobility & Structural Risk Lens* in `poet` / Webizen Studio. |
| **`asset_production`** | `Anatomy` Master `.vibe` Assembly Worker | `flash` / `gpt-6.1-sol` | High | **Medium-to-High Complexity / Parametric CAD & Rig Binding:** Binding authored CAD organ/bone `.vibe` masters (`femur_left.vibe`, `heart.vibe`, `human_authored.vibe`) onto the `SKL2` + `.m64` Mode `0x05` human assembly. |
| **`independent_review`** | Independent Technical & Biomechanical Verifier | `pro` / `gpt-6.1-sol` | High | **Independent Audit (`workspace: "inherit"` read-only):** Audits worker diffs against preimage hashes, checks negative/boundary/gimbal-lock/overflow cases, and verifies zero-heap & 42 MB invariants. Authors never self-certify completion. |
| **`coordinator`** | Swarm Coordinator & Serial Build/Test Owner | Coordinator (`inherit`) | High | **Single Shared-Mutation & Cargo Gate Owner:** Owns shared `Cargo.toml` / crate-root `lib.rs` / `mod.rs` registrations, merges reviewed worker branches/shares, and executes all serial `cargo check` / `cargo nextest` runs so parallel workers never contend on Cargo target locks. |
| **`architecture_escalation`** | Principal Architecture Escalation | `pro` / `gpt-6-astra` | High | **On-Demand Escalation Only:** Invoked only if a concrete cross-repository ABI or mathematical contradiction is discovered with documented evidence. |

#### B. Swarm Wave Topology & Parallelism Schedule

```mermaid
flowchart LR
    subgraph W1["Wave 1: Foundation & Codecs (4 Parallel Workers)"]
        WP01["BIO-WP-01 (flash)\nEvidencedAssertion NQuins\n& 4-Axis Temporal Decay"]
        WP02["BIO-WP-02 (flash_lite)\nSHACL Shapes, q42m Taxonomy\n& Densitometry Ontology"]
        WP03["BIO-WP-03 (flash)\nClinical & Densitometric\nCalculators (clinical_formulas.rs)"]
        WP04["BIO-WP-04 (flash)\n.m64 Mode 0x05\nM64BioTissueRecord Codec"]
    end

    subgraph W2["Wave 2: Profiles, SKL2 & Swing-Twist (3 Parallel Workers)"]
        WP05["BIO-WP-05 (flash/pro)\nwellfare-core Densitometry,\nAge/Sex/Endocrine Bridge"]
        WP06["BIO-WP-06 (pro)\n.10d SKL2 Cyclic Container\n& FaunaRig Bilateral/Multi-Tier"]
        WP07["BIO-WP-07 (pro)\nQuaternion Swing-Twist Cones\n(ik_motor.rs & joint_rom.rs)"]
    end

    subgraph W3["Wave 3: Calibration & GPU Solvers (3 Parallel Workers)"]
        WP08["BIO-WP-08 (pro)\n3-Stage SSDM + NRICP +\nHarmonic/TPS Co-Calibration"]
        WP09["BIO-WP-09 (pro)\nEtalon WGSL Regimes I-IV\n(DCA, Cosserat, Exo, VBD/Hill)"]
        WP10["BIO-WP-10 (pro)\nCoupled Mobility (RER, MoS)\n& Fracture Factor-of-Risk Φ"]
    end

    subgraph W4["Wave 4: VibeScript, Anatomy Masters & Poet Lenses (2 Parallel Workers + Reviewer)"]
        WP11["BIO-WP-11 (pro)\nVibeScript aura/pulse &\nC:\\github\\anatomy Master Assembly"]
        WP12["BIO-WP-12 (pro)\nPoet Epistemic, Densitometry\n& Mobility Viewport Lenses"]
    end

    W1 -->|"Coordinator Gate 1\n(Serial Cargo Check/Test)"| W2
    W2 -->|"Coordinator Gate 2\n(Serial Cargo Check/Test)"| W3
    W3 -->|"Coordinator Gate 3\n(Serial Cargo Check/Test)"| W4
```

---

### 12.3 Detailed 12-Work-Packet Swarm Register (`BIO-WP-01` – `BIO-WP-12`)

> **Machine-Readable Register:** See [`C:\github\anatomy\devdocs\biological_kinematic_work_packets.json`](file:///C:/github/anatomy/devdocs/biological_kinematic_work_packets.json) for the complete JSON job register compatible with `swarm` and `invoke_subagent`.

---

#### Wave 1 — Epistemic Provenance, Ontology, Deterministic Calculators & `.m64` Mode `0x05` (Parallel)

* **`BIO-WP-01`: Complete `EvidencedAssertion` & 4-Axis Temporal Decay Compilation**
  * **Role & Model Tier:** `bounded_tools` — `flash` (`gpt-6-luna`, high effort). *Rationale:* Self-contained within a single crate (`qualia-cooperative-core`); predicate layout and 7-tier enum variants are fully specified in Section 4.
  * **Workspace Mode:** `share` | **Depends On:** None (Wave 1)
  * **Disjoint Owned Files:**
    * `C:\github\qualiaDB\crates\qualia-cooperative-core\src\contextual_evidence.rs`
  * **Read-Only Reference Pins:**
    * `C:\github\qualiaDB\crates\qualia-cooperative-core\src\contextual_assertion.rs`
    * `C:\github\qualiaDB\crates\qualia-cooperative-core\src\record.rs`
  * **Deliverables:**
    1. Define `EpistemicDerivationMode` (7 tiers: `DirectlyObserved`, `InferredFromObservation`, `ExtractedFromRecord`, `LongitudinallyProjected`, `StatisticallyCalibrated`, `PhylogeneticallyBracketed`, `AuthorialIntent`), `ObservationMethodClass` (`q42m:*` IRIs), `ObserverRole`, and `TemporalStabilityClass`.
    2. Add `recorded_at`, `extracted_at`, `reported_method_iri`, `inference_formula_iri`, `observer_role`, and `stability_class` to `EvidenceDetail`.
    3. Fix `EvidenceDetail::compile_to_quins()` so `observed_at` (`P_OBSERVED_AT`), `recorded_at` (`P_RECORDED_AT`), `extracted_at` (`P_EXTRACTED_AT`), `valid_during` (`P_VALID_DURING`), `uncertainty` (`P_UNCERTAINTY_STD`, `P_UNCERTAINTY_LO`, `P_UNCERTAINTY_HI`, `P_SAMPLE_SIZE`), `media_region` (`P_MEDIA_REGION`), `observer_role`, `derivation_mode`, `inference_formula_iri`, `reported_method_iri`, and `stability_class` are all emitted as 48-byte `NQuin`s (fixing the silent drop at lines 198–238).
    4. Implement `compute_freshness_weight(phenomenon_unix: u64, eval_unix: u64, stability: TemporalStabilityClass) -> f64` and unit tests verifying 100% roundtrip quin count and validation rules.
  * **Swarm Brief (`@wp01-epistemic`):**
    > `"You own C:\github\qualiaDB\crates\qualia-cooperative-core\src\contextual_evidence.rs. Implement BIO-WP-01 per Section 4 & Section 12.3 of C:\github\anatomy\devdocs\universal_biological_structural_kinematic_specification.md: add the 7-tier EpistemicDerivationMode, ObservationMethodClass, ObserverRole, and TemporalStabilityClass; fix compile_to_quins() so observed_at, recorded_at, extracted_at, valid_during, uncertainty, media_region, and derivation metadata are all emitted into NQuins; add compute_freshness_weight() and unit tests. Do not edit files outside your owned list or run broad workspace builds; report preimage/postimage SHA-256 hashes to the coordinator."`

* **`BIO-WP-02`: SHACL Shapes, `q42m:*` Observation Method Taxonomy & Densitometry Ontology**
  * **Role & Model Tier:** `inventory_shacl` — `flash_lite` (`gpt-6-luna`, medium effort). *Rationale:* Pure declarative RDF/Turtle/SHACL authoring and fixture generation in `C:\github\anatomy`; zero Rust compilation required.
  * **Workspace Mode:** `share` | **Depends On:** None (Wave 1)
  * **Disjoint Owned Files:**
    * `C:\github\anatomy\master\knowledge\shapes.shacl`
    * `C:\github\anatomy\master\knowledge\shapes\radlex-anatomy.shacl.ttl`
    * `C:\github\anatomy\master\knowledge\shapes\dicom-healthcare.shacl.ttl`
    * `C:\github\anatomy\master\knowledge\shapes\epistemic-densitometry.shacl.ttl` (new)
  * **Deliverables:**
    1. Author `epistemic-densitometry.shacl.ttl` and update `shapes.shacl` to codify the Section 9.1 N3/Turtle vocabulary (`bio:*`, `dens:*`, `epistemic:*`, `q42m:*`).
    2. Add SHACL shapes enforcing that: (a) every `DirectlyObserved`, `InferredFromObservation`, and `ExtractedFromRecord` assertion carries `epistemic:phenomenonTime`, `epistemic:hasObservationMethod`, and `epistemic:hasObserverRole`; (b) every `InferredFromObservation` assertion carries `epistemic:derivedFromObservation` and `epistemic:hasInferenceFormula`; (c) every `KinematicArticulation` uses `bio:hasSwingTwistReachCone`; and (d) `dens:*` bone/muscle density and age/sex/endocrine properties carry valid QUDT/UCUM unit bounds.
  * **Swarm Brief (`@wp02-shacl`):**
    > `"You own C:\github\anatomy\master\knowledge\shapes.shacl and C:\github\anatomy\master\knowledge\shapes\*.ttl. Implement BIO-WP-02 per Sections 4, 5, and 9.1 of C:\github\anatomy\devdocs\universal_biological_structural_kinematic_specification.md: create epistemic-densitometry.shacl.ttl and update shapes.shacl to validate the 7-tier epistemic lattice, q42m:* observation methods, 4-axis timestamps, Swing-Twist reach cones, and bone/muscle/age/endocrine densitometry predicates."`

* **`BIO-WP-03`: Deterministic Bone Densitometry, Muscle Quality & Mobility Calculators**
  * **Role & Model Tier:** `bounded_tools` — `flash` (`gpt-6-luna`, high effort). *Rationale:* Pure mathematical functions with published closed-form equations and strict input validation in a single module (`clinical_formulas.rs`).
  * **Workspace Mode:** `share` | **Depends On:** None (Wave 1)
  * **Disjoint Owned Files:**
    * `C:\github\qualiaDB\crates\qualia-core-db\src\specialized_libs\medical_computing\clinical_formulas.rs`
  * **Deliverables:**
    1. Implement cited, deterministic, fail-closed calculators on `MedicalComputingLibrary`:
       * `ct_hu_to_apparent_bone_density` (linear QCT HA phantom calibration $\to \rho_{\text{app}}$),
       * `bone_elastic_modulus_morgan_keaveny` & `bone_yield_stress_carter_hayes` (site-specific femoral neck, trochanter, lumbar vertebra, cortical diaphysis power laws with mineralization ratio $\mu_{\text{min}}$ and trabecular fabric eigenvalue $m_1$),
       * `dexa_t_and_z_score` (returning `DexaClassification`: `Normal`, `Osteopenia`, `Osteoporosis`, `LowBoneMassForAge` based on WHO / ISCD age/sex/cohort rules),
       * `muscle_effective_max_force` ($\text{PCSA} \cdot \sigma_{0,\text{intrinsic}} \cdot (1 - f_{\text{IMAT}}) \cdot \phi_{\text{neural}}$ and CT $\text{HU}_{\text{muscle}} \to f_{\text{IMAT}}$ Goodpaster mapping),
       * `hof_margin_of_stability` ($\mathbf{XCoM}$ vs. $\text{BoS}$ polygon),
       * `joint_relative_effort_ratio` ($\text{RER}_j = |\tau_{\text{req}, j}| / |\tau_{\max, j}|$),
       * `skeletal_factor_of_risk_phi` ($\Phi = \sigma_{\text{applied}} / \sigma_{\text{yield}}$),
       * `sideways_fall_trochanteric_impact_force` (Robinovitch / Bouxsein model with trochanteric soft-tissue attenuation $h_{\text{troch}}$).
    2. Add comprehensive unit tests covering normal, osteopenic, osteoporotic, osteomalacic, pediatric, and invalid/NaN edge cases.
  * **Swarm Brief (`@wp03-formulas`):**
    > `"You own C:\github\qualiaDB\crates\qualia-core-db\src\specialized_libs\medical_computing\clinical_formulas.rs. Implement BIO-WP-03 per Section 5 & Section 12.3 of C:\github\anatomy\devdocs\universal_biological_structural_kinematic_specification.md: add deterministic, cited bone modulus/yield (Morgan-Keaveny / Carter-Hayes), DEXA T/Z-score, myosteatosis-adjusted muscle F_max (Goodpaster), Hof Margin of Stability, Relative Effort Ratio, sideways-fall impact attenuation, and Skeletal Factor of Risk Φ calculators with fail-closed validation and unit tests."`

* **`BIO-WP-04`: `.m64` Mode `0x05` `M64BioTissueRecord` Codec & Seal Integration**
  * **Role & Model Tier:** `bounded_tools` — `flash` (`gpt-6-luna`, high effort). *Rationale:* Exact 64-byte `#[repr(C, align(64))]` struct layout is defined in Section 9.2 and follows the exact pattern of `M64ShellRecord` (`shell_record.rs`) and `Q42ConstituentLutEntry` (`lut_entry.rs`).
  * **Workspace Mode:** `share` | **Depends On:** None (Wave 1)
  * **Disjoint Owned Files:**
    * `C:\github\qualiaDB\crates\qualia-core-db\src\q42\m64_matter\bio_tissue_record.rs` (new)
    * `C:\github\qualiaDB\crates\qualia-core-db\src\q42\m64_matter\chunk_directory.rs`
    * `C:\github\qualiaDB\crates\qualia-core-db\src\q42\m64_matter\checked_reader.rs`
    * `C:\github\qualiaDB\crates\qualia-seal-10d\src\volume_m64.rs`
  * **Deliverables:**
    1. Implement `M64BioTissueRecord` (64 bytes, `Pod`, `Zeroable`, CRC-32C in bytes `60..64`, helper accessors for `f16` modulus/yield/SDF and `snorm16` fiber vectors $\mathbf{a}_0, \mathbf{b}_0$).
    2. Register `M64_MODE_BIO_TISSUE = 0x05` in `chunk_directory.rs` and `checked_reader.rs`.
    3. Add `encode_bio_tissue_m64` in `volume_m64.rs` while keeping `encode_occupancy_m64` backward-compatible.

---

#### Wave 2 — Welfare Constitution/Densitometry Bridge, `.10d` `SKL2` & Quaternion Swing-Twist Cones (Parallel)

* **`BIO-WP-05`: `wellfare-core` Densitometry, Age/Sex/Endocrine Continuum & `EvidencedAssertion` Bridge**
  * **Role & Model Tier:** `cooperative_records` — `pro` (`gpt-6.1-sol`, high effort). *Rationale:* spans personal selfhood privacy boundaries (`SensitivityClass`), reproductive/endocrine state modulators, pediatric/senescent ontogeny, and clinical report lifecycles.
  * **Workspace Mode:** `share` | **Depends On:** `BIO-WP-01` (Wave 1)
  * **Disjoint Owned Files:**
    * `C:\github\qualiaDB\crates\wellfare-core\src\anatomy\densitometry.rs` (new)
    * `C:\github\qualiaDB\crates\wellfare-core\src\anatomy\observations.rs`
    * `C:\github\qualiaDB\crates\wellfare-core\src\anatomy\physiology.rs`
    * `C:\github\qualiaDB\crates\wellfare-core\src\clinical.rs`
  * **Deliverables:**
    1. Create `densitometry.rs` with `SkeletalDensitometryProfile` (cortical/trabecular BMD, T/Z-score, $\mu_{\text{min}}$, physeal fusion status, 4-stage fracture callus state, orthopedic implants) and `MyologicalQualityProfile` (PCSA, $\text{HU}_{\text{muscle}}$, $\text{PDFF}/\text{IMAT}$, $\eta_{\text{myo}}$).
    2. Implement `BodyObservation::to_evidenced_assertion()` in `observations.rs` mapping `InstrumentKind` (`Tape`, `Scale`, `Watch`, `ClinicalDevice`, `Declared`) and LOINC/q42 codes into `EvidencedAssertion` with `ObservationMethodClass` and `TemporalStabilityClass`.
    3. Extend `physiology.rs` (`StateModulator`) to output quantitative biomechanical/constitutive modifiers for gestational/ovulatory ligamentous laxity (relaxin/estrogen), lactational/menopausal bone turnover, and pediatric/senescent age stages.

* **`BIO-WP-06`: `.10d` `SKL2` Cyclic Container & Multi-Tier `FaunaSkeletalRig10d` Overhaul**
  * **Role & Model Tier:** `engine_integration` — `pro` (`gpt-6.1-sol`, high effort). *Rationale:* Zero-heap binary container parsing/encoding under the 42 MB ceiling (`skeletal_container.rs`) and multi-regime topological graph compilation.
  * **Workspace Mode:** `share` | **Depends On:** `BIO-WP-01`, `BIO-WP-04` (Wave 1)
  * **Disjoint Owned Files:**
    * `C:\github\qualiaDB\crates\qualia-core-db\src\container_10d\skeletal_section\mod.rs`
    * `C:\github\qualiaDB\crates\qualia-core-db\src\container_10d\skeletal_section\skl2.rs` (new)
    * `C:\github\qualiaDB\crates\qualia-core-db\src\container_10d\skeletal_container.rs`
    * `C:\github\qualiaDB\crates\qualia-core-db\src\render\skeletal\fauna_rig.rs`
  * **Deliverables:**
    1. Add `SKL2` binary section support (`skl2.rs`) encoding spanning-tree PGA `Motor` joints, `SwingTwistConeRecord`s, `LoopClosureConstraintRecord`s, `TopologicalLandmarkRecord`s (`did:q42` surface barycentrics), `ActuationPathwayRecord`s, `SSM1` basis headers, and `EpistemicProvenanceWord`s while preserving `SKL1` compatibility.
    2. Fix the missing right forelimb (`RIGHT_SHOULDER`, `RIGHT_ELBOW`, `RIGHT_WRIST_WING`) in `fauna_rig.rs`, decouple arthropod exoskeletons (`ExoskeletalCuticularArchetype`) from `MonotremeTeleostAmphibian`, and support Tier 0 (up to 256 elements), Tier 1 (32–64 elements), and Tier 2 (18–24 elements) rigs.

* **`BIO-WP-07`: Coupled Quaternion Swing-Twist Reach Cones & Deontic Rule Compilation**
  * **Role & Model Tier:** `engine_integration` — `pro` (`gpt-6.1-sol`, high effort). *Rationale:* 3D Projective Geometric Algebra ($\text{PGA } \mathcal{G}_{3,0,1}$) `Motor` decomposition into coupled swing-twist quaternions on $SO(3)$ with analytical projection derivatives.
  * **Workspace Mode:** `share` | **Depends On:** None (Wave 1/2 independent math seam)
  * **Disjoint Owned Files:**
    * `C:\github\etalon\crates\etalon-render\src\skeletal\ik_motor.rs`
    * `C:\github\qualiaDB\crates\qualia-core-db\src\render\skeletal\ik_motor.rs`
    * `C:\github\hypermedia-production\crates\asset-production-vibe\src\living_world_anatomy\joint_rom.rs`
  * **Deliverables:**
    1. Implement zero-heap `SwingTwistConeConstraint` in `ik_motor.rs` supporting elliptical/polygonal swing cones on $S^2$ and swing-coupled twist intervals $[\tau_{\min}(\mathbf{s}), \tau_{\max}(\mathbf{s})]$ plus synovial translation bounds.
    2. Upgrade `joint_rom.rs` to replace decoupled 1D `[Flexion, Abduction, Rotation]` Euler bounds with `SwingTwistConeConstraint` and compile coupled Swing-Twist constraints into `Q42LOGIC` Permit/Forbid/Obligate rules across arbitrary `did:q42` joint graphs.

---

#### Wave 3 — 3-Stage SSDM/NRICP Co-Calibration, Regimes I–IV WGSL Solvers & Coupled Mobility Evaluator (Parallel)

* **`BIO-WP-08`: 3-Stage SSDM + Stiffness-Penalized NRICP + Harmonic/TPS Co-Calibration**
  * **Role & Model Tier:** `engine_integration` — `pro` (`gpt-6.1-sol`, high effort). *Rationale:* Non-rigid surface registration, Harmonic Coordinates / Thin-Plate Spline radial basis warping, and automatic muscle moment-arm Jacobian $\mathbf{J}_m(\mathbf{q})$ recomputation.
  * **Workspace Mode:** `share` | **Depends On:** `BIO-WP-05`, `BIO-WP-06` (Wave 2)
  * **Disjoint Owned Files:**
    * `C:\github\qualiaDB\crates\wellfare-core\src\anatomy\constitution.rs`
    * `C:\github\qualiaDB\crates\qualia-core-db\src\medical\reconstruction\anatomy_reg.rs`
  * **Deliverables:**
    1. Upgrade `BodyConstitution::fit` in `constitution.rs` with the 3-stage calibration pipeline (retaining legacy bbox stretch only as a fast Tier-2 fallback):
       * Stage A: Regularized least-squares mapping from anthropometric tape-measure girths, stature, sitting height, scale weight, age/sex/reproductive state, and DEXA/QCT observations to SSDM shape/density weights $(\mathbf{b}, \mathbf{c})$ with `EpistemicDerivationMode::InferredFromObservation` provenance.
       * Stage B: Stiffness-penalized NRICP surface registration (anchored by `CrossFrameRegistrationCertificate` in `anatomy_reg.rs`) and paleontological bilateral SVD retrodeformation.
       * Stage C: Harmonic / TPS soft-tissue co-warping and automatic recomputation of muscle moment-arm Jacobians $\mathbf{J}_m(\mathbf{q})$, $\text{PCSA}_m$, and segmental inertia tensors $\mathbf{I}_i(\rho_{\text{bone}}, \rho_{\text{muscle}}, \rho_{\text{adipose}})$.

* **`BIO-WP-09`: `Etalon` WGSL Regimes I–IV Biomechanical Solvers (DCA, Cosserat, Exo, VBD/Hill)**
  * **Role & Model Tier:** `engine_integration` — `pro` (`gpt-6.1-sol`, high effort). *Rationale:* Core GPU compute shaders and zero-heap Rust host dispatch across all four biomechanical regimes.
  * **Workspace Mode:** `share` | **Depends On:** `BIO-WP-06`, `BIO-WP-07` (Wave 2)
  * **Disjoint Owned Files:**
    * `C:\github\etalon\crates\etalon-render\src\skeletal\dca_multibody.rs` (new)
    * `C:\github\etalon\crates\etalon-render\src\skeletal\cosserat_rod.rs` (new)
    * `C:\github\etalon\crates\etalon-render\src\skeletal\exoskeletal_cuticle.rs` (new)
    * `C:\github\etalon\crates\etalon-render\src\skeletal\vbd_soft_tissue.rs` (new)
    * `C:\github\etalon\crates\etalon-render\src\vegetation\metamer_fspm.rs`
  * **Deliverables:**
    1. Implement CPU reference + WGSL compute kernels for:
       * **Regime I (`dca_multibody.rs`):** Parallel binary-tree Featherstone DCA $O(\log N)$ articulated-body solver with loop-closure Jacobian projection and synovial contact.
       * **Regime II (`cosserat_rod.rs` & `metamer_fspm.rs`):** Geometrically Exact Cosserat Rod solver ($\mathbf{r}(s), \mathbf{q}(s) \in SO(3)$, Darboux vector $\boldsymbol{\Omega}$) driven by `.m64` Mode `0x05` stiffness and `.10d` wind/fluid drag.
       * **Regime III (`exoskeletal_cuticle.rs`):** Cuticular sclerite shell articulation along arthrodial hinges with internal apodeme muscle routing and coelomic volume constraints.
       * **Regime IV (`vbd_soft_tissue.rs`):** Graph-colored Vertex Block Descent (VBD) / quasi-incompressible XPBD ($\det(\mathbf{F}) \approx 1$) with transversely isotropic Hill-type active/passive muscle stress modulated by $\eta_{\text{myo}}$ along $\mathbf{a}_0(\mathbf{X})$ and fascia SDF sliding.

* **`BIO-WP-10`: Coupled Mobility, Effort Reserve & Skeletal Factor-of-Risk Evaluator**
  * **Role & Model Tier:** `engine_integration` — `pro` (`gpt-6.1-sol`, high effort). *Rationale:* Couples inverse dynamics, Hill muscle capacity, Mechanostat strain stimulus, and anisotropic bone yield surfaces.
  * **Workspace Mode:** `share` | **Depends On:** `BIO-WP-03`, `BIO-WP-05`, `BIO-WP-06` (Waves 1–2)
  * **Disjoint Owned Files:**
    * `C:\github\etalon\crates\etalon-render\src\skeletal\mobility_risk_eval.rs` (new)
    * `C:\github\qualiaDB\crates\qualia-core-db\src\mcp\mcp_tool_impls\clinical_risk.rs`
  * **Deliverables:**
    1. Implement `evaluate_coupled_mobility_and_skeletal_risk_zero_heap` computing per-joint Relative Effort Ratio ($\text{RER}_j$), Hof Margin of Stability ($\text{MoS}$), joint reaction wrenches $\mathbf{F}_{\text{joint}}$, cortical/trabecular Structural Factor of Risk ($\Phi(\mathbf{X})$ for sit-to-stand, gait, stair ascent, spinal flexion lift, and sideways fall impact), and Frost Mechanostat remodeling rate $\frac{d\rho_{\text{app}}}{dt}$.

---

#### Wave 4 — VibeScript `aura`/`pulse`, `C:\github\anatomy` Masters, `Poet` Viewport Lenses & Independent Verification

* **`BIO-WP-11`: VibeScript `aura`/`pulse` Morphisms & `C:\github\anatomy` High-Resolution Master Assembly**
  * **Role & Model Tier:** `language_runtime` / `asset_production` — `pro` (`gpt-6.1-sol`, high effort). *Rationale:* Bridges `.vibe` script authoring with `SKL2`, `.m64` Mode `0x05`, and coupled biomechanical evaluation.
  * **Workspace Mode:** `share` | **Depends On:** `BIO-WP-08`, `BIO-WP-09`, `BIO-WP-10` (Wave 3)
  * **Disjoint Owned Files:**
    * `C:\github\hypermedia-production\crates\asset-production-vibe\src\living_world_anatomy\behavioral_hooks.rs`
    * `C:\github\hypermedia-production\crates\asset-production-vibe\src\living_world_anatomy\human_welfare_anatomy.rs`
    * `C:\github\anatomy\master\production\human_authored.vibe`
    * `C:\github\anatomy\master\production\human_atlas.vibe`
    * `C:\github\anatomy\master\production\organs\femur_left.vibe`
    * `C:\github\anatomy\master\production\organs\heart.vibe`
  * **Deliverables:**
    1. Upgrade `behavioral_hooks.rs` to compile `aura` (postural impedance, agonist-antagonist coactivation, pain guarding, fatigue) and `pulse` (CPG oscillators, stretch-reflex spindle $\ell_m, \dot{\ell}_m$ & Golgi tendon $F_m$ feedback loops, balance recovery stepping) into `ActuationPathwayBuffer` descriptors.
    2. Update `human_authored.vibe`, `human_atlas.vibe`, and `organs/*.vibe` to bind high-resolution CAD organ and bone meshes onto the cyclic `SKL2` + `.m64` Mode `0x05` human assembly with `did:q42` topological landmarks and 7-tier `EvidencedAssertion` provenance.

* **`BIO-WP-12`: `Poet` Interactive Epistemic, Densitometric & Mobility Viewport Lenses**
  * **Role & Model Tier:** `authoring_tools` — `pro` (`gpt-6.1-sol`, high effort). *Rationale:* Interactive 3D viewport shaders and clinical/epistemic inspection UI in `poet` / Webizen Studio.
  * **Workspace Mode:** `share` | **Depends On:** `BIO-WP-08`, `BIO-WP-10` (Wave 3)
  * **Disjoint Owned Files:**
    * `C:\github\qualiaDB\crates\qualia-client-core\src\wellfair\anatomy_render.rs`
    * `C:\github\qualiaDB\crates\qualia-client-core\src\wellfair\anatomy_view.rs`
    * `C:\github\qualiaDB\crates\webizen-studio\src\components\wellfair\anatomy_3d_panel.rs`
  * **Deliverables:**
    1. Implement the three interactive viewport lenses and click-to-inspect provenance cards:
       * **Epistemic & Temporal Freshness Lens:** Color-codes the 7 `EpistemicStatus` tiers, shades saturation by decay freshness $w_{\text{eff}}(\Delta t)$, and displays `ObservationMethod` (tape measure vs. DEXA vs. MRI vs. clinical record), timestamps, inference formula, and 95% confidence interval.
       * **Bone & Muscle Densitometry Lens:** Visualizes cortical thickness $t_{\text{cort}}$, trabecular $\rho_{\text{app}}$ / T-score / Z-score, physeal fusion / fracture callus stage, and muscle density ($\text{HU}_{\text{muscle}}$ / $\text{IMAT}$).
       * **Mobility & Structural Risk Lens:** Visualizes muscle Relative Effort Ratios ($\text{RER}_j$), Hof Margin of Stability ($\text{MoS}$), and bone Factor of Risk ($\Phi(\mathbf{X})$).

---

## 13. Verification Gates & Acceptance Criteria

No phase or model package may be declared complete without passing the following deterministic verification gates:

1. **Epistemic & Provenance Roundtrip Gate (`qualia-cooperative-core` & `wellfare-core`):**
   * Compiling any `EvidencedAssertion` or `BodyObservation` (tape measure, DEXA, QCT, MRI, clinical document) into 48-byte `NQuin`s and reading it back preserves $100\%$ of `phenomenonTime`, `acquisitionTime`, `extractionTime`, `ObservationMethodClass`, `ObserverRole`, `EpistemicDerivationMode`, `inference_formula_iri`, `Uncertainty`, and `TemporalStabilityClass` with zero dropped fields.
2. **SHACL & Deontic Gate (`C:\github\anatomy\master\knowledge\shapes.shacl`):**
   * Every `DirectlyObserved`, `InferredFromObservation`, and `ExtractedFromRecord` assertion without a valid `ObservationMethod` and `phenomenonTime` fails closed under SHACL validation.
3. **Binary Container Determinism & 42 MB Gate (`.10d` `SKL2`, `.m64` Mode `0x05`, `.hmc`):**
   * Two consecutive `synth produce` runs from identical `.vibe` and `.q42` inputs produce byte-for-byte identical SHA-256 `.hmc`, `.10d`, and `.m64` containers, with verified whole-file and per-record CRC-32C / BLAKE3 seals under the 42 MB ceiling.
4. **Biomechanical & Densitometric Fidelity Gate (`etalon` & `qualia-core-db`):**
   * Swing-Twist reach cones exhibit zero gimbal lock across the full $SO(3)$ circumduction envelope;
   * Closed kinematic loops (ribcage, radius-ulna, 4-bar jaws) maintain loop closure residual $< 10^{-4}\text{ m}$;
   * Reducing femoral neck or vertebral trabecular $\rho_{\text{app}}$ and muscle density $\eta_{\text{myo}}$ in a calibrated human model deterministically increases the computed Relative Effort Ratio ($\text{RER}_j$) and Skeletal Factor of Risk ($\Phi$) in accordance with published Carter-Hayes / Morgan-Keaveny and Goodpaster biomechanical benchmarks.
