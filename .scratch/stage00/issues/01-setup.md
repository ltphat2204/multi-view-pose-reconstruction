# Sharpen the Stage 00 spec using a downloaded EgoPose subset

Type: grilling
Status: resolved

## Scope

Sharpen [the Stage 00 spec](../spec.md) using the downloaded data and record the user's decisions. This grilling session is now complete; implementation is a separate task.

## Comments

- License approval verified in the user's screenshot, approval email, and signed-in Lab22 UI. Lab22 0.1.4 uses `LAB22_API_KEY`; legacy AWS guidance does not apply to this flow.
- The user explicitly approved key creation and local configuration. The key is stored outside the repository and expires January 9, 2027. The CLI confirmed access and downloaded metadata plus three takes with two exocentric videos each, body/hand annotations, camera metadata, and capture timesync files.
- Implementation began prematurely before the grilling session was complete. At the user's request, removed the two new package modules, preparation script, and implementation config; restored pyproject.toml and uv.lock to HEAD. Retained the dataset and interview documents. No further implementation is authorized.
- The user confirmed the four data-policy recommendations: setup-only subset, explicit missing/empty samples, all annotation records preserved without fabricated identity, and manual/auto placements retained with provenance. Updated the spec, map, and glossary; no implementation changes were made.
- The user confirmed Q5–Q9 covering setup freezing/source split labels, name-based 17/21/21 representations and provenance, unavailable timestamp handling, the Stage 01 geometry boundary, and official CLI downloading. Updated docs only. Remaining frontier: failures, reproducibility, and acceptance evidence.
- The user confirmed Q10–Q12 covering structural failures, offline reproducibility/raw immutability, and completion evidence. Consolidated all twelve decisions into the spec. Only final confirmation of shared understanding remains; no implementation was authorized or added.
- The user confirmed the final shared understanding, invoked to-spec, and explicitly confirmed the public dataset-access/preparation testing boundary. Published the spec and the separate ready-for-agent task; no implementation was started.

## Answer

The interview settled the setup-only subset, all-record and missing-data preservation, 17/21/21 name-based representation, provenance and timestamp/image-space contracts, official CLI download boundary, structural failure behavior, offline reproducibility, and completion evidence. The user confirmed the consolidated understanding and the testing boundary.

Published the [canonical spec](../spec.md) and [ready-for-agent implementation task](02-environment-dataset-setup.md). Dataset downloads and domain documentation remain available. Implementation requires a separate explicit request.
