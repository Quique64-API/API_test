# Contracts — v0.3.0

ADR-0001, ADR-0002 and ADR-0003 are accepted. This contract set is a breaking revision of 0.2.0; do not automatically migrate or assume older example jobs are executable. All four schemas use JSON Schema Draft 2020-12. No production adapter or Fusion behaviour is included.

## Job

- Jobs remain execution-surface independent. The schema version is 0.3.0; do not regard old jobs as authorized.
- Declare intent: illustrative (never executable) or execution_candidate (candidate, not authorization).
- Declare milestone, canonical unit profile and milling mode. The closed operation array enforces exactly Face (M1) or Face → Pocket → Drill → Contour (M2). One setup is represented by the singular setup object.
- Explicit document ID/revision, fixture SHA-256 (raw versioned CAD fixture bytes), body name and occurrence/body path identify the benchmark. Names alone are not unique proof.
- Fixed-box stock dimensions and minimum-corner coordinates in model axes relative to model origin, model-oriented WCS and stock-top-center origin define the requested setup. Verify the actual resulting box and WCS transform in Fusion; do not guess how Fusion places fixed stock.
- Machine, material and holder declarations distinguish specified (identity to verify), unknown (illustrative only) and not_applicable (requires rule, rationale and approval evidence). No applicability exceptions are currently accepted. No null or first-match selection.
- Each tool_ref is job-local, unique and resolves to a library/tool identity and holder declaration. Every operation references a declared tool. Require unique operation IDs; no undeclared or unused tools.
- Each operation identifies the template/revision and the versioned parameter source (approved template snapshot or explicit parameter snapshot). No actual parameter values are supplied. Snapshots must contain canonical inputs and complete provenance, including required cutting data, heights/linking and applicable limits. A snapshot pointer is not proof of approval or correctness.
- Safety flags are both false. Only illustrative job stock sizes/IDs from the previous example are retained; these are not engineering inputs.

## Plan

A plan links the exact job (ID and canonical JSON SHA-256), intent, milestone, unit profile, model and setup. A ready plan reproduces every ordered operation with sequence starting at 1 and the identical tool/template/source references. The full tools and applicability declarations remain in the linked immutable job.

Ready requires execution_candidate intent, `execution_surface: fusion_local_python`, no blocking errors, and verified evidence references for all eight checks: fixture/body, WCS/stock placement, tool/holder, machine/material applicability, template/cutting parameters, unit conversion/compatibility, Fusion capabilities and controlled document. It also requires the actual approved implementation handoff JSON, and M2 additionally requires the accepted M1 result JSON for the same fixture. The implementation handoff must select the identical surface and reference all three ADRs. The Fusion capability pointer must evidence actual compatibility of the local Python adapter, not merely desktop MCP discovery. A blocked plan has at least one structured blocking error and no executable operations; surface is null if unselected, or local Python if selected. A rejected alternative is recorded in structured errors, not as an authorized surface. If evidence becomes stale before write, create a new blocked plan/result; do not reuse an earlier ready plan.

If schema/domain validation fails before a job can be parsed, report structured validation errors without interacting with Fusion; never fabricate a conforming job/plan to claim a run. Persist the original rejected input and errors separately. Valid illustrative input demonstrates a blocked plan/result.

## Result

The result links job/plan IDs and hashes, fixture hash and milestone. Counts refer to **new** objects created for this run, not unrelated existing objects in a document. Record actual observed operation identities and evidence, parameter/toolpath snapshots, environment, Git commit and selected local execution surface. ADR-0002 limits attempted CAM results (failed, awaiting_human_review, passed) to `fusion_local_python`; it must match the plan and verified local Python capability evidence. Blocked results may contain null for no observed surface or local Python consistent with the selected plan. Unauthorized surface requests are rejected and recorded in errors; MCP spike observations use separate research artifacts, not CAM results. Evidence must be derived from observed state, not merely copied from the plan.

- blocked: no CAM mutation, no generated toolpath; structured errors, review pending.
- failed: attempted ready plan did not meet execution or review requirements; preserve actual partial counts, errors and available artifacts. Rejected simulation review yields failed.
- awaiting_human_review: exactly one new setup, exact milestone operation count/order, completed valid toolpaths, matching identities, no errors and evidence available; review pending.
- passed: same technical evidence plus Enrique's explicit dated approval, notes and simulation evidence. Warnings require human disposition even when nonblocking. No postprocessing or machine execution.

The human review evidence must cover the checklist in SAFETY.md, including geometry, tool/holder, stock/WCS, heights, linking, simulation and warnings; verify content, not just presence.

## Handoff

The handoff differentiates research from implementation. For implementation, specify milestone, `execution_surface: fusion_local_python`, and accepted ADR references (ADR-0001, ADR-0002, ADR-0003 and any further applicable accepted decisions). A research handoff has null implementation_milestone and null execution_surface (meaning no CAM execution authority), even if approved; desktop MCP research is distinct. Approval requires Enrique, approved status, true approval and a date; superseded or pending handoffs cannot authorize new work. Hash and validate the linked approved handoff for the exact work package. Verify its scope and dependencies; an approval flag alone is insufficient.

## Fingerprints and evidence

For job/plan/implementation-handoff/prior-result JSON document links use canonical JSON SHA-256: Python json.dumps with sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False, UTF-8 encoding; this version is a Python-specific deterministic encoding, not RFC 8785. Reject duplicated keys and nonfinite values when loading. Other evidence pointers use SHA-256 of the actual artifact bytes and a path relative to the controlled repository/run evidence root. Preflight must resolve the path safely, verify bytes, provenance, applicability/approval, actual Fusion state and freshness. A hash is not a signature or proof of engineering correctness. Do not use fabricated hashes or synthetic test evidence in real plans.

## Validation levels and boundaries

1. JSON Schema: closed shapes, required fields, nonblank identities, canonical units, safety constants, operation count/order and local status implications.
2. Pure domain/bundle checks: scripts/contract_checks.py checks local references, duplicate IDs, cross-file fingerprints/identities/counts, actual handoff/result JSON links and milestone gates. It currently rejects every not_applicable execution-candidate declaration pending an approved rule. The pure candidate_dispatch_errors check additionally rejects blocked or invalid bundles, unavailable approval links, unknown/unsupported runtime surfaces and runtime/plan mismatch. It is a rejection gate, not an executor or permission to dispatch. It never authorizes CAM writes; other referenced evidence bytes/content and engineering decisions still need independent verification.
3. Read-only Fusion preflight: future implementation checks real fixture, exact body identity, compatibility, unique tooling/holder actual state, parameter snapshot/provenance, machine/material, stock/WCS, conversion correctness, approval/evidence files and freshness. Verify the actual runtime is local Python, not an alternative transport or arbitrary code invocation. It must fail closed. No Fusion API/MCP integration, unit conversion implementation or actual machining/simulation has been tested by the pack.

Use scripts/validate_contract_examples.py and python -m unittest discover -s tests -v from the pack root. Positive-path fixtures generated in memory by tests are synthetic; they are not genuine approvals or runs.
