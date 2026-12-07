# Domain Docs

## Before exploring

- Read `GLOSSARY.md` at the repo root.
- Read relevant decisions in `docs/adr/`.

If these files are absent, proceed silently. Create them through
domain-modeling when terms or decisions are resolved.

## Layout

This is a single-context repository:

- `GLOSSARY.md`: shared domain vocabulary.
- `docs/adr/`: architecture decision records.

## Vocabulary

Use glossary terms when naming domain concepts in issues,
proposals, hypotheses, code, and tests.

If a needed concept is missing, reconsider the terminology
or note the gap for domain-modeling.

## Decision conflicts

Explicitly identify any existing ADR that a proposal contradicts,
and explain why the decision should be reconsidered.
