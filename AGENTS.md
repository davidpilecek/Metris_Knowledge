# Instructions for agents

## Purpose

Use this repository as evidence, not as an oracle. Help maintain and apply Metris platform knowledge while keeping verified facts, historical observations and hypotheses separate.

## Before creating or modifying an artifact

1. Read `docs/index.md` and `docs/platform/evidence-model.md`.
2. Read the relevant application directory and its source records.
3. Check the application/version boundary in `catalog/applications.json`.
4. Inventory the input artifact before changing it.
5. Prefer cloning a verified object or structure from the same application version over synthesizing a missing schema.

## Evidence rules

- Treat `confirmed_calibration` and `confirmed_export` as the strongest local evidence, but do not assume they apply to every version.
- Treat `historical_unverified` as a lead to test, not a guarantee.
- Treat `reconstructed_untested` as an implementation candidate that still requires application testing.
- Treat `inferred` and `unknown` as non-authoritative.
- Never promote a claim to confirmed without recording the source or calibration that supports it.
- When sources disagree, preserve both observations with their versions and record the conflict.

## Artifact-editing rules

- Make the smallest targeted change that satisfies the request.
- Preserve unknown fields, identifiers and ordering where practical.
- Do not translate one binding model into another without an explicit, tested mapping.
- Validate syntax first, then application import, rendering, behavior, save and reopen where the application is available.
- A successful parser round trip is not proof of application compatibility.
- Keep production credentials, tokens, personal data and live secrets out of this repository.

## Documentation changes

- Add a source entry to `catalog/sources.json` before relying on new evidence.
- Put application-specific facts below `docs/applications/<application-id>/`.
- Put cross-application facts below `docs/platform/` only when evidence shows they are genuinely shared.
- Record unresolved questions explicitly.
- Update `catalog/applications.json` when coverage, version knowledge or primary documentation changes.
- Run `python tools/validate_repo.py` before handing off changes.

## Display Studio routing

- General file/object structure: `docs/applications/display-studio/knowledge.md`, Sections 1–2.
- Static graphics and rendering: Sections 3–5.
- Faceplate-bound dynamic objects: Section 6.
- Direct OPC bindings and `BoolObjectScada`: Sections 6A–6C.
- Safe parsing and modification: Sections 8 and 8A.
- Runtime placeholders: Section 8B.
- Confidence and unknowns: Sections 9–10.
