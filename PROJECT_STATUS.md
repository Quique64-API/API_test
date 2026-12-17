# Project Status

## Current phase

Foundation / Sprint 0.

## Completed

- FND-001: **PASSED**. Exact v0.3.0 pack installed on Enrique-approved `develop/cam-v2`, preserving all seven pre-existing tracked paths and the `main` branch. Installation commit: `fc8a4e3ad2d5710f84e84549ba74b22d3ddf7366`.
- FND-006: **PASSED**. Exact pre-installation remote `main` baseline: `977c7772916f8637c5840a371dcc761df7bb56dd`; repository renamed to `Quique64-API/Fusion360-CAM-Automation`. See `docs/REPOSITORY_BASELINE.md` for branch, commit, tree, blob identities and installation verification.
- Installation verification: all 44 pack blobs match the archive; committed test inputs were fetched by exact revision and verified, and the four schema/example checks and 28 pure regression tests passed. FND-005 evidence is available for the Orchestrator's acceptance tracking.
- Two prior Deep Research reports completed and consolidated by the user.
- Public repository originally identified as `Quique64-API/API_test`; it now resolves to `Quique64-API/Fusion360-CAM-Automation`.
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
- ADR-0002: Accepted by Enrique on 2026-12-17 with execution-surface and safety amendments. Local Python API is the sole V1 CAM backend, desktop MCP is experimental research, Compute is excluded and Data MCP is non-execution. FND-003 decision recorded and installed in Git.
- Contract set 0.3.0 and synthetic regression checks updated to enforce all three accepted decisions. Original archive validation evidence remains in VALIDATION_RESULTS.json. The exact installed revision was verified separately; see docs/REPOSITORY_BASELINE.md. No Fusion behavior was tested.

## Immediate next actions

1. Orchestrator reviews the FND-001/FND-006 completion evidence and the post-installation FND-005 pure-check evidence.
2. Review the preserved legacy inventory under FND-007; no migration without explicit approval.
3. Create and review versioned benchmark CAD/CAM reference and explicit inputs.
4. Execute and record the local Fusion/MCP capability spike under its separately approved work item.
5. Approve the milestone-one implementation handoff and implement read-only preflight before CAM mutation.

## Blockers

- FND-009 is blocked: actual local Fusion/MCP capabilities are not yet observed in Enrique's environment. Separately approve the research spike and run it on the actual desktop.
- Exact benchmark tool, material, machine and cutting data are intentionally unspecified.

## Archive provenance

`MANIFEST.json`, `VALIDATION_RESULTS.json` and the archive revision notes are historical evidence for the immutable v0.3.0 installation commit. This live status document and the Sprint 0 backlog are updated separately to record Git acceptance. Do not regenerate the source archive manifest from the evolving project tree.
