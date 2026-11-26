---
application_id: display-studio
title: Metris Display Studio XML Reference
last_reviewed: 2026-11-26
source_ids:
  - display-studio-reference-export
  - display-studio-calibration-v1
  - display-studio-historical-conversation-recovery
---

# Metris Display Studio: XML Reference (learned so far)

Status: built from the reference export (`DisplayStudioClaudeTest.txt` / `Overview.disp`), the results of calibration screen v1, and historical notes recovered from earlier Display Studio discussions. The Hammer Mill screen has been generated but not yet checked by screenshot.

### Evidence labels used in this document

| Label | Meaning |
|---|---|
| **Confirmed — calibration/reference** | Observed in the retained reference export or calibration screen and recorded in the original version of this knowledge base. |
| **Historical observation — not revalidated** | Recalled from an earlier user-supplied Display Studio sample or discussion, but the source XML is not currently available for comparison. |
| **Reconstructed guidance — untested** | A reasonable implementation or workflow derived from the known format; it has not yet been round-tripped through Display Studio. |
| **Unknown / inferred** | A hypothesis or open question that must not be treated as product behaviour. |

Unless a subsection says otherwise, Sections 1–8 retain the **confirmed calibration/reference** findings from the uploaded knowledge base. Newly recovered details are labelled individually so that recalled facts do not silently become “confirmed”.

---

## 1. File formats

| Format | What it is | Use |
|---|---|---|
| Clipboard XML (`.txt`) | Telerik `RadDiagram` XML, pasted directly into Display Studio | **Main exchange format** |
| `.disp` | Gzipped JSON (`{"Page": {...,"Objects":[...]}}`) with page metadata, carrying the same objects | Export/import. Includes database IDs. |

Reference page canvas: **1857 × 910**. The app frame (date, permission level, navigation buttons) is separate from the page content.

## 2. XML skeleton

```xml
<?xml version="1.0" encoding="utf-8"?><RadDiagram>
  <Metadata Type="Telerik.Windows.Diagrams.Core.DiagramMetadata" Id="{guid}" />
  <Groups />                                   <!-- or <Group Name="Group 8" /> ... -->
  <Shapes QNs="Opp.UI.Components.DisplayStudio, Version=2026.1.1.2, Culture=neutral, PublicKeyToken=null;">
    <CustomShape Type="Opp.UI.Components.DisplayStudio.ViewModels.ProjectEngineering.PageDesign.CustomShape"
                 Id="{guid}" ZIndex="33" Position="x;y" IsConnectorsManipulationEnabled="False"
                 Content="Opp.Service.Shared.DisplayStudio.TextObject" IsEditable="false"
                 Thickness="0;0;0;0" Size="w;h" RotationAngle="0" MinWidth="1" MinHeight="1"
                 MaxWidth="Infinity" MaxHeight="Infinity" UseDefaultConnectors="True" QN="0"
                 [ParentGroup="Group 8"]
                 CustomShapeSerializationInfo="{escaped JSON}">
      <Connectors QNs="Telerik.Windows.Controls.Diagrams, Version=2024.4.1111.462, Culture=neutral, PublicKeyToken=5803cfa389c90ce7;">
        <!-- 5 connectors: Auto 0.5;0.5 | Left 0;0.5 | Top 0.5;0 | Right 1;0.5 | Bottom 0.5;1 -->
      </Connectors>
    </CustomShape>
  </Shapes>
  <Connections />
</RadDiagram>
```

- `CustomShapeSerializationInfo` holds the real object as JSON, XML-escaped (`&quot;`). The reference file is pure ASCII, so non-ASCII characters are written as `\u00b0` and similar.
- The outer attributes (`Position`, `Size`, `RotationAngle`, `ZIndex`) must match the inner `Data` values (`X/Y`, `Width/Height`, `Angle`, `ZOrder`).
- `MinWidth`/`MinHeight` differ per type. Lines use 0, Mot1D uses 30, ASigIn uses 90×30, BSig uses 40×40, Bool uses 16×16.

### CustomShapeSerializationInfo (outer JSON)

```json
{"$type":"Opp.UI.Components.DisplayStudio.ViewModels.DiagramHelper+CustomShapeSerializationInfo, Opp.UI.Components.DisplayStudio",
 "IsCopied":true, "OriginalShapeId":"{same as shape Id}", "OriginalX":x, "OriginalY":y, "OriginalZ":z,
 "PersistentId":"{new guid}", "ShapeScaleInfo":null, "Groups":null, "IsProtected":false,
 "ObjectType":36, "ObjectPermissions":{...}, "Data":{ ...object... }}
```

| Object (`Data.$type` = `Opp.Service.Shared.DisplayStudio.<X>, Opp.Service.Shared.Core`) | ObjectType |
|---|---|
| TextObject (all static shapes, text, buttons, images) | 36 |
| LineObject | 42 |
| ASigInObject (analog display) | 30 |
| ASigOutObject (analog setpoint) | 31 |
| BSigObject (binary status) | 32 |
| Mot1DObject (motor) | 33 |
| BoolObject (command button/toggle) | 44 |

### Common `Data` fields
`X, Y, Width, Height, Angle, OffsetX/OffsetY (= X/Y), ScaleX/ScaleY (1.0), ZOrder, ID (database id), ObjectID, UniqueId, UniqueIdentifier, Groups, visible, VisibilityReceiveGroup, LayerName, ToolTip, protect`, plus role permissions (`Guest_*`, `Operator_*`, `Maintenance_*`, `Administrator_*`). All permissions were null in the reference file.

### Rules that worked for pasting
- Generate a new GUID for each `Id`, `OriginalShapeId` and `PersistentId`.
- Set `ID` (database id) to **0** so the app treats the object as new and nothing collides with existing rows.
- Keep the `UniqueId`/`UniqueIdentifier` values from the template. The same value is shared by many objects of one type, so these look like class identifiers rather than per-object IDs.
- `Groups` set to null with an empty `<Groups />` element works. Grouping uses the `ParentGroup="Name"` attribute together with a `<Group Name>` entry; this hasn't been tested yet.
- **Best practice:** clone a real object of each type from an export and override only geometry and style. That way every field the app expects is present.

## 3. TextObject (`GraphicType`) map, confirmed by calibration

| GT | Toolbox item | Notes |
|---|---|---|
| 1 | Text | Background transparent by default. |
| 2 | Group box | Shows a header band and a body. |
| 3 | Button | Rounded. Used with `LinkTarget` for popups, e.g. `urn:prjpage:1555:/Popups/...` |
| 4 | Rectangle | Can also hold an image. |
| 5 | Rounded rectangle | Used for the panels/cards in the reference file. |
| 6 | Ellipse | |
| 7 | Triangle (apex up) | Rotate 180° to point down. |
| 8 | Left triangle | |
| 9 | Right triangle | |
| 10 | Arrow left | |
| 11 | Arrow right | Good for flow chevrons; rotate to the needed direction. |
| 12 | Web view | Shows the URL (`WebViewURL`). |
| 13 | Image | Base64 PNG in `CustomImageObj.CustomImage`. |

### Key TextObject fields
`ViewText, FontFamily, FontSize, Fontweight, FontStyle, Horizontalalignment, Verticalalignment, CapitelLetters, Padding ("5"), BorderWidth, ForegroundCustomColor, BackgroundCustomColor, BorderCustomColor, CustomImageObj, LinkTarget, LinkParameter, TitleParameter, WebViewURL`

### Colors
```json
{"$type":"Opp.Service.Shared.DisplayStudio.CustomColorObject, Opp.Service.Shared.Core",
 "Override":true, "SchemeColor":"", "OverrideColor":"#AARRGGBB"}
```
- Alpha works, so semi-transparent fills are fine. `#00......` is fully transparent.
- Theme colours work by setting `Override:false` together with `SchemeColor`. Confirmed: `Colors.Button.Background`. Also seen: `Colors.Defaults.TextBackground` and `Colors.Defaults.TextForeground`.

### Text rendering
| Property | Result |
|---|---|
| `Fontweight` | 0, 1 and 4 render normal. 2, 3 and 5 render bold. **Use 1 for normal and 3 for bold.** |
| `FontStyle` | 0 and 2 render normal. 1 and 3 render italic. **Use 2.** |
| `Horizontalalignment` / `Verticalalignment` | 0 = left/top, 1 = centre, 2 = right/bottom. Works. |
| `Padding` | String value. "0" and "10" both work. |
| `CapitelLetters` | Works and forces upper case. |
| Fonts | Segoe UI, Bahnschrift, Consolas and Arial all render. "Sego UI" (a typo in the reference file) falls back to Segoe UI. Bahnschrift SemiCondensed renders unevenly, so avoid it. |
| Sizes | 9 to 32 tested. Text renders slightly smaller than the same size in a browser. |

### Rectangles and shapes
- `BorderWidth` values from 0 to 6 all work.
- Rotation through `Angle` works, with the shape rotating **around its centre**.
- An image placed on a GT4 rectangle renders on top of the fill.

## 4. Images (GT 13, or any TextObject)

`CustomImageObj`: `CustomImage` (base64 PNG), `IsImageSelected` (true), `Opacity` (0 to 1), `HorizontalAlignment` and `VerticalAlignment` (0 = left/top, 1 = centre, 2 = right/bottom) plus their `...String` counterparts ("Left"/"Center"/...).

- **Scaling is uniform.** The image keeps its proportions and is centred in its box, so it is never stretched. **Always generate images at the exact aspect ratio of the box.** If the ratio doesn't match, the image shrinks and leaves margins.
- Transparent PNGs work, including soft alpha such as glows and shadows over other objects.
- `Opacity` works.
- Image alignment works. Left alignment was confirmed.
- Rendering images at twice the box size keeps them sharp, and file size isn't a problem (an 80 KB image is fine). The reference file uses images up to 626 px.
- Soft card shadows: a blurred rounded-rectangle PNG placed under a GT5 card. These can be rendered at half resolution, because uniform scaling preserves the ratio.

## 5. Lines (`LineObject`)

Fields: `Width` (= length), `Height` (= thickness), `SizeW`, `SizeH`, `LineWidth` (int), `CustomColor`, `Angle`, `Direction` (1), `Line_Type` (0), `Line_DashFormat` ("1" = solid), `Line_StrokeDashCap` (0), `Line_StartArrowType` and `Line_EndArrowType` (1 = none), `IsShowTextEnabled`, `ViewText`.

- **Rotation is around the centre** of the length × thickness box. To draw from (x1,y1) to (x2,y2):
  `L = hypot(dx,dy)`, `angle = atan2(dy,dx)`, `X = midX − L/2`, `Y = midY − width/2`.
- For polylines, extend each segment by width/2 at both ends so the corners close cleanly.
- Widths from 1 to 14 render fine. Alpha colours work.
- Not yet tested: other dash formats and arrowhead types. For now, GT11/GT7 shapes serve as arrowheads.

## 6. Dynamic objects (faceplate-bound calibration findings)

**Evidence: Confirmed — calibration/reference.** This section describes the faceplate-style objects present in the retained export/calibration material. It must not be generalized to direct OPC-bound SCADA objects without checking their serialized data.

Binding sits in a nested block:
```json
"Data":{"$type":"Opp.Service.Shared.DisplayStudio.Faceplate, Opp.Service.Shared.Core","Name":"Mot1D",
 "FaceplateID":"...","ControllerID":"...","ApplicationID":"...","BlockID":"...","BlockName":"#3 - 421M04_Starter","BlockDescription":null}
```
- **Unbinding:** set `ControllerID`, `ApplicationID` and `BlockID` to the all-zero GUID, and `BlockName` and `BlockDescription` to null. This must be done when cloning, because the reference Bool and BSig objects were connected to live commands such as `HMI_PL_CMD.FLT_RESET`.
- `ShowBlockInfo` and `ShowBlockDescription` control the tag name and description shown above the object, at offsets of −25 and −45. Set them to false for a clean high-performance look.

| Object | Observed |
|---|---|
| **ASigIn** | Value box with unit and a blue value bar along the bottom (`BarChartMin`/`BarChartMax`). Key fields: `DisplayUnit`, `DecimalPlaces`, `FontSizeValue`, `FontSizeUnit`. **Background and foreground colour overrides are ignored**, so the box always renders white. Widths below about 118 truncate the value. Showed simulated 50.0 when unbound. |
| **ASigOut** | Shows NaN when unbound. Size 118×32. |
| **Mot1D** | Grey round motor symbol with faint mode icons around it. Rotation works. Key fields: `RotaionAngleOn`/`RotaionAngleOff` (spelled this way in the data), `GraphicType` 1, `DisplayUnit`. Sizes 50 to 80 work. |
| **BSig** | Small round status dot inside a 40×40 box. Fields: `TextOn`, `TextOff`, `FunctionType`, `GraphicType` 1. |
| **Bool** | `GraphicType` 2 with `ButtonType` 2 renders as a white rounded button with an LED and an arrow. `GraphicType` 3 with `ButtonType` 1 renders as a toggle switch. Text comes from `ViewTextOn`/`ViewTextOff`. |

## 6A. Two different binding models

Display Studio material seen so far points to two distinct binding models. They should be inventoried and edited separately.

| Binding model | Where the binding is stored | Typical objects/evidence | Safe editing rule |
|---|---|---|---|
| **Faceplate binding** | A nested `Data` object of type `Opp.Service.Shared.DisplayStudio.Faceplate`, with identity fields such as `FaceplateID`, `ControllerID`, `ApplicationID`, `BlockID`, `BlockName` and `BlockDescription`. | **Confirmed — calibration/reference** for ASigIn, ASigOut, BSig, Mot1D and Bool templates in the retained material. | Rebind or unbind the identity fields as a coherent set. Do not replace them with OPC strings. |
| **Direct OPC binding** | Inside the serialized JSON, below one or more `ProcessData` entries. Recovered key paths include `ProcessData.*.OpcPath.Path`, `OpcDefinition.OpcConnection` and `UseMapping`. | **Historical observation — not revalidated** from an earlier direct-SCADA sample. `BoolObjectScada` was among the reported object types. | Edit the OPC path/connection fields in place while preserving the surrounding `ProcessData` structure and mapping settings. Do not treat these objects as faceplates. |

The binding models solve related problems but are not interchangeable. A faceplate-bound Bool object is associated with a controller/application/block identity. A `BoolObjectScada` is recalled as carrying direct process-data/OPC configuration. Matching visual appearance does not imply matching serialization.

### Direct OPC structure (schematic only)

**Evidence: Historical observation — not revalidated.** The exact names and number of `ProcessData` children vary by object and are not recovered. The following fragment shows only the known key relationships; it is not a paste-ready object schema.

```json
{
  "ProcessData": {
    "<binding-name>": {
      "OpcPath": {
        "Path": "ns=2;s=ROCKWELL.MCMS..."
      },
      "OpcDefinition": {
        "OpcConnection": "<connection-name-or-id>"
      },
      "UseMapping": false
    }
  }
}
```

`UseMapping: false` was encountered in the earlier material, but its full semantics have not been calibrated. Preserve its existing value unless a controlled Display Studio test establishes when it should change.

## 6B. `BoolObjectScada`

**Evidence: Historical observation — not revalidated.** An earlier supplied sample was reported to contain seven `BoolObjectScada` instances and four `TextObject` instances. The counts, exact `$type` strings and complete `BoolObjectScada` schema cannot be rechecked without that original sample.

Practical consequences:

- Do not normalize `BoolObjectScada` to the calibrated faceplate-bound `BoolObject` type.
- Search its deserialized `Data` recursively for `ProcessData`, `OpcPath.Path`, `OpcDefinition.OpcConnection` and `UseMapping` before deciding how it is bound.
- Preserve all unknown object fields when changing an address. Clone from a real `BoolObjectScada` template rather than synthesizing one from the faceplate Bool schema.
- Treat rendering, command semantics, mapping behaviour and permission behaviour as unverified until a calibration object is imported and exercised.

## 6C. Recovered direct OPC UA address examples

**Evidence: Historical observation — not revalidated.** These exact strings were retained from earlier MCMS/Display Studio discussions. They are examples, not universal naming rules.

### Command variables

```text
ns=2;s=ROCKWELL.MCMS.HMI_CMD_BIN._631LS01_CMD.SIMULATION_ON
ns=2;s=ROCKWELL.MCMS.HMI_CMD_BIN._631LS01_CMD.DYN_SIM_ACT
ns=2;s=ROCKWELL.MCMS.HMI_CMD_BIN._631LS01_CMD.INHIBIT
ns=2;s=ROCKWELL.MCMS.HMI_CMD_BIN._631LS01_CMD.SIMULATION_VALUE
```

### Status variables

```text
ns=2;s=ROCKWELL.MCMS.HMI_STAT_BIN_METRIS._631LS01.HMI_STAT.IO_SIGNAL
ns=2;s=ROCKWELL.MCMS.HMI_STAT_BIN_METRIS._631LS01.HMI_STAT.INHIBIT
ns=2;s=ROCKWELL.MCMS.HMI_STAT_BIN_METRIS._631LS01.HMI_STAT.ALARM
```

The retained examples suggest this address anatomy:

| Part | Example | Confidence |
|---|---|---|
| Namespace index | `ns=2` | Present in every retained example. |
| String node identifier | `s=` | Present in every retained example. |
| Channel/device prefix | `ROCKWELL.MCMS` | Environment-specific historical example. |
| Command structure | `HMI_CMD_BIN` | Historical example. |
| Command equipment instance | `_631LS01_CMD` | Historical example. |
| Command member | `SIMULATION_ON` | Historical example. |
| Status structure | `HMI_STAT_BIN_METRIS` | Historical example. |
| Status equipment instance | `_631LS01` | Historical example. |
| Nested status member | `HMI_STAT.IO_SIGNAL` | Historical example. |

The command and status forms are related, but simple string substitution is unsafe: the command instance carries `_CMD`, while the status example has a nested `HMI_STAT` member. Address migration should therefore parse or explicitly map the equipment component and preserve the rest of each address.

## 7. Design conventions in use (high-performance with depth)

- **Background:** canvas `#DDE1E5`; cards are GT5 `#FAFBFC` with a `#D3D8DD` 1 px border and a soft shadow image underneath.
- **Text colours:** ink `#2B2F33`, secondary `#6B7178`, faint `#9AA1A8`. The only accent is `#4A7FB0`, used for card title bars. Saturated colour is reserved for alarms and states.
- **Line styles:** product lines are `#5D656E` at 6 px, aspiration air `#A9BCCD` at 8 px, dust return `#8A9299` at 4 px, and signal lines `#9AA4AE` at 2 px. Every line carries GT11 direction chevrons.
- **Equipment graphics:** procedurally drawn metallic grey PNGs with a single consistent light source (highlight at 30–35 % from the left or top) and dark outlines. Library so far: vessel or bin, duct, fan, motor, hammer mill cutaway, bag filter, screw conveyor, bucket elevator, magnet, rotary valve, alarm halo and card shadow.
- **Equipment labels:** name in bold 11 caps, with the tag ID in grey 10 underneath.
- **Live value labels:** a small grey label above each ASigIn, with the H/HH limits in faint text beside it.

## 8. Workflow and tooling

1. Use the Python builder (`ds.py`), which loads templates from the reference export, clones them, overrides fields, unbinds faceplates and writes the XML.
2. Draw graphics with PIL (`gfx.py`, `gfx2.py`) at three times the target size, then downsample. Generate each image at the exact size of its box.
3. Check the layout with a local preview renderer before handing the file over. The renderer approximates dynamic objects.
4. Paste the XML into an empty page and confirm the result with a screenshot.

## 8A. Parsing and editing direct OPC bindings

**Evidence: Reconstructed guidance — untested against the currently retained export.** The following workflow follows the confirmed XML-with-embedded-JSON architecture and the historically observed OPC key paths, but no previous editing implementation was recovered.

1. Parse the outer XML with an XML parser. Reading `CustomShapeSerializationInfo` through the parser normally decodes XML entities such as `&quot;`; do not manually replace them first.
2. For every `CustomShape`, read `CustomShapeSerializationInfo` and deserialize it with a JSON parser.
3. Record the shape identity and object type before editing: outer `Id`, `Content`, inner `Data.$type`, `ObjectType`, and any `ObjectID`/`UniqueId` values.
4. Recursively inventory every dictionary/list below `Data`. Record each `OpcPath.Path`, the nearest `OpcDefinition.OpcConnection`, the associated `UseMapping`, and the full JSON key path to the value.
5. Classify the object as direct OPC-bound, faceplate-bound, both, or unbound. Do not infer the class from its screen appearance.
6. Apply narrowly scoped changes to the intended scalar address fields. For equipment migrations, replace only a validated equipment component or use an explicit old-to-new address map; avoid broad replacements across the entire JSON text.
7. Serialize the JSON, assign it back to `CustomShapeSerializationInfo`, and let the XML serializer perform entity escaping.
8. Reparse the written XML and every embedded JSON value. Compare a before/after inventory and verify that only the intended paths changed.
9. Import or paste into an isolated Display Studio page, then test rendering, live readback, command action, permissions and save/reopen behaviour.

### Recursive OPC inventory example

```python
import json
import xml.etree.ElementTree as ET


def walk(value, key_path=()):
    if isinstance(value, dict):
        opc_path = value.get("OpcPath")
        if isinstance(opc_path, dict) and "Path" in opc_path:
            opc_definition = value.get("OpcDefinition")
            connection = (
                opc_definition.get("OpcConnection")
                if isinstance(opc_definition, dict)
                else None
            )
            yield {
                "json_key_path": key_path + ("OpcPath", "Path"),
                "opc_path": opc_path["Path"],
                "opc_connection": connection,
                "use_mapping": value.get("UseMapping"),
            }

        for key, child in value.items():
            yield from walk(child, key_path + (key,))

    elif isinstance(value, list):
        for index, child in enumerate(value):
            yield from walk(child, key_path + (index,))


tree = ET.parse("display.xml")
root = tree.getroot()

for shape in root.iter("CustomShape"):
    raw = shape.get("CustomShapeSerializationInfo")
    if not raw:
        continue

    serialized = json.loads(raw)
    for binding in walk(serialized.get("Data", serialized)):
        print(shape.get("Id"), binding)
```

This example intentionally inventories rather than rewrites. Before adding write logic, capture a representative direct OPC-bound export and confirm where `OpcDefinition` and `UseMapping` sit relative to `OpcPath` for each object type.

### Minimum before/after checks

- Same number of shapes, groups, connectors and connections unless the change intentionally adds/removes them.
- Every outer shape `Id`, `OriginalShapeId`, `PersistentId`, database `ID` and object identifier preserved unless the operation intentionally clones an object.
- Outer geometry still matches inner geometry.
- Every embedded JSON value parses after serialization.
- Original and modified OPC inventories differ only at approved JSON key paths.
- Faceplate identity fields remain untouched during a direct OPC migration.
- Display Studio can paste/import, render, save, close and reopen the result.

Passing parser checks is not proof of Display Studio round-trip compatibility. Application import and save/reopen testing remain required.

## 8B. Runtime placeholder

**Evidence: Historical observation — not revalidated.** A previous discussion identified the runtime placeholder:

```text
{PERMISSION_LEVEL}
```

It was discussed as a value supplied by runtime user context, possibly through client-side substitution, server-side context, an internal variable dictionary or backend API data. The actual substitution mechanism, valid placement, escaping rules, update timing and full list of supported placeholders were not confirmed.

Until calibrated:

- Preserve `{PERMISSION_LEVEL}` exactly, including braces and case.
- Do not replace it with a literal permission level during XML generation.
- Treat the app-frame permission display and a placeholder embedded in page/object content as potentially separate behaviours.
- Validate with at least two runtime roles and after navigation/reload before documenting it as confirmed.

## 9. Open questions and next tests

- How GraphicType variants of ASigIn, Mot1D and BSig render (bar graphs, alternative symbols).
- Line dash formats and arrowhead types.
- Groups (`ParentGroup`) and layers (`LayerName`), visibility send and receive, and popup links (`LinkTarget`).
- Whether `FontSizeValue` enlarges the ASigIn value (used for the large figures on the Hammer Mill screen).
- An object bank of reusable, verified symbols.
- Tag binding: a tag list with `ControllerID`/`ApplicationID`/`BlockID`/`FaceplateID` would allow screens to be generated already connected.
- Capture a fresh `BoolObjectScada` export and confirm its exact `$type`, `ProcessData` layout, binding names and command semantics.
- Confirm whether `OpcDefinition` and `UseMapping` are siblings of `OpcPath` for every direct binding, or whether their nesting varies by object/version.
- Test `UseMapping` true versus false with a controlled tag and document the mapping schema.
- Confirm what `OpcDefinition.OpcConnection` contains in the current Display Studio version: display name, identifier, serialized object or another value.
- Round-trip a no-op XML parse/serialize and a one-address edit through paste/import, save, close and reopen.
- Calibrate `{PERMISSION_LEVEL}` placement and substitution for multiple logged-in roles; enumerate other runtime placeholders only from captured evidence.

## 10. Knowledge confidence summary

| Topic | Current status |
|---|---|
| Outer `RadDiagram` XML and embedded JSON architecture | **Confirmed — calibration/reference** |
| Calibrated TextObject, LineObject and faceplate rendering behaviour | **Confirmed — calibration/reference** within the recorded version/sample |
| Faceplate identity fields and unbinding recipe | **Confirmed — calibration/reference** for the retained templates |
| Direct binding key paths: `ProcessData.*.OpcPath.Path`, `OpcDefinition.OpcConnection`, `UseMapping` | **Historical observation — not revalidated** |
| `BoolObjectScada` presence and earlier sample counts | **Historical observation — not revalidated** |
| Exact MCMS command/status addresses in Section 6C | **Historical observation — not revalidated** examples |
| Recursive parsing/inventory code | **Reconstructed guidance — untested** on the missing direct-binding sample |
| XML entity decoding by the parser | Standard parser behaviour, but full Display Studio serialization compatibility remains **untested** |
| `{PERMISSION_LEVEL}` placeholder | **Historical observation — not revalidated**; substitution mechanism unknown |
| Complete schema for each direct OPC object | **Unknown / incomplete** |
| Verified Display Studio no-op and edited round trip | **Not yet established** |
