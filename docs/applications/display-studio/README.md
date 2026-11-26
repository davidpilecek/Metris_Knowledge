# Display Studio

## Agent orientation

Display Studio knowledge is consolidated in the [full reference](knowledge.md). It contains both high-confidence calibration results and carefully labelled historical observations.

### Use the reference by task

| Task | Read |
|---|---|
| Understand clipboard XML and `.disp` files | Sections 1–2 |
| Create or modify static graphics | Sections 3–5 and 7–8 |
| Work with faceplate-bound dynamic objects | Section 6 |
| Work with direct OPC bindings | Sections 6A–6C and 8A |
| Investigate `BoolObjectScada` | Section 6B |
| Handle runtime placeholders | Section 8B |
| Review gaps and confidence | Sections 9–10 |

## Important boundary

The calibrated `BoolObject` faceplate schema and the historically observed `BoolObjectScada` direct-binding schema are not interchangeable. Preserve unknown fields and clone from a verified object of the same type and version.

## Recorded versions

The retained material contains assembly-qualified references to:

- `Opp.UI.Components.DisplayStudio, Version=2026.1.1.2`
- `Telerik.Windows.Controls.Diagrams, Version=2024.4.1111.462`

These strings identify the observed material; they do not prove compatibility with every Metris/Display Studio deployment.

## Sources

See `catalog/sources.json` for:

- `display-studio-reference-export`
- `display-studio-calibration-v1`
- `display-studio-historical-conversation-recovery`
