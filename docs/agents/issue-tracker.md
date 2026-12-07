# Issue tracker: Local Markdown

Issues and specs live as Markdown files in `.scratch/`.

## Conventions

- One feature per directory: `.scratch/<feature-slug>/`.
- Specs: `.scratch/<feature-slug>/spec.md`.
- Tickets: `.scratch/<feature-slug>/issues/<NN>-<slug>.md`,
  numbered from `01`, with one file per ticket.
- Record triage state in a `Status:` line near the top.
  Use the roles in `triage-labels.md`.
- Append comments under `## Comments`.

## Publishing and fetching

When a skill says to publish to the issue tracker, create the
appropriate spec or ticket file under `.scratch/<feature-slug>/`.

When a skill says to fetch a ticket, read its referenced file.
Resolve bare issue numbers within the relevant feature directory.

## Wayfinding operations

- Map: `.scratch/<effort>/map.md`, containing Notes,
  Decisions-so-far, and Fog.
- Child tickets: `.scratch/<effort>/issues/NN-<slug>.md`.
- Record ticket type in `Type:`:
  research, prototype, grilling, or task.
- Claim: set `Status: claimed` and save before starting work.
- Blocking: record `Blocked by: NN, NN` near the top.
  A ticket is unblocked when every listed blocker is resolved.
- Frontier: choose the first open, unclaimed, unblocked ticket
  by number.
- Resolve: append the answer under `## Answer`, set
  `Status: resolved`, and add a brief finding and ticket link
  to Decisions-so-far in the map.
