# Legacy Inventory

This inventory is based on the prior repository audit report and must be re-checked against the current repository before migration.

| Legacy element | Treatment | Reason / acceptance condition |
|---|---|---|
| `FinalCode_test_1` | Freeze as reference prototype | Do not grow the monolith; extract chosen capabilities one at a time |
| `Geometry` | Keep concept; refactor | Geometry functions should become side-effect-free and produce deterministic descriptors |
| `Tools` | Strong refactor | Resolve tools by explicit identity/specification; never first match |
| `Set_Up` | Replace interface | Preserve useful setup ideas but replace `inputBox` with `SetupSpec`/job data |
| `ToolPaths` | Treat as legacy | Extract per-strategy behavior into small explicit operations |
| `Turning_Operations` | Defer | Preserve for a later independent turning pipeline |
| Hole recognition code | Replace/update before reuse | Prior report says old recognition methods were retired in November 2026 |
| CAM float parameter handling | Preserve corrected namespace behavior | Prior report notes `adsk.cam.FloatParameterValue` fix |
| Heuristic material/cutting data | Do not migrate as production logic | Replace with approved, provenance-bearing cutting data |
| Broad silent exceptions | Remove from production paths | Fail explicitly with compatibility/validation errors |

## Migration rule

Do not move these files into `legacy/` merely to match a target tree. First create a commit/branch baseline, then make a dedicated approved migration change-set that preserves history and behavior.
