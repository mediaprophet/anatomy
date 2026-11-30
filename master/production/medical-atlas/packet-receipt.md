# Anatomy packet receipts

The status tool expects one JSON object per packet under the receipts directory, named by packet ID. It checks file paths and SHA-256 locally. A qualified reviewer record must come from the named human reviewer. This local validation does not authenticate a person's identity or credentials.

Every receipt contains:

- **schema:** qualia.anatomy.packet-receipt/v1
- **packet:** the packet ID.
- **definitionSha256:** the hash reported by packet_status.py for this packet. The definition includes the linked brief and declared input file hashes.
- **status:** passed or blocked.

A **blocked** receipt needs a **reason** describing the exact dependency, failed check, missing evidence or decision. A blocked packet remains open. A draft candidate remains in its run directory until it passes. A **passed** receipt also contains:

- **producer:** attributable worker identifier.
- **dependencyReceipts:** object keyed by prerequisite packet ID, using each accepted prerequisite receipt's file SHA-256.
- **outputs:** nonempty array of objects with **path** and **sha256**. Paths are relative to the Anatomy repository and identify concrete files. Include the resolved coverage or shard manifest in this list.
- **checks:** object keyed by every gate declared in the packet. Each check has **path**, **sha256**, **reviewer**, **reviewerKind**, and **result**. The evidence file must report the inputs, method, actual result and reviewer. The result is **passed** only after the reviewer verifies acceptance. The reviewer is distinct from the producer. Anatomy, clinical and growth reviews require **qualified-human** and an attributable reviewer record.

A changed upstream receipt, changed packet brief, or changed evidence file invalidates a passing receipt downstream. Report terminal release gates separately from routine production progress. Evidence can be linked from multiple gates when it explicitly verifies each one.
