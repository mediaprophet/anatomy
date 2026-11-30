# Anatomy semantics in QualiaDB

Use [RDFS vocabulary](../../knowledge/medical-atlas-vocabulary.n3) for authored anatomical structures, cell types, landmarks, developmental stages and evidence records. Use [SHACL shapes](../../knowledge/shapes/medical-atlas-terminology.shacl.n3) for admissible evidence records and [N3Logic](../../knowledge/medical-atlas-terminology-rules.n3) for the review workflow. Classes describe anatomy and its context. They do not carry ownership, transferability or asset semantics. A Synth asset depicts anatomy and has its own authorship and rights record.

Read OWL and OBO as source formats. Retain pinned references with the published terms, exact identifier and review state. A source term or relation is evidence, with its evidence role identified. Copy no OWL axioms, aliases, generic `Thing` root or external class hierarchy into the authored atlas. Use the source licenses for evidence and the [Synth authorship policy](synth-authorship-policy.md) for all release assets.

This first vocabulary and its shapes cover Cell Ontology evidence. Extend them only as the other evidence types get explicit schemas. VibeScript exposes `SHACL.validate`, `SHACL.extensions` and `N3Logic.evaluate` through Qualia. Use the supported extensions for requirements that need them. Track host capabilities and test positive and negative cases before enabling rules in visitor flows. Q42 sealing or a successful RDF query verifies data availability. Full SHACL validation and rule evaluation need separate evidence.

Existing OWL assertions in other anatomy knowledge files need their own migration and downstream query review before they can be admitted as native model graphs. The atlas execution graph is the scope of this foundation packet.
