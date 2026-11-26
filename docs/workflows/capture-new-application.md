# Capture a new application

## Required inputs

Obtain at least one of:

- a representative exported artifact;
- official version-specific documentation;
- a repeatable calibration performed in the application;
- a historical note clearly marked as unverified.

## Procedure

1. Choose a stable lowercase application ID using hyphens.
2. Add every source to `catalog/sources.json` using a unique source ID.
3. Create `docs/applications/<application-id>/knowledge.md` from `templates/application-knowledge.md`.
4. Record the application purpose, versions, artifact types, object/data model, integrations, runtime behavior, permissions, safe editing workflow and open questions.
5. Keep observation separate from interpretation. Attach an evidence status to each section or claim.
6. Add a short application `README.md` that routes agents to task-specific sections.
7. Register the application in `catalog/applications.json` and link it from `docs/applications/index.md`.
8. Add focused calibration records from `templates/calibration-record.md` as testing progresses.
9. Run `python tools/validate_repo.py`.

## Raw evidence

Do not commit secrets, credentials, personal data or production-sensitive exports. If raw material cannot be committed, record its controlled location/owner and a sanitized description in the source registry.
