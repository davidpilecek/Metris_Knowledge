# Evidence and confidence model

Every material claim should carry, or inherit from its section, one of these statuses.

| Status | Meaning | Permitted use by agents |
|---|---|---|
| `confirmed_calibration` | Repeated or directly observed in a recorded application test. | May guide work within the tested version and conditions. Preserve the boundary. |
| `confirmed_export` | Directly observed in an exported artifact. | May guide parsing of matching artifacts; runtime behavior may still be unknown. |
| `official_documentation` | Stated in official documentation for a named version. | Treat as intended behavior; check actual exports/runtime if compatibility is critical. |
| `historical_unverified` | Recalled or summarized from earlier evidence that is no longer available. | Use to locate/test a feature, not as proof. |
| `reconstructed_untested` | Derived implementation or workflow that has not been exercised in the application. | Use only with explicit validation and preserve an original copy. |
| `inferred` | Interpretation based on surrounding evidence. | Present as a hypothesis and design a test. |
| `unknown` | Missing or conflicting knowledge. | Do not invent a value or behavior. |

## Promotion rule

A claim moves to `confirmed_export` when a retained artifact demonstrates its serialized form. It moves to `confirmed_calibration` when a repeatable test demonstrates behavior. Record the new source and version; do not erase the older provenance.

## Version rule

Evidence applies to the observed version and context. If a version is unavailable, record it as unknown. Never use the repository's newest date as a substitute for the product version.

## Conflicts

When two sources disagree:

1. record both observations and their versions;
2. mark the general rule as unresolved;
3. avoid destructive normalization;
4. create a focused calibration test.
