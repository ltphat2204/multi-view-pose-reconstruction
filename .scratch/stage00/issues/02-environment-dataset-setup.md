# Stage 00 — Reproducible Environment and Dataset Access

Type: task
Status: ready-for-agent

Spec: [Stage 00 — Environment and Dataset Setup](../spec.md)

## Scope

Implement the agreed setup-only dataset-access and local preparation/validation workflow against the already downloaded three-take, six-video EgoPose subset. Preserve every annotation record and its provenance, explicitly represent unavailable data, and provide reproducible offline inventories and notebook evidence. Downloading remains the official Lab22 CLI's responsibility; geometry and final experiment split design are outside this task.

The linked spec is the authoritative requirement and acceptance source. It includes the fixed take/camera/frame coverage, extensive user stories, data contracts, failure behavior, and testing decisions.

## Validation

Use the user-confirmed public dataset-access/preparation boundary. Small fixtures test observable records, manifests, diagnostics, and raw-data preservation; a separate real-subset smoke check and clean-kernel notebook provide integration evidence. Follow all completion requirements in the spec.

## Comments

- Published through the user-invoked to-spec skill after the completed grilling session. All twelve design decisions and the proposed testing boundary were explicitly confirmed.
- Ready-for-agent indicates specification readiness. No implementation is authorized by this publication; wait for a separate explicit implementation request.
