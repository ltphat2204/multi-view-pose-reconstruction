# Stage 00 review resolution

The standards and specification review findings against integration `20ef2ae` are addressed without changing the canonical spec or glossary.

## Source availability and inspection retention

`available` always means the named joint was supplied by the source. Every normalized 2D joint separately exposes `retained`: it equals availability in ordinary access and is false for automatic/unlabelled or missing joints in manual-only inspection. Filtered coordinates remain `None`; source point fields, placement and availability remain inspectable. Reference joints are unaffected. Schema documentation and the research notebook describe/display the distinction. Public loader/command fixtures distinguish a supplied filtered joint from a missing joint and prove unchanged source population/provenance. The changed assertions failed before implementation (three failures), then passed.

## Duplicate JSON keys

One shared source reader rejects every repeated object key, even when values match, before dictionary normalization can discard records or fields. File-based configuration, takes, captures, release metadata, annotation inventory/access and camera access all use it. Errors include source path and duplicate key. Nine public regression cases were red before implementation and green afterward: frame keys, record fields, joints, annotation identifiers, cameras, release metadata, take/capture identifiers and configuration. Existing supported missing-joint, empty-record/list, optional-field and timestamp fixtures still pass.

## Shared source operations

A minimal annotation-source helper now serves access, inventory and preparation. One streaming SHA-256 helper now serves preparation asset identities and the notebook runner's raw-preservation evidence. No speculative release abstraction was added.

## Verification

The review checkout installed its own locked environment using `uv sync --locked` (Python 3.12.16). All 42 fixtures passed in that environment. Latest integration was merged before completion (already up to date). Real-source and exact notebook results are recorded in the acceptance evidence update. Final integration review completed; the parent ticket and canonical spec are resolved.
