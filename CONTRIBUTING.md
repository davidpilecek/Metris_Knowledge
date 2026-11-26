# Contributing knowledge

Contributions should make the repository more useful without making uncertain claims look authoritative.

## A useful contribution contains

- the application and exact version, if known;
- a source record in `catalog/sources.json`;
- the artifact type and capture method;
- the observation, separated from interpretation;
- an evidence status from the repository evidence model;
- reproduction or calibration steps where possible;
- known limits and open questions.

## Preferred evidence order

1. Repeatable calibration in the named application version.
2. Direct inspection of an exported artifact.
3. Official documentation for the exact version.
4. Historical observation that is not currently reproducible.
5. Reconstruction or inference.

Official documentation can define intended behavior, while calibration can reveal actual behavior. Preserve the distinction when they differ.

## Adding an application

Use `templates/application-knowledge.md` and follow `docs/workflows/capture-new-application.md`. Do not add placeholder applications to the catalog merely because they may exist in the platform.

## Recording calibration

Use `templates/calibration-record.md`. Keep inputs and expected behavior precise enough that another person can repeat the test. Store proprietary or sensitive raw exports only in an approved location; the source record may point to them without committing them.

## Commit hygiene

- Keep unrelated application updates in separate commits.
- Use plain, descriptive commit subjects, such as `Add Display Studio direct OPC calibration`.
- Run `python tools/validate_repo.py` before committing.
