# Metris Platform Knowledge

An evidence-aware, agent-friendly knowledge base for the Metris platform and its applications.

The repository is intended to help people and coding agents:

- understand application file formats and object models;
- create or modify application artifacts safely;
- retain calibration results and version-specific behavior;
- distinguish verified behavior from historical recollection and inference;
- record unknowns instead of silently inventing missing schemas.

## Current coverage

| Application | Coverage | Status |
|---|---|---|
| Display Studio | XML/embedded JSON, calibrated graphical objects, faceplate bindings, historically observed direct OPC bindings, address examples, editing and validation workflow | Seeded; mixed evidence levels are labelled |

Only Display Studio is populated today. The structure is ready for additional Metris applications, but an empty application is not listed as “known” until evidence has been added.

## Start here

1. Read [the knowledge-base index](docs/index.md).
2. Read [the evidence model](docs/platform/evidence-model.md).
3. Open the relevant application from [the application index](docs/applications/index.md).
4. For artifact changes, follow [the agent change workflow](docs/workflows/agent-change-workflow.md).

The full seeded Display Studio reference is in [docs/applications/display-studio/knowledge.md](docs/applications/display-studio/knowledge.md).

## Repository layout

```text
catalog/                 Machine-readable application and source registries
docs/platform/           Cross-application platform knowledge and evidence rules
docs/applications/       Application-specific knowledge
docs/workflows/          Safe capture and artifact-change procedures
templates/               Templates for applications, sources and calibration tests
tools/                   Repository validation tools
AGENTS.md                Operating rules for agents using this repository
```

## Add another Metris application

Follow [Capture a new application](docs/workflows/capture-new-application.md). In short:

1. Register the source material in `catalog/sources.json`.
2. Create `docs/applications/<application-id>/` from the application template.
3. Record exact versions, file types and confidence for each claim.
4. Add the application to `catalog/applications.json` and the application index.
5. Run the validator.

## Validate

Requires Python 3 and no third-party packages:

```text
python tools/validate_repo.py
```

## Scope and ownership

This is a working engineering knowledge base, not a substitute for official product documentation. It deliberately contains open questions and version boundaries. No public redistribution or license is implied.
