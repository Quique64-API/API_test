# Requirements

## Functional requirements

- FR-001: Consume versioned JSON job contracts.
- FR-002: Validate job structure and domain invariants before interacting with Fusion; then complete read-only preflight before any CAM mutation.
- FR-003: Identify the target model/body by explicit identity criteria, never by collection position alone.
- FR-004: Produce a versioned dry-run `plan.json` before CAM mutation. A ready plan must have no blocking errors, linked job fingerprint, exact operation order, verified preflight evidence and approved implementation handoff referencing all three accepted ADRs. Bind the ready plan and implementation handoff to local Python; an illustrative/unverified job cannot be ready.
- FR-005 (ADR-0001): Create exactly one new setup and one face operation for milestone one. After milestone one is accepted, milestone two creates exactly one setup with Face → Pocket → Drill → Contour on the same versioned fixture; no other strategy or order is permitted.
- FR-006: Resolve tools, holders, templates and parameters by explicit identity/revision/source and block if ambiguous, absent or unverified.
- FR-007: Generate toolpaths asynchronously and wait for completion before evaluating success.
- FR-008: Emit structured `result.json` evidence for every integration run.
- FR-009: Record Fusion version, execution surface, capability evidence, fixture/job/plan fingerprints, observed setup and operation identities/counts and toolpath evidence for integration runs.
- FR-010: Record Enrique's manual simulation review with evidence; no passed result until review is approved and complete CAM evidence matches the exact plan.
- FR-011: Preserve a read-only inspection path separate from mutation.
- FR-012: Keep Autodesk API calls behind adapters.
- FR-013 (ADR-0002): Only `fusion_local_python` is authorized for V1 CAM execution. Explicitly bind the plan and implementation handoff to it and record the actual matching runtime in attempted results; the pure job remains transport-independent. Capture desktop MCP discovery in separate research artifacts.

## Safety requirements

- SR-001: No NC generation in milestone one or milestone two unless a later accepted ADR changes scope.
- SR-002: No machine execution from this project.
- SR-003 (ADR-0003): Unknown/ambiguous body, WCS, stock placement, machine, material, tool/holder, template revision, parameter/cutting-data source or unit conversion blocks execution. Explicit not-applicable status requires an accepted applicability rule and verified evidence; none is approved by this pack.
- SR-004: No silent fallback to first body, first tool, default material, default WCS or guessed parameter name.
- SR-005: Broad `except: pass` patterns are prohibited in production paths.
- SR-006: Manual simulation review is required for integration milestone acceptance.
- SR-007: A successful API call is not sufficient evidence of a valid toolpath.
- SR-008 (ADR-0002): Reject unsupported, unknown or mismatched execution surfaces before mutation. No fallback. Research handoffs, remote Compute and Data MCP cannot authorize CAM.

## Quality requirements

- QR-001: Pure domain code must import no `adsk.*` modules.
- QR-002: JSON contracts must validate using standard JSON Schema tooling.
- QR-003: Unit and contract tests must run without Fusion.
- QR-004: Fusion-required tests are marked integration/manual.
- QR-005: Each accepted code change references an approved handoff or ADR.
- QR-006: Each integration run creates a reproducible artifact directory.
- QR-007 (ADR-0003): Canonical units are explicit in job/plan/result: mm, rpm, mm/min, m/min, mm/tooth, degrees. Only adapters convert verified Autodesk-specific units.
- QR-008: Errors are structured and actionable; schema shape, pure domain/cross-contract consistency and actual read-only preflight are distinct validation levels.

## Initial acceptance requirements

Milestone one is complete only when the benchmark reference exists, the job validates, the dry-run plan validates, Fusion health/version evidence is recorded, exactly one setup and one facing operation are created with the requested identities, toolpath generation completes, structured results are saved, and Enrique records manual review.
