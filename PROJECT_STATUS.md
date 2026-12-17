# Project Status

## Current phase

Foundation / Sprint 0.

## Completed

- Two prior Deep Research reports completed and consolidated by the user.
- Public repository identified as `Quique64-API/API_test`.
- Existing legacy modules identified: `FinalCode_test_1`, `Geometry`, `Set_Up`, `ToolPaths`, `Tools`, `Turning_Operations`.
- Initial project architecture and chat/workspace model agreed in conversation.

## Current findings carried forward from the research reports

- `FinalCode_test_1` is a monolithic prototype and should be frozen as reference rather than extended.
- Interactive `inputBox` flows are incompatible with unattended structured execution.
- First-body and first-tool style assumptions are unsafe and non-deterministic.
- Broad or silent exception handling must be replaced with explicit failures.
- Heuristic material recognition and hard-coded cutting data must not become production defaults.
- Reported retired hole-recognition APIs require migration before reuse.
- The reported `FloatParameterValue` namespace correction must be preserved when extracting CAM parameter logic.

## Current decisions

- ADR-0001: Accepted by Enrique on 2026-12-17 with benchmark, scope, sequence and human-review amendments. FND-002 decision recorded in this pack.
- ADR-0003: Accepted by Enrique on 2026-12-17 with canonical units, explicit applicability, structural/domain/preflight validation and fail-closed gates. FND-004 decision recorded in this pack.
- ADR-0002: Accepted by Enrique on 2026-12-17 with execution-surface and safety amendments. Local Python API is the sole V1 CAM backend, desktop MCP is experimental research, Compute is excluded and Data MCP is non-execution. FND-003 decision recorded; Git installation/commit pending.
- Contract set 0.3.0 and synthetic regression checks updated to enforce all three accepted decisions. Validation evidence in VALIDATION_RESULTS.json applies only to this revised archive. Installation and Git commit are not yet observed.

## Immediate next actions

1. Development Workspace installs this revised pack without moving legacy files, captures exact current Git HEAD, and commits on an approved branch.
2. Re-run schema, example and domain regression checks from the installed revision.
3. Create and review versioned benchmark CAD/CAM reference and explicit inputs.
4. Execute and record the local Fusion/MCP capability spike under its approved work item.
5. Approve the milestone-one implementation handoff and implement read-only preflight before CAM mutation.

## Blockers

- FND-009 is blocked: actual local Fusion/MCP capabilities are not yet observed in Enrique's environment. Separately approve the research spike and run it on the actual desktop.
- Exact benchmark tool, material, machine and cutting data are intentionally unspecified.
- Repository HEAD was publicly accessible during pack creation, but the exact latest commit hash was not independently confirmed by this pack.
