# Agent artifact-change workflow

Use this workflow when an agent creates or modifies a Metris application artifact.

## 1. Establish scope

- Identify the application, artifact type and version.
- Read the application's knowledge and its source records.
- Separate requested changes from tempting but unrequested cleanup.

## 2. Preserve the original

- Work on a copy or version-controlled file.
- Hash or otherwise identify the input when repeatability matters.
- Do not remove fields merely because their purpose is unknown.

## 3. Inventory before editing

Capture structure, identifiers, bindings, external references and version markers. For nested formats, validate and inventory every layer independently.

## 4. Classify confidence

Decide whether the intended operation follows confirmed evidence, an untested reconstruction or an inference. If critical behavior is unknown, construct a smaller calibration artifact first.

## 5. Make the narrowest change

Patch intended scalar values or clone a verified template. Preserve unrelated identities, geometry, permissions, mappings and bindings.

## 6. Validate in layers

1. Parse the output format.
2. Compare structural and semantic inventories.
3. Import or open in the target application.
4. Verify rendering and runtime behavior.
5. Save, close and reopen.
6. Test with relevant roles, live/offline states and error cases.

## 7. Feed evidence back

Record newly demonstrated behavior using a calibration/source record, update the application knowledge, and adjust confidence only as far as the evidence supports.
