# Fusion 360 CAM Automation — initialization pack v0.3.0

ADR-0001, ADR-0002 and ADR-0003 accepted. This is a generated compilation of the files beside it; use those files as the authoritative working copies. The manifest is distributed separately. Historical pre-approval reviews are marked as such.

## AGENTS.md

~~~~~~markdown
# Codex / Development Workspace Instructions

`AGENTS.md` is used here as a coding-workspace instruction file; it does not authorize autonomous agents.

## Authority

Read `PROJECT_CHARTER.md`, `REQUIREMENTS.md`, `SAFETY.md` and accepted ADRs before changing code. Enrique is the approving supervisor.

## Scope control

Implement only work covered by an accepted ADR or an approved handoff. If requirements conflict, stop and surface the conflict.

## Architecture rules

- Keep pure domain logic free of `adsk.*` imports.
- Isolate Fusion interactions behind adapters.
- Use explicit versioned data contracts between planner and adapters; enforce accepted ADR-0001 scope, ADR-0002 execution-surface binding and ADR-0003 canonical-unit/fail-closed gates. The Sprint-0 pure checks are not execution authorization.
- Keep read-only inspection separate from mutation. Only local Fusion Python may execute V1 CAM; bound plan, implementation handoff and actual runtime must match, with all three accepted ADR IDs. MCP research cannot authorize CAM writes; no fallback to MCP/Compute.
- Preserve legacy code intact unless a migration change-set is explicitly approved.

## Safety rules

- Never invent tool, holder, machine, material, stock placement, WCS or cutting parameters; no applicability exception is approved in this pack.
- Never silently choose the first body, first tool or first matching parameter.
- Never add `except: pass` to production paths.
- Never generate NC unless an accepted ADR explicitly permits it.
- Never execute machine code.
- Treat manual simulation review as required evidence.

## Testing rules

- Every change gets unit/contract tests when applicable.
- Fusion-required tests are marked integration/manual.
- Never claim a Fusion path is tested without a run artifact.
- Examples must validate against their schemas.
- Errors must be structured and testable.

## Change discipline

Prefer small change-sets. Each change should state:

1. requirement/ADR/handoff,
2. affected paths,
3. tests run,
4. Fusion/manual tests not run,
5. risks and open questions.
~~~~~~

## ARCHITECTURE.md

~~~~~~markdown
# Architecture

## Core flow

`job.json → schema + domain validation → read-only Fusion preflight → planner → plan.json (ready or blocked) → surface/approval/freshness gate → local Python adapter only if approved/ready → result.json → human review → final result status`

## Layers

### Domain

Pure Python models and rules. Owns jobs, plans, geometry descriptors, tool identities, units and deterministic validation. No Autodesk imports.

### Geometry / recognition

Produces inspectable geometric evidence. Recognition proposes candidate features; it does not approve machining strategy.

### Machining / planning

Converts approved inputs and recognized evidence into explicit operations. Cutting-data provenance is separate from arithmetic calculations.

### Adapters

- `adapters/fusion_api/`: sole V1 CAM execution backend (accepted ADR-0002); in-process Autodesk Python API.
- `adapters/fusion_mcp/`: experimental discovery/read-only research; only separately confirmed reversible non-CAM test on a disposable fixture. No V1 CAM execution.
- `adapters/fusion_compute/`: excluded from V1; future adapter only after a new accepted scope/architecture decision.

The reference adapter converts domain contracts to Autodesk calls and converts observed state back into result contracts. Fusion Data MCP is not a CAM execution backend.

### Validation

Checks schemas, pure domain and cross-contract invariants, counts, identities, operation state, fingerprints, toolpath completion and expected evidence. Read-only preflight verifies actual evidence/compatibility before any mutation. Canonical units are declared in job/plan/result and only converted by adapters. Human review is explicit and mandatory before passed. See docs/CONTRACTS.md.

## Repository target structure

```text
API_test/
├── AGENTS.md
├── PROJECT_CHARTER.md
├── PROJECT_STATUS.md
├── ROADMAP.md
├── REQUIREMENTS.md
├── ARCHITECTURE.md
├── SAFETY.md
├── PROJECT_INSTRUCTIONS.md
├── contracts/
├── examples/
├── docs/
│ ├── decisions/
│ └── runbooks/
├── prompts/
├── research/
├── handoffs/
├── src/cam_automation/
├── adapters/
│ ├── fusion_api/
│ ├── fusion_mcp/
│ └── fusion_compute/
├── config/
├── fixtures/
├── tests/
└── runs/
```

The existing repository files remain where they are until an approved migration change-set moves them into legacy/.

## Execution surfaces

ADR-0002 is accepted. Jobs remain transport-independent; ready plans and implementation handoffs bind the sole permitted CAM surface, `fusion_local_python`, and attempted results must identify the same surface. An implementation handoff references all three accepted ADRs. The pure pre-dispatch rejection gate detects ready/approval/surface inconsistencies; no actual adapter dispatch is implemented yet. Verified on-workstation capability evidence, exact version/compatibility and current preflight remain required before mutation. Reject unsupported/unknown surfaces rather than fall back. FND-009 desktop MCP research uses separate run artifacts and is not execution authorization.

## State and evidence

Git stores specifications and approved project state. runs/ stores generated run artifacts and may be ignored if artifacts are large or machine-specific; any evidence required for an acceptance decision should be summarized in a committed validation record.
~~~~~~

## EXTRACTION_NOTES.md

~~~~~~markdown
# Initialization pack — provenance and approved-decision revision

Baseline source: Initialization Pack for Fusion 360 CAM Automation.pdf, 61 pages.
The initial ZIP was reconstructed from the PDF, not byte-for-byte recovered from an original ZIP. Reconstructed Markdown/JSON and checksum manifest were provided and validated. The uploaded baseline SHA-256 was 7cc1503a4bf7050088abfc512da284ce28f38339655bd39b7b9a6d962618a197.

## Revision 0.2.0 — 2026-12-17

Enrique explicitly approved ADR-0001 and ADR-0003 with the proposed amendments in project chat. ADR-0002 remains proposed and unchanged. The revised pack updates project status, charter, requirements, safety, architecture, roadmap, fixture and validation/runbook documentation, contracts and examples. It adds pure domain/cross-contract validation and synthetic regression tests. ORCHESTRATION_PACK.md and the checksum manifest are regenerated from the revised files.

- The prior illustrative dimensions/identifiers remain non-executable; the examples now record blocked state, not successful CAM generation or observed evidence.
- No actual CAD fixture dimensions, stock placement, cutting values, machine, material, tool or holder are approved or supplied. No applicability rule is approved.
- The synthetic positive/negative test cases are not verified Fusion evidence or actual approvals.
- No GitHub, Fusion, MCP, machine configuration, CAM, toolpath generation or simulation was modified or tested.
- Confirm the current repository name/remote and exact HEAD before installation; the repository is authoritative only once changes are committed by approved Development Workspace workflow.

## Revision 0.3.0 — 2026-12-17

Enrique explicitly approved ADR-0002 with amendments and requested contract/documentation revision and retesting. The supplied v0.2.0 archive SHA-256 is 81258c9a1dc8dc4fc6288c76adc1922db2c3cea1abf0ce9acdaf611e14484ea4. All three ADR decisions are now accepted. This is a breaking contract version bump; the original ZIPs and prior revision record are retained. No Git installation or actual Fusion/MCP run occurred in this revision.
~~~~~~

## PROJECT_CHARTER.md

~~~~~~markdown
# Project Charter

## Mission

Build a human-supervised CAM automation system for Autodesk Fusion 360 that converts explicit, versioned machining intent into deterministic Fusion CAM operations with traceable evidence, tests and manual review gates.

## Repository

- Repository: `Quique64-API/API_test`
- Reference branch at initialization: `main`
- Proposed future development branch: `develop/cam-v2`
- Legacy code remains intact until an approved migration change-set exists.

## Initial scope

ADR-0001 (accepted 2026-12-17) limits V1 to a versioned fixed three-axis milling benchmark: a single prismatic body with a planar top face, rectangular pocket, two through holes and external contour. Milestone one creates exactly one new setup and one facing operation. Only after milestone one is accepted and the next implementation handoff approved may milestone two create one setup with exactly Face → Pocket → Drill → Contour on the same fixture. Enrique manually establishes and reviews the reference before coding each milestone.

## Execution surface (ADR-0002)

Use only the local, in-process Fusion Python API for V1 CAM. Desktop MCP is an experimental capability spike, not a CAM execution backend. Fusion Compute is excluded, and Fusion Data MCP is data management only. Plans/implementation handoffs bind the local Python surface and all three ADRs govern preflight and execution. No alternative-backend fallback.

## Out of scope for V1

Turning, arbitrary-part CAM generation, autonomous feature-to-strategy selection, NC generation, postprocessing, physical machine execution or controller connection, Fusion Compute execution, multi-body planning, probing, 3+2 and five-axis machining. Feature recognition research may proceed separately without being an execution dependency.

## Operating principles

1. Git is the authoritative project state.
2. Chat output becomes project state only when saved as a versioned artifact.
3. Research proposes; accepted ADRs govern implementation.
4. Domain logic remains independent of Autodesk-specific adapters.
5. Safety-critical unknowns fail closed.
6. No silent fallbacks for WCS, tooling, material, stock or cutting data.
7. A Fusion action is not called tested unless a run artifact records it.
8. Manual Fusion simulation review remains mandatory before any later NC-related work.

## Supervisory model

Enrique is the approving project supervisor. `00 — Project Orchestrator` coordinates scope, decisions, backlog and handoffs. Specialized research chats produce evidence and handoffs. `07 — Development Workspace` is the only workspace intended to modify production code and tests.

## Success criteria for milestone one

A known controlled benchmark document can be opened in Fusion; after schema, domain and read-only preflight checks and approved handoff, the target body is identified explicitly, exactly one new setup is created with verified stock placement and WCS, and one face operation with an explicitly identified tool/holder, template revision and approved parameter snapshot. Toolpath generation completes, the generated setup/operation identity and path are validated, a structured result artifact with linked fingerprints is written, and Enrique approves manual simulation review with evidence. `post_processed=false` and `machine_executed=false` are mandatory.
~~~~~~

## PROJECT_INSTRUCTIONS.md

~~~~~~markdown
# Project-wide Chat Instructions

This project is a human-supervised engineering workspace for Fusion 360 CAM automation. Use Git as the authoritative project state. Separate verified facts, observations, assumptions, proposed decisions and accepted decisions. Do not convert research conclusions into implementation requirements unless Enrique approves the corresponding ADR or handoff. Do not claim that a Fusion action, MCP capability, toolpath or schema was tested unless evidence exists. When reporting an experiment, mark it as `PROPOSED`, `OBSERVED`, `PASSED`, `FAILED` or `BLOCKED`. Do not invent machine, tooling, material, WCS, stock or cutting parameters. Unknown safety-critical values block work. No NC generation or machine execution is in initial scope. ADR-0002 binds V1 CAM execution to local Fusion Python only; MCP is experimental research and Compute is excluded. All three accepted ADRs are required in implementation handoffs; reject unknown surfaces or capability/evidence gaps, never fall back. Research chats may produce `research/*.md` and `handoffs/*.json` content but should not modify production code. The Development Workspace owns implementation. The Orchestrator owns backlog, decision preparation, acceptance tracking and synthesis, not autonomous task execution. Prefer narrow, falsifiable work packages. Every work package should include scope, dependencies, acceptance criteria, expected evidence and safety impact.
~~~~~~

## PROJECT_STATUS.md

~~~~~~markdown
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
~~~~~~

## REQUIREMENTS.md

~~~~~~markdown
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
~~~~~~

## ROADMAP.md

~~~~~~markdown
# Roadmap

## Foundation

Create project instructions, ADRs, schemas, validation rules, runbooks, prompts, test structure and legacy inventory. No new CAM behavior.

## Milestone one — Deterministic facing

Inputs are explicit. Produce one milling setup and one facing operation using the sole approved local Fusion Python surface under ADR-0002. Generate and validate the toolpath. Record structured evidence and human simulation review. No NC.

## Milestone two — Four-operation benchmark

Only after milestone one acceptance and approved next handoff, use the same versioned benchmark part and controlled inputs. Expand to exactly one setup and Face → Pocket → Drill → Contour. Preserve explicit tool selection, operation order and validation.

## Geometry and recognition

Research can proceed separately from milestone one without becoming an execution dependency. Extract pure geometry descriptors, update hole recognition to current APIs, recognize holes/pockets as candidate features, and keep feature recognition separate from machining-strategy approval.

## Tooling and machining physics

Separate approved cutting-data sources from deterministic calculations. Add machine limits, tool/holder identity, engagement and provenance. No AI-invented feeds/speeds.

## Generalization

Run against controlled geometric variants, reject unsupported geometry deterministically, and add planning rules only after benchmarks prove each new capability.

## Turning

Revisit legacy turning work as a separate pipeline after the milling path is stable.

## Compute backend

Desktop MCP research can characterize observed capabilities but cannot execute V1 CAM. Consider MCP or Fusion Compute execution only after the local backend satisfies the same contract and acceptance tests and a new accepted scope/architecture decision explicitly permits it.
~~~~~~

## SAFETY.md

~~~~~~markdown
# Safety Boundaries

## Non-negotiable initial boundaries

- Do not generate NC code.
- Do not postprocess.
- Do not execute machine code.
- Do not connect this project to a machine controller.
- Do not infer missing machining inputs.
- V1 CAM is permitted only through local Fusion Python, with a matching ready plan, approved implementation handoff referencing ADR-0001/0002/0003 and verified capability evidence. No MCP or Compute fallback; desktop MCP research cannot mutate CAM.
- Do not treat feature recognition as proof of machinability.
- Do not treat toolpath generation as proof of collision-free machining.

## Fail-closed conditions

Execution must stop with a structured blocking error when any required input is unknown, ambiguous or incompatible, including target body/document revision, WCS definition, stock and its explicit placement, tool/library/holder identity, material/machine identity and required limits, template/revision, CAM parameter identity and provenance, or unit conversion. Required values must be verified during read-only preflight. Unknown and unverified are distinct from explicitly not applicable; the latter requires an accepted applicability rule and evidence (none is approved in this pack). No placeholder, omitted value or null grants permission. Schema/domain validation precedes Fusion interaction; unsupported, unknown or mismatched execution surfaces and missing ADR/approval links are blocking errors; capability and actual state verification precede mutation.

## Human review

A result cannot be passed without matching observed setup/operation identities/counts, completed/valid toolpaths, no blocking errors, and Enrique's recorded approval and simulation evidence. Warnings must be reviewed. For each Fusion integration milestone Enrique must inspect, at minimum: target body, setup orientation, WCS origin, stock definition, tool/holder, operation geometry, heights, linking/entry behavior, generated toolpath, remaining stock where relevant, collisions/gouges where the available simulation supports them, and warnings.

## Cutting data

The system may calculate RPM/feed from approved source data and formulas, but it may not invent source values such as surface speed, chip load, axial/radial depth or engagement. Approved source/provenance must be stored with the configuration.

## Error handling

Production code must not suppress exceptions with `except: pass`. Compatibility fallbacks must be explicit, tested and recorded. Unsupported API versions must produce a compatibility error rather than guess.

## Future NC boundary

A later ADR must explicitly define machine, controller, postprocessor, work offsets, test environment and approval gates before NC generation can enter scope.
~~~~~~

## VALIDATION_RESULTS.json

~~~~~~json
{
  "actual_test_performed": true,
  "contract_version": "0.3.0",
  "validator": "jsonschema 4.26.0 Draft 2020-12",
  "python_version": "3.12.16",
  "environment": "Linux x86_64",
  "passed": true,
  "validation_date": "2026-12-17",
  "results": {
    "job": {
      "schema_valid": true,
      "example_valid": true
    },
    "plan": {
      "schema_valid": true,
      "example_valid": true
    },
    "result": {
      "schema_valid": true,
      "example_valid": true
    },
    "handoff": {
      "schema_valid": true,
      "example_valid": true
    },
    "example_bundle": {
      "cross_contract_valid": true,
      "plan_status": "blocked",
      "result_status": "blocked"
    }
  },
  "regression_suite": {
    "command": "python -m unittest discover -s tests -v",
    "test_methods_run": 28,
    "failures": 0,
    "errors": 0,
    "skipped": 0,
    "passed": true,
    "output": "test_all_examples_valid (test_contracts.ContractTests.test_all_examples_valid) ... ok\ntest_all_implementation_adrs_required (test_contracts.ContractTests.test_all_implementation_adrs_required) ... ok\ntest_attempted_result_capabilities_match_plan (test_contracts.ContractTests.test_attempted_result_capabilities_match_plan) ... ok\ntest_awaiting_review_and_rejected_review (test_contracts.ContractTests.test_awaiting_review_and_rejected_review) ... ok\ntest_blocked_result_cannot_claim_execution (test_contracts.ContractTests.test_blocked_result_cannot_claim_execution) ... ok\ntest_blocked_surface_recording (test_contracts.ContractTests.test_blocked_surface_recording) ... ok\ntest_candidate_dispatch_m2_requires_accepted_local_python_m1 (test_contracts.ContractTests.test_candidate_dispatch_m2_requires_accepted_local_python_m1) ... ok\ntest_candidate_dispatch_rejects_wrong_runtime_or_blocked_plan (test_contracts.ContractTests.test_candidate_dispatch_rejects_wrong_runtime_or_blocked_plan) ... ok\ntest_domain_tool_refs (test_contracts.ContractTests.test_domain_tool_refs) ... ok\ntest_duplicate_id (test_contracts.ContractTests.test_duplicate_id) ... ok\ntest_duplicate_tool_ref (test_contracts.ContractTests.test_duplicate_tool_ref) ... ok\ntest_handoff_approval_consistency (test_contracts.ContractTests.test_handoff_approval_consistency) ... ok\ntest_handoff_required_and_approved (test_contracts.ContractTests.test_handoff_required_and_approved) ... ok\ntest_handoff_surface_and_research_separation (test_contracts.ContractTests.test_handoff_surface_and_research_separation) ... ok\ntest_job_and_plan_fingerprints (test_contracts.ContractTests.test_job_and_plan_fingerprints) ... ok\ntest_job_scope_and_required_inputs (test_contracts.ContractTests.test_job_scope_and_required_inputs) ... ok\ntest_m1_synthetic_positive (test_contracts.ContractTests.test_m1_synthetic_positive) ... ok\ntest_m2_prior_acceptance (test_contracts.ContractTests.test_m2_prior_acceptance) ... ok\ntest_m2_synthetic_positive (test_contracts.ContractTests.test_m2_synthetic_positive) ... ok\ntest_m2_wrong_order_or_count (test_contracts.ContractTests.test_m2_wrong_order_or_count) ... ok\ntest_old_contract_versions_rejected (test_contracts.ContractTests.test_old_contract_versions_rejected) ... ok\ntest_plan_guards (test_contracts.ContractTests.test_plan_guards) ... ok\ntest_plan_operation_identity (test_contracts.ContractTests.test_plan_operation_identity) ... ok\ntest_ready_plan_surface_gate (test_contracts.ContractTests.test_ready_plan_surface_gate) ... ok\ntest_result_guards (test_contracts.ContractTests.test_result_guards) ... ok\ntest_result_operation_identity (test_contracts.ContractTests.test_result_operation_identity) ... ok\ntest_result_surface_all_attempted_states (test_contracts.ContractTests.test_result_surface_all_attempted_states) ... ok\ntest_unapproved_applicability_rule (test_contracts.ContractTests.test_unapproved_applicability_rule) ... ok\n\n----------------------------------------------------------------------\nRan 28 tests in 0.340s\n\nOK"
  },
  "evidence_status": {
    "schema_and_example_validation": "PASSED",
    "pure_cross_contract_regression": "PASSED",
    "pure_candidate_dispatch_rejection": "PASSED",
    "actual_fusion_mcp_preflight": "BLOCKED",
    "actual_fixture_cam_toolpath_and_simulation": "BLOCKED",
    "git_repository_installation": "NOT_PERFORMED"
  },
  "scope_note": "Schema and pure synthetic contract tests only. No actual tooling, fixture, Fusion/MCP, CAM, unit conversion, machine, toolpath, simulation, actual dispatch or repository behaviour tested; no execution authorized."
}
~~~~~~

## contracts/handoff.schema.json

~~~~~~json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "handoff.schema.json",
  "title": "Research Handoff",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_version",
    "handoff_id",
    "topic",
    "status",
    "scope",
    "evidence",
    "findings",
    "recommendations",
    "tests_required",
    "safety_implications",
    "open_questions",
    "affected_paths",
    "approval",
    "kind",
    "implementation_milestone",
    "accepted_adr_ids",
    "execution_surface"
  ],
  "properties": {
    "schema_version": {
      "const": "0.3.0"
    },
    "handoff_id": {
      "type": "string",
      "minLength": 1
    },
    "topic": {
      "type": "string",
      "minLength": 1
    },
    "status": {
      "enum": [
        "draft",
        "review_required",
        "approved",
        "superseded"
      ]
    },
    "scope": {
      "type": "string",
      "minLength": 1
    },
    "evidence": {
      "type": "array",
      "items": {
        "type": "object",
        "additionalProperties": false,
        "required": [
          "kind",
          "description"
        ],
        "properties": {
          "kind": {
            "enum": [
              "documented",
              "observed",
              "inferred"
            ]
          },
          "description": {
            "type": "string"
          }
        }
      }
    },
    "findings": {
      "type": "array",
      "items": {
        "type": "string"
      }
    },
    "recommendations": {
      "type": "array",
      "items": {
        "type": "string"
      }
    },
    "tests_required": {
      "type": "array",
      "items": {
        "type": "string"
      }
    },
    "safety_implications": {
      "type": "array",
      "items": {
        "type": "string"
      }
    },
    "open_questions": {
      "type": "array",
      "items": {
        "type": "string"
      }
    },
    "affected_paths": {
      "type": "array",
      "items": {
        "type": "string"
      }
    },
    "approval": {
      "type": "object",
      "additionalProperties": false,
      "required": [
        "owner",
        "approved",
        "date"
      ],
      "properties": {
        "owner": {
          "type": "string",
          "minLength": 1
        },
        "approved": {
          "type": "boolean"
        },
        "date": {
          "type": [
            "string",
            "null"
          ],
          "format": "date"
        }
      }
    },
    "kind": {
      "enum": [
        "research",
        "implementation"
      ]
    },
    "implementation_milestone": {
      "enum": [
        null,
        "milestone_1",
        "milestone_2"
      ]
    },
    "accepted_adr_ids": {
      "type": "array",
      "items": {
        "type": "string",
        "pattern": "^ADR-[0-9]{4}$"
      },
      "uniqueItems": true
    },
    "execution_surface": {
      "anyOf": [
        {
          "const": "fusion_local_python"
        },
        {
          "type": "null"
        }
      ]
    }
  },
  "allOf": [
    {
      "if": {
        "properties": {
          "kind": {
            "const": "implementation"
          }
        }
      },
      "then": {
        "properties": {
          "implementation_milestone": {
            "enum": [
              "milestone_1",
              "milestone_2"
            ]
          },
          "accepted_adr_ids": {
            "allOf": [
              {
                "contains": {
                  "const": "ADR-0001"
                }
              },
              {
                "contains": {
                  "const": "ADR-0002"
                }
              },
              {
                "contains": {
                  "const": "ADR-0003"
                }
              }
            ]
          },
          "execution_surface": {
            "const": "fusion_local_python"
          }
        }
      },
      "else": {
        "properties": {
          "implementation_milestone": {
            "const": null
          },
          "execution_surface": {
            "const": null
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "status": {
            "const": "approved"
          }
        }
      },
      "then": {
        "properties": {
          "approval": {
            "properties": {
              "owner": {
                "const": "Enrique"
              },
              "approved": {
                "const": true
              },
              "date": {
                "type": "string",
                "format": "date"
              }
            }
          }
        }
      },
      "else": {
        "properties": {
          "approval": {
            "properties": {
              "approved": {
                "const": false
              },
              "date": {
                "const": null
              }
            }
          }
        }
      }
    }
  ]
}
~~~~~~

## contracts/job.schema.json

~~~~~~json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "job.schema.json",
  "title": "CAM Job",
  "type": "object",
  "additionalProperties": false,
  "properties": {
    "schema_version": {
      "const": "0.3.0"
    },
    "job_id": {
      "type": "string",
      "minLength": 1,
      "pattern": "\\S"
    },
    "intent": {
      "enum": [
        "illustrative",
        "execution_candidate"
      ]
    },
    "milestone": {
      "enum": [
        "milestone_1",
        "milestone_2"
      ]
    },
    "units": {
      "const": {
        "length": "mm",
        "rotational_speed": "rpm",
        "linear_feed": "mm/min",
        "cutting_speed": "m/min",
        "feed_per_tooth": "mm/tooth",
        "angle": "degrees"
      }
    },
    "mode": {
      "const": "milling"
    },
    "model": {
      "$ref": "#/$defs/model"
    },
    "setup": {
      "$ref": "#/$defs/setup"
    },
    "machine": {
      "$ref": "#/$defs/applicability"
    },
    "material": {
      "$ref": "#/$defs/applicability"
    },
    "tools": {
      "type": "array",
      "items": {
        "$ref": "#/$defs/tool"
      },
      "minItems": 1
    },
    "operations": {
      "type": "array",
      "items": {
        "$ref": "#/$defs/operation"
      },
      "minItems": 1
    },
    "safety": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "allow_post": {
          "const": false
        },
        "allow_machine_execution": {
          "const": false
        }
      },
      "required": [
        "allow_post",
        "allow_machine_execution"
      ]
    }
  },
  "required": [
    "schema_version",
    "job_id",
    "intent",
    "milestone",
    "units",
    "mode",
    "model",
    "setup",
    "machine",
    "material",
    "tools",
    "operations",
    "safety"
  ],
  "allOf": [
    {
      "if": {
        "properties": {
          "milestone": {
            "const": "milestone_1"
          }
        },
        "required": [
          "milestone"
        ]
      },
      "then": {
        "properties": {
          "operations": {
            "type": "array",
            "minItems": 1,
            "maxItems": 1,
            "prefixItems": [
              {
                "allOf": [
                  {
                    "$ref": "#/$defs/operation"
                  },
                  {
                    "properties": {
                      "strategy": {
                        "const": "face"
                      }
                    }
                  }
                ]
              }
            ],
            "items": false
          },
          "tools": {
            "maxItems": 1
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "milestone": {
            "const": "milestone_2"
          }
        },
        "required": [
          "milestone"
        ]
      },
      "then": {
        "properties": {
          "operations": {
            "type": "array",
            "minItems": 4,
            "maxItems": 4,
            "prefixItems": [
              {
                "allOf": [
                  {
                    "$ref": "#/$defs/operation"
                  },
                  {
                    "properties": {
                      "strategy": {
                        "const": "face"
                      }
                    }
                  }
                ]
              },
              {
                "allOf": [
                  {
                    "$ref": "#/$defs/operation"
                  },
                  {
                    "properties": {
                      "strategy": {
                        "const": "pocket"
                      }
                    }
                  }
                ]
              },
              {
                "allOf": [
                  {
                    "$ref": "#/$defs/operation"
                  },
                  {
                    "properties": {
                      "strategy": {
                        "const": "drill"
                      }
                    }
                  }
                ]
              },
              {
                "allOf": [
                  {
                    "$ref": "#/$defs/operation"
                  },
                  {
                    "properties": {
                      "strategy": {
                        "const": "contour"
                      }
                    }
                  }
                ]
              }
            ],
            "items": false
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "intent": {
            "const": "execution_candidate"
          }
        },
        "required": [
          "intent"
        ]
      },
      "then": {
        "properties": {
          "model": {
            "properties": {
              "fixture_sha256": {
                "type": "string",
                "pattern": "^[0-9a-f]{64}$"
              }
            }
          },
          "setup": {
            "properties": {
              "stock": {
                "properties": {
                  "placement": {
                    "properties": {
                      "min_corner_mm": {
                        "type": "array",
                        "items": {
                          "type": "number"
                        },
                        "minItems": 3,
                        "maxItems": 3
                      }
                    }
                  }
                }
              }
            }
          },
          "machine": {
            "properties": {
              "status": {
                "enum": [
                  "specified",
                  "not_applicable"
                ]
              }
            }
          },
          "material": {
            "properties": {
              "status": {
                "enum": [
                  "specified",
                  "not_applicable"
                ]
              }
            }
          },
          "tools": {
            "items": {
              "properties": {
                "holder": {
                  "properties": {
                    "status": {
                      "enum": [
                        "specified",
                        "not_applicable"
                      ]
                    }
                  }
                }
              }
            }
          },
          "operations": {
            "items": {
              "properties": {
                "parameter_source": {
                  "properties": {
                    "status": {
                      "const": "specified"
                    }
                  }
                }
              }
            }
          }
        }
      }
    }
  ],
  "$defs": {
    "evidence": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "path": {
          "type": "string",
          "minLength": 1,
          "pattern": "\\S"
        },
        "sha256": {
          "type": "string",
          "pattern": "^[0-9a-f]{64}$"
        }
      },
      "required": [
        "path",
        "sha256"
      ]
    },
    "applicability": {
      "oneOf": [
        {
          "type": "object",
          "additionalProperties": false,
          "properties": {
            "status": {
              "const": "specified"
            },
            "id": {
              "type": "string",
              "minLength": 1,
              "pattern": "\\S"
            }
          },
          "required": [
            "status",
            "id"
          ]
        },
        {
          "type": "object",
          "additionalProperties": false,
          "properties": {
            "status": {
              "const": "unknown"
            },
            "reason": {
              "type": "string",
              "minLength": 1,
              "pattern": "\\S"
            }
          },
          "required": [
            "status",
            "reason"
          ]
        },
        {
          "type": "object",
          "additionalProperties": false,
          "properties": {
            "status": {
              "const": "not_applicable"
            },
            "rule_id": {
              "type": "string",
              "minLength": 1,
              "pattern": "\\S"
            },
            "rationale": {
              "type": "string",
              "minLength": 1,
              "pattern": "\\S"
            },
            "approval_evidence": {
              "$ref": "#/$defs/evidence"
            }
          },
          "required": [
            "status",
            "rule_id",
            "rationale",
            "approval_evidence"
          ]
        }
      ]
    },
    "model": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "document_id": {
          "type": "string",
          "minLength": 1,
          "pattern": "\\S"
        },
        "document_revision": {
          "type": "string",
          "minLength": 1,
          "pattern": "\\S"
        },
        "fixture_sha256": {
          "anyOf": [
            {
              "type": "string",
              "pattern": "^[0-9a-f]{64}$"
            },
            {
              "type": "null"
            }
          ]
        },
        "body_name": {
          "type": "string",
          "minLength": 1,
          "pattern": "\\S"
        },
        "body_path": {
          "type": "string",
          "minLength": 1,
          "pattern": "\\S"
        }
      },
      "required": [
        "document_id",
        "document_revision",
        "fixture_sha256",
        "body_name",
        "body_path"
      ]
    },
    "setup": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "wcs": {
          "type": "object",
          "additionalProperties": false,
          "properties": {
            "orientation": {
              "const": "model"
            },
            "origin": {
              "const": "stock_top_center"
            }
          },
          "required": [
            "orientation",
            "origin"
          ]
        },
        "stock": {
          "type": "object",
          "additionalProperties": false,
          "properties": {
            "type": {
              "const": "fixed_box"
            },
            "x_mm": {
              "type": "number",
              "exclusiveMinimum": 0
            },
            "y_mm": {
              "type": "number",
              "exclusiveMinimum": 0
            },
            "z_mm": {
              "type": "number",
              "exclusiveMinimum": 0
            },
            "placement": {
              "type": "object",
              "additionalProperties": false,
              "properties": {
                "reference": {
                  "const": "model_origin"
                },
                "orientation": {
                  "const": "model_axes"
                },
                "min_corner_mm": {
                  "anyOf": [
                    {
                      "type": "array",
                      "items": {
                        "type": "number"
                      },
                      "minItems": 3,
                      "maxItems": 3
                    },
                    {
                      "type": "null"
                    }
                  ]
                }
              },
              "required": [
                "reference",
                "orientation",
                "min_corner_mm"
              ]
            }
          },
          "required": [
            "type",
            "x_mm",
            "y_mm",
            "z_mm",
            "placement"
          ]
        }
      },
      "required": [
        "wcs",
        "stock"
      ]
    },
    "tool": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "tool_ref": {
          "type": "string",
          "minLength": 1,
          "pattern": "\\S"
        },
        "tool_library_id": {
          "type": "string",
          "minLength": 1,
          "pattern": "\\S"
        },
        "tool_id": {
          "type": "string",
          "minLength": 1,
          "pattern": "\\S"
        },
        "holder": {
          "$ref": "#/$defs/applicability"
        }
      },
      "required": [
        "tool_ref",
        "tool_library_id",
        "tool_id",
        "holder"
      ]
    },
    "parameter_source": {
      "oneOf": [
        {
          "type": "object",
          "additionalProperties": false,
          "properties": {
            "status": {
              "const": "unknown"
            },
            "reason": {
              "type": "string",
              "minLength": 1,
              "pattern": "\\S"
            }
          },
          "required": [
            "status",
            "reason"
          ]
        },
        {
          "type": "object",
          "additionalProperties": false,
          "properties": {
            "status": {
              "const": "specified"
            },
            "kind": {
              "enum": [
                "template_snapshot",
                "explicit_parameter_snapshot"
              ]
            },
            "source": {
              "$ref": "#/$defs/evidence"
            }
          },
          "required": [
            "status",
            "kind",
            "source"
          ]
        }
      ]
    },
    "operation": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "id": {
          "type": "string",
          "minLength": 1,
          "pattern": "\\S"
        },
        "strategy": {
          "enum": [
            "face",
            "pocket",
            "drill",
            "contour"
          ]
        },
        "template_id": {
          "type": "string",
          "minLength": 1,
          "pattern": "\\S"
        },
        "template_revision": {
          "type": "string",
          "minLength": 1,
          "pattern": "\\S"
        },
        "tool_ref": {
          "type": "string",
          "minLength": 1,
          "pattern": "\\S"
        },
        "parameter_source": {
          "$ref": "#/$defs/parameter_source"
        }
      },
      "required": [
        "id",
        "strategy",
        "template_id",
        "template_revision",
        "tool_ref",
        "parameter_source"
      ]
    }
  }
}
~~~~~~

## contracts/plan.schema.json

~~~~~~json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "plan.schema.json",
  "title": "CAM Plan",
  "type": "object",
  "additionalProperties": false,
  "properties": {
    "schema_version": {
      "const": "0.3.0"
    },
    "plan_id": {
      "type": "string",
      "minLength": 1,
      "pattern": "\\S"
    },
    "job_id": {
      "type": "string",
      "minLength": 1,
      "pattern": "\\S"
    },
    "job_sha256": {
      "type": "string",
      "pattern": "^[0-9a-f]{64}$"
    },
    "job_intent": {
      "enum": [
        "illustrative",
        "execution_candidate"
      ]
    },
    "milestone": {
      "enum": [
        "milestone_1",
        "milestone_2"
      ]
    },
    "units": {
      "const": {
        "length": "mm",
        "rotational_speed": "rpm",
        "linear_feed": "mm/min",
        "cutting_speed": "m/min",
        "feed_per_tooth": "mm/tooth",
        "angle": "degrees"
      }
    },
    "status": {
      "enum": [
        "ready",
        "blocked"
      ]
    },
    "model": {
      "$ref": "#/$defs/model"
    },
    "setup": {
      "$ref": "#/$defs/setup"
    },
    "operations": {
      "type": "array",
      "items": {
        "$ref": "#/$defs/planned_operation"
      }
    },
    "preflight": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "status": {
          "enum": [
            "not_run",
            "blocked",
            "verified"
          ]
        },
        "checks": {
          "type": "object",
          "additionalProperties": false,
          "properties": {
            "fixture_body_identity": {
              "anyOf": [
                {
                  "$ref": "#/$defs/evidence"
                },
                {
                  "type": "null"
                }
              ]
            },
            "wcs_stock_placement": {
              "anyOf": [
                {
                  "$ref": "#/$defs/evidence"
                },
                {
                  "type": "null"
                }
              ]
            },
            "tool_holder_identity": {
              "anyOf": [
                {
                  "$ref": "#/$defs/evidence"
                },
                {
                  "type": "null"
                }
              ]
            },
            "machine_material_applicability": {
              "anyOf": [
                {
                  "$ref": "#/$defs/evidence"
                },
                {
                  "type": "null"
                }
              ]
            },
            "template_cutting_parameters": {
              "anyOf": [
                {
                  "$ref": "#/$defs/evidence"
                },
                {
                  "type": "null"
                }
              ]
            },
            "unit_conversion_compatibility": {
              "anyOf": [
                {
                  "$ref": "#/$defs/evidence"
                },
                {
                  "type": "null"
                }
              ]
            },
            "fusion_capabilities": {
              "anyOf": [
                {
                  "$ref": "#/$defs/evidence"
                },
                {
                  "type": "null"
                }
              ]
            },
            "controlled_document": {
              "anyOf": [
                {
                  "$ref": "#/$defs/evidence"
                },
                {
                  "type": "null"
                }
              ]
            }
          },
          "required": [
            "fixture_body_identity",
            "wcs_stock_placement",
            "tool_holder_identity",
            "machine_material_applicability",
            "template_cutting_parameters",
            "unit_conversion_compatibility",
            "fusion_capabilities",
            "controlled_document"
          ]
        },
        "implementation_handoff": {
          "anyOf": [
            {
              "$ref": "#/$defs/evidence"
            },
            {
              "type": "null"
            }
          ]
        },
        "milestone_1_acceptance": {
          "anyOf": [
            {
              "$ref": "#/$defs/evidence"
            },
            {
              "type": "null"
            }
          ]
        }
      },
      "required": [
        "status",
        "checks",
        "implementation_handoff",
        "milestone_1_acceptance"
      ]
    },
    "blocking_errors": {
      "type": "array",
      "items": {
        "$ref": "#/$defs/error"
      }
    },
    "execution_surface": {
      "anyOf": [
        {
          "const": "fusion_local_python"
        },
        {
          "type": "null"
        }
      ]
    }
  },
  "required": [
    "schema_version",
    "plan_id",
    "job_id",
    "job_sha256",
    "job_intent",
    "milestone",
    "units",
    "status",
    "model",
    "setup",
    "operations",
    "preflight",
    "blocking_errors",
    "execution_surface"
  ],
  "allOf": [
    {
      "if": {
        "properties": {
          "status": {
            "const": "ready"
          }
        },
        "required": [
          "status"
        ]
      },
      "then": {
        "properties": {
          "job_intent": {
            "const": "execution_candidate"
          },
          "model": {
            "properties": {
              "fixture_sha256": {
                "type": "string",
                "pattern": "^[0-9a-f]{64}$"
              }
            }
          },
          "setup": {
            "properties": {
              "stock": {
                "properties": {
                  "placement": {
                    "properties": {
                      "min_corner_mm": {
                        "type": "array",
                        "items": {
                          "type": "number"
                        },
                        "minItems": 3,
                        "maxItems": 3
                      }
                    }
                  }
                }
              }
            }
          },
          "blocking_errors": {
            "maxItems": 0
          },
          "operations": {
            "minItems": 1,
            "items": {
              "properties": {
                "parameter_source": {
                  "properties": {
                    "status": {
                      "const": "specified"
                    }
                  }
                }
              }
            }
          },
          "preflight": {
            "properties": {
              "status": {
                "const": "verified"
              },
              "checks": {
                "properties": {
                  "fixture_body_identity": {
                    "$ref": "#/$defs/evidence"
                  },
                  "wcs_stock_placement": {
                    "$ref": "#/$defs/evidence"
                  },
                  "tool_holder_identity": {
                    "$ref": "#/$defs/evidence"
                  },
                  "machine_material_applicability": {
                    "$ref": "#/$defs/evidence"
                  },
                  "template_cutting_parameters": {
                    "$ref": "#/$defs/evidence"
                  },
                  "unit_conversion_compatibility": {
                    "$ref": "#/$defs/evidence"
                  },
                  "fusion_capabilities": {
                    "$ref": "#/$defs/evidence"
                  },
                  "controlled_document": {
                    "$ref": "#/$defs/evidence"
                  }
                }
              },
              "implementation_handoff": {
                "$ref": "#/$defs/evidence"
              }
            }
          },
          "execution_surface": {
            "const": "fusion_local_python"
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "status": {
            "const": "blocked"
          }
        },
        "required": [
          "status"
        ]
      },
      "then": {
        "properties": {
          "blocking_errors": {
            "minItems": 1
          },
          "operations": {
            "maxItems": 0
          },
          "preflight": {
            "properties": {
              "status": {
                "enum": [
                  "not_run",
                  "blocked"
                ]
              }
            }
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "status": {
            "const": "ready"
          },
          "milestone": {
            "const": "milestone_1"
          }
        }
      },
      "then": {
        "properties": {
          "operations": {
            "type": "array",
            "minItems": 1,
            "maxItems": 1,
            "prefixItems": [
              {
                "allOf": [
                  {
                    "$ref": "#/$defs/planned_operation"
                  },
                  {
                    "properties": {
                      "strategy": {
                        "const": "face"
                      },
                      "sequence": {
                        "const": 1
                      }
                    }
                  }
                ]
              }
            ],
            "items": false
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "status": {
            "const": "ready"
          },
          "milestone": {
            "const": "milestone_2"
          }
        }
      },
      "then": {
        "properties": {
          "operations": {
            "type": "array",
            "minItems": 4,
            "maxItems": 4,
            "prefixItems": [
              {
                "allOf": [
                  {
                    "$ref": "#/$defs/planned_operation"
                  },
                  {
                    "properties": {
                      "strategy": {
                        "const": "face"
                      },
                      "sequence": {
                        "const": 1
                      }
                    }
                  }
                ]
              },
              {
                "allOf": [
                  {
                    "$ref": "#/$defs/planned_operation"
                  },
                  {
                    "properties": {
                      "strategy": {
                        "const": "pocket"
                      },
                      "sequence": {
                        "const": 2
                      }
                    }
                  }
                ]
              },
              {
                "allOf": [
                  {
                    "$ref": "#/$defs/planned_operation"
                  },
                  {
                    "properties": {
                      "strategy": {
                        "const": "drill"
                      },
                      "sequence": {
                        "const": 3
                      }
                    }
                  }
                ]
              },
              {
                "allOf": [
                  {
                    "$ref": "#/$defs/planned_operation"
                  },
                  {
                    "properties": {
                      "strategy": {
                        "const": "contour"
                      },
                      "sequence": {
                        "const": 4
                      }
                    }
                  }
                ]
              }
            ],
            "items": false
          },
          "preflight": {
            "properties": {
              "milestone_1_acceptance": {
                "$ref": "#/$defs/evidence"
              }
            }
          }
        }
      }
    }
  ],
  "$defs": {
    "evidence": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "path": {
          "type": "string",
          "minLength": 1,
          "pattern": "\\S"
        },
        "sha256": {
          "type": "string",
          "pattern": "^[0-9a-f]{64}$"
        }
      },
      "required": [
        "path",
        "sha256"
      ]
    },
    "model": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "document_id": {
          "type": "string",
          "minLength": 1,
          "pattern": "\\S"
        },
        "document_revision": {
          "type": "string",
          "minLength": 1,
          "pattern": "\\S"
        },
        "fixture_sha256": {
          "anyOf": [
            {
              "type": "string",
              "pattern": "^[0-9a-f]{64}$"
            },
            {
              "type": "null"
            }
          ]
        },
        "body_name": {
          "type": "string",
          "minLength": 1,
          "pattern": "\\S"
        },
        "body_path": {
          "type": "string",
          "minLength": 1,
          "pattern": "\\S"
        }
      },
      "required": [
        "document_id",
        "document_revision",
        "fixture_sha256",
        "body_name",
        "body_path"
      ]
    },
    "setup": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "wcs": {
          "type": "object",
          "additionalProperties": false,
          "properties": {
            "orientation": {
              "const": "model"
            },
            "origin": {
              "const": "stock_top_center"
            }
          },
          "required": [
            "orientation",
            "origin"
          ]
        },
        "stock": {
          "type": "object",
          "additionalProperties": false,
          "properties": {
            "type": {
              "const": "fixed_box"
            },
            "x_mm": {
              "type": "number",
              "exclusiveMinimum": 0
            },
            "y_mm": {
              "type": "number",
              "exclusiveMinimum": 0
            },
            "z_mm": {
              "type": "number",
              "exclusiveMinimum": 0
            },
            "placement": {
              "type": "object",
              "additionalProperties": false,
              "properties": {
                "reference": {
                  "const": "model_origin"
                },
                "orientation": {
                  "const": "model_axes"
                },
                "min_corner_mm": {
                  "anyOf": [
                    {
                      "type": "array",
                      "items": {
                        "type": "number"
                      },
                      "minItems": 3,
                      "maxItems": 3
                    },
                    {
                      "type": "null"
                    }
                  ]
                }
              },
              "required": [
                "reference",
                "orientation",
                "min_corner_mm"
              ]
            }
          },
          "required": [
            "type",
            "x_mm",
            "y_mm",
            "z_mm",
            "placement"
          ]
        }
      },
      "required": [
        "wcs",
        "stock"
      ]
    },
    "parameter_source": {
      "oneOf": [
        {
          "type": "object",
          "additionalProperties": false,
          "properties": {
            "status": {
              "const": "unknown"
            },
            "reason": {
              "type": "string",
              "minLength": 1,
              "pattern": "\\S"
            }
          },
          "required": [
            "status",
            "reason"
          ]
        },
        {
          "type": "object",
          "additionalProperties": false,
          "properties": {
            "status": {
              "const": "specified"
            },
            "kind": {
              "enum": [
                "template_snapshot",
                "explicit_parameter_snapshot"
              ]
            },
            "source": {
              "$ref": "#/$defs/evidence"
            }
          },
          "required": [
            "status",
            "kind",
            "source"
          ]
        }
      ]
    },
    "planned_operation": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "sequence": {
          "type": "integer",
          "minimum": 1
        },
        "id": {
          "type": "string",
          "minLength": 1,
          "pattern": "\\S"
        },
        "strategy": {
          "enum": [
            "face",
            "pocket",
            "drill",
            "contour"
          ]
        },
        "template_id": {
          "type": "string",
          "minLength": 1,
          "pattern": "\\S"
        },
        "template_revision": {
          "type": "string",
          "minLength": 1,
          "pattern": "\\S"
        },
        "tool_ref": {
          "type": "string",
          "minLength": 1,
          "pattern": "\\S"
        },
        "parameter_source": {
          "$ref": "#/$defs/parameter_source"
        }
      },
      "required": [
        "sequence",
        "id",
        "strategy",
        "template_id",
        "template_revision",
        "tool_ref",
        "parameter_source"
      ]
    },
    "error": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "code": {
          "type": "string",
          "minLength": 1,
          "pattern": "\\S"
        },
        "message": {
          "type": "string",
          "minLength": 1,
          "pattern": "\\S"
        },
        "field": {
          "type": "string",
          "minLength": 1,
          "pattern": "\\S"
        }
      },
      "required": [
        "code",
        "message"
      ]
    }
  }
}
~~~~~~

## contracts/result.schema.json

~~~~~~json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "result.schema.json",
  "title": "CAM Result",
  "type": "object",
  "additionalProperties": false,
  "properties": {
    "schema_version": {
      "const": "0.3.0"
    },
    "run_id": {
      "type": "string",
      "minLength": 1,
      "pattern": "\\S"
    },
    "job_id": {
      "type": "string",
      "minLength": 1,
      "pattern": "\\S"
    },
    "job_sha256": {
      "type": "string",
      "pattern": "^[0-9a-f]{64}$"
    },
    "plan_id": {
      "type": "string",
      "minLength": 1,
      "pattern": "\\S"
    },
    "plan_sha256": {
      "type": "string",
      "pattern": "^[0-9a-f]{64}$"
    },
    "milestone": {
      "enum": [
        "milestone_1",
        "milestone_2"
      ]
    },
    "units": {
      "const": {
        "length": "mm",
        "rotational_speed": "rpm",
        "linear_feed": "mm/min",
        "cutting_speed": "m/min",
        "feed_per_tooth": "mm/tooth",
        "angle": "degrees"
      }
    },
    "status": {
      "enum": [
        "awaiting_human_review",
        "passed",
        "failed",
        "blocked"
      ]
    },
    "environment": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "git_commit": {
          "anyOf": [
            {
              "type": "string",
              "pattern": "^(?:[0-9a-f]{40}|[0-9a-f]{64})$"
            },
            {
              "type": "null"
            }
          ]
        },
        "execution_surface": {
          "anyOf": [
            {
              "const": "fusion_local_python"
            },
            {
              "type": "null"
            }
          ]
        },
        "fusion_version": {
          "anyOf": [
            {
              "type": "string",
              "minLength": 1,
              "pattern": "\\S"
            },
            {
              "type": "null"
            }
          ]
        },
        "capability_evidence": {
          "anyOf": [
            {
              "$ref": "#/$defs/evidence"
            },
            {
              "type": "null"
            }
          ]
        }
      },
      "required": [
        "git_commit",
        "execution_surface",
        "fusion_version",
        "capability_evidence"
      ]
    },
    "cam": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "setup_count": {
          "type": "integer",
          "minimum": 0
        },
        "expected_operations": {
          "type": "integer",
          "minimum": 1
        },
        "generated_operations": {
          "type": "integer",
          "minimum": 0
        },
        "observed_operations": {
          "type": "array",
          "items": {
            "$ref": "#/$defs/planned_operation"
          }
        },
        "setup_evidence": {
          "anyOf": [
            {
              "$ref": "#/$defs/evidence"
            },
            {
              "type": "null"
            }
          ]
        },
        "toolpath_evidence": {
          "anyOf": [
            {
              "$ref": "#/$defs/evidence"
            },
            {
              "type": "null"
            }
          ]
        },
        "toolpath_generation_completed": {
          "type": "boolean"
        },
        "toolpath_valid": {
          "type": "boolean"
        },
        "errors": {
          "type": "array",
          "items": {
            "$ref": "#/$defs/error"
          }
        },
        "warnings": {
          "type": "array",
          "items": {
            "$ref": "#/$defs/error"
          }
        }
      },
      "required": [
        "setup_count",
        "expected_operations",
        "generated_operations",
        "observed_operations",
        "setup_evidence",
        "toolpath_evidence",
        "toolpath_generation_completed",
        "toolpath_valid",
        "errors",
        "warnings"
      ]
    },
    "safety": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "post_processed": {
          "const": false
        },
        "machine_executed": {
          "const": false
        }
      },
      "required": [
        "post_processed",
        "machine_executed"
      ]
    },
    "human_review": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "reviewer": {
          "anyOf": [
            {
              "type": "string",
              "minLength": 1,
              "pattern": "\\S"
            },
            {
              "type": "null"
            }
          ]
        },
        "status": {
          "enum": [
            "pending",
            "approved",
            "rejected"
          ]
        },
        "date": {
          "anyOf": [
            {
              "type": "string",
              "format": "date"
            },
            {
              "type": "null"
            }
          ]
        },
        "notes": {
          "type": "string"
        },
        "simulation_evidence": {
          "anyOf": [
            {
              "$ref": "#/$defs/evidence"
            },
            {
              "type": "null"
            }
          ]
        }
      },
      "required": [
        "reviewer",
        "status",
        "date",
        "notes",
        "simulation_evidence"
      ],
      "allOf": [
        {
          "if": {
            "properties": {
              "status": {
                "const": "pending"
              }
            },
            "required": [
              "status"
            ]
          },
          "then": {
            "properties": {
              "reviewer": {
                "const": null
              },
              "date": {
                "const": null
              },
              "simulation_evidence": {
                "const": null
              }
            }
          }
        },
        {
          "if": {
            "properties": {
              "status": {
                "enum": [
                  "approved",
                  "rejected"
                ]
              }
            }
          },
          "then": {
            "properties": {
              "reviewer": {
                "const": "Enrique"
              },
              "date": {
                "type": "string",
                "format": "date"
              },
              "notes": {
                "type": "string",
                "minLength": 1,
                "pattern": "\\S"
              },
              "simulation_evidence": {
                "$ref": "#/$defs/evidence"
              }
            }
          }
        }
      ]
    },
    "fixture_sha256": {
      "anyOf": [
        {
          "type": "string",
          "pattern": "^[0-9a-f]{64}$"
        },
        {
          "type": "null"
        }
      ]
    }
  },
  "required": [
    "schema_version",
    "run_id",
    "job_id",
    "job_sha256",
    "plan_id",
    "plan_sha256",
    "milestone",
    "units",
    "status",
    "environment",
    "cam",
    "safety",
    "human_review",
    "fixture_sha256"
  ],
  "allOf": [
    {
      "if": {
        "properties": {
          "status": {
            "enum": [
              "awaiting_human_review",
              "passed"
            ]
          }
        }
      },
      "then": {
        "properties": {
          "environment": {
            "properties": {
              "git_commit": {
                "type": "string",
                "pattern": "^(?:[0-9a-f]{40}|[0-9a-f]{64})$"
              },
              "execution_surface": {
                "const": "fusion_local_python"
              },
              "fusion_version": {
                "type": "string",
                "minLength": 1,
                "pattern": "\\S"
              },
              "capability_evidence": {
                "$ref": "#/$defs/evidence"
              }
            }
          },
          "cam": {
            "properties": {
              "setup_count": {
                "const": 1
              },
              "toolpath_generation_completed": {
                "const": true
              },
              "toolpath_valid": {
                "const": true
              },
              "errors": {
                "maxItems": 0
              },
              "setup_evidence": {
                "$ref": "#/$defs/evidence"
              },
              "toolpath_evidence": {
                "$ref": "#/$defs/evidence"
              }
            }
          },
          "fixture_sha256": {
            "type": "string",
            "pattern": "^[0-9a-f]{64}$"
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "status": {
            "const": "passed"
          }
        },
        "required": [
          "status"
        ]
      },
      "then": {
        "properties": {
          "human_review": {
            "properties": {
              "status": {
                "const": "approved"
              }
            }
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "status": {
            "const": "awaiting_human_review"
          }
        },
        "required": [
          "status"
        ]
      },
      "then": {
        "properties": {
          "human_review": {
            "properties": {
              "status": {
                "const": "pending"
              }
            }
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "status": {
            "const": "blocked"
          }
        },
        "required": [
          "status"
        ]
      },
      "then": {
        "properties": {
          "cam": {
            "properties": {
              "setup_count": {
                "const": 0
              },
              "generated_operations": {
                "const": 0
              },
              "observed_operations": {
                "maxItems": 0
              },
              "setup_evidence": {
                "const": null
              },
              "toolpath_evidence": {
                "const": null
              },
              "toolpath_generation_completed": {
                "const": false
              },
              "toolpath_valid": {
                "const": false
              },
              "errors": {
                "minItems": 1
              }
            }
          },
          "human_review": {
            "properties": {
              "status": {
                "const": "pending"
              }
            }
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "status": {
            "const": "failed"
          }
        },
        "required": [
          "status"
        ]
      },
      "then": {
        "properties": {
          "cam": {
            "properties": {
              "errors": {
                "minItems": 1
              }
            }
          },
          "human_review": {
            "properties": {
              "status": {
                "enum": [
                  "pending",
                  "rejected"
                ]
              }
            }
          },
          "environment": {
            "properties": {
              "git_commit": {
                "type": "string",
                "pattern": "^(?:[0-9a-f]{40}|[0-9a-f]{64})$"
              },
              "execution_surface": {
                "const": "fusion_local_python"
              },
              "fusion_version": {
                "type": "string",
                "minLength": 1,
                "pattern": "\\S"
              },
              "capability_evidence": {
                "$ref": "#/$defs/evidence"
              }
            }
          },
          "fixture_sha256": {
            "type": "string",
            "pattern": "^[0-9a-f]{64}$"
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "milestone": {
            "const": "milestone_1"
          }
        },
        "required": [
          "milestone"
        ]
      },
      "then": {
        "properties": {
          "cam": {
            "properties": {
              "expected_operations": {
                "const": 1
              }
            }
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "milestone": {
            "const": "milestone_1"
          },
          "status": {
            "enum": [
              "awaiting_human_review",
              "passed"
            ]
          }
        }
      },
      "then": {
        "properties": {
          "cam": {
            "properties": {
              "generated_operations": {
                "const": 1
              },
              "observed_operations": {
                "type": "array",
                "minItems": 1,
                "maxItems": 1,
                "prefixItems": [
                  {
                    "allOf": [
                      {
                        "$ref": "#/$defs/planned_operation"
                      },
                      {
                        "properties": {
                          "strategy": {
                            "const": "face"
                          },
                          "sequence": {
                            "const": 1
                          }
                        }
                      }
                    ]
                  }
                ],
                "items": false
              }
            }
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "milestone": {
            "const": "milestone_2"
          }
        },
        "required": [
          "milestone"
        ]
      },
      "then": {
        "properties": {
          "cam": {
            "properties": {
              "expected_operations": {
                "const": 4
              }
            }
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "milestone": {
            "const": "milestone_2"
          },
          "status": {
            "enum": [
              "awaiting_human_review",
              "passed"
            ]
          }
        }
      },
      "then": {
        "properties": {
          "cam": {
            "properties": {
              "generated_operations": {
                "const": 4
              },
              "observed_operations": {
                "type": "array",
                "minItems": 4,
                "maxItems": 4,
                "prefixItems": [
                  {
                    "allOf": [
                      {
                        "$ref": "#/$defs/planned_operation"
                      },
                      {
                        "properties": {
                          "strategy": {
                            "const": "face"
                          },
                          "sequence": {
                            "const": 1
                          }
                        }
                      }
                    ]
                  },
                  {
                    "allOf": [
                      {
                        "$ref": "#/$defs/planned_operation"
                      },
                      {
                        "properties": {
                          "strategy": {
                            "const": "pocket"
                          },
                          "sequence": {
                            "const": 2
                          }
                        }
                      }
                    ]
                  },
                  {
                    "allOf": [
                      {
                        "$ref": "#/$defs/planned_operation"
                      },
                      {
                        "properties": {
                          "strategy": {
                            "const": "drill"
                          },
                          "sequence": {
                            "const": 3
                          }
                        }
                      }
                    ]
                  },
                  {
                    "allOf": [
                      {
                        "$ref": "#/$defs/planned_operation"
                      },
                      {
                        "properties": {
                          "strategy": {
                            "const": "contour"
                          },
                          "sequence": {
                            "const": 4
                          }
                        }
                      }
                    ]
                  }
                ],
                "items": false
              }
            }
          }
        }
      }
    }
  ],
  "$defs": {
    "evidence": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "path": {
          "type": "string",
          "minLength": 1,
          "pattern": "\\S"
        },
        "sha256": {
          "type": "string",
          "pattern": "^[0-9a-f]{64}$"
        }
      },
      "required": [
        "path",
        "sha256"
      ]
    },
    "parameter_source": {
      "oneOf": [
        {
          "type": "object",
          "additionalProperties": false,
          "properties": {
            "status": {
              "const": "unknown"
            },
            "reason": {
              "type": "string",
              "minLength": 1,
              "pattern": "\\S"
            }
          },
          "required": [
            "status",
            "reason"
          ]
        },
        {
          "type": "object",
          "additionalProperties": false,
          "properties": {
            "status": {
              "const": "specified"
            },
            "kind": {
              "enum": [
                "template_snapshot",
                "explicit_parameter_snapshot"
              ]
            },
            "source": {
              "$ref": "#/$defs/evidence"
            }
          },
          "required": [
            "status",
            "kind",
            "source"
          ]
        }
      ]
    },
    "planned_operation": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "sequence": {
          "type": "integer",
          "minimum": 1
        },
        "id": {
          "type": "string",
          "minLength": 1,
          "pattern": "\\S"
        },
        "strategy": {
          "enum": [
            "face",
            "pocket",
            "drill",
            "contour"
          ]
        },
        "template_id": {
          "type": "string",
          "minLength": 1,
          "pattern": "\\S"
        },
        "template_revision": {
          "type": "string",
          "minLength": 1,
          "pattern": "\\S"
        },
        "tool_ref": {
          "type": "string",
          "minLength": 1,
          "pattern": "\\S"
        },
        "parameter_source": {
          "$ref": "#/$defs/parameter_source"
        }
      },
      "required": [
        "sequence",
        "id",
        "strategy",
        "template_id",
        "template_revision",
        "tool_ref",
        "parameter_source"
      ]
    },
    "error": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "code": {
          "type": "string",
          "minLength": 1,
          "pattern": "\\S"
        },
        "message": {
          "type": "string",
          "minLength": 1,
          "pattern": "\\S"
        },
        "field": {
          "type": "string",
          "minLength": 1,
          "pattern": "\\S"
        }
      },
      "required": [
        "code",
        "message"
      ]
    }
  }
}
~~~~~~

## docs/BENCHMARK_FIXTURE.md

~~~~~~markdown
# Benchmark Fixture Specification

## Purpose

Provide one deterministic part that supports progressive validation without requiring general feature recognition.

## Geometry

Use a simple prismatic part with:

- one planar top face,
- one rectangular pocket,
- two through holes,
- one external contour. Avoid threads, freeform 3D surfaces, multi-body geometry, probing, 3+2 and turning features. Exact dimensions are intentionally not invented by this pack. Enrique should choose practical dimensions and save the CAD file as a versioned fixture.

## Manual reference

Create a manually verified Manufacturing setup in Fusion using explicitly selected:

- target body,
- fixed stock definition, size and explicit placement relative to model origin,
- WCS orientation and origin,
- explicit machine identity and applicable limits; Fusion machine association only if required by the verified reference, not an implicit default,
- material identity and approved parameter/cutting-data provenance,
- tool library/tool identity,
- facing template/operation. After milestone one acceptance and before coding milestone two, manually extend and review the reference on the same versioned fixture to:
1. Face
2. Pocket
3. Drill
4. Contour

## Frozen evidence

For every benchmark revision record:

- CAD fixture hash/version, document and unique body/occurrence identity,
- Fusion version,
- stock dimensions/mode,
- WCS definition,
- tool IDs and holders,
- template IDs/revisions and approved versioned template or explicit parameter snapshots,
- expected operation count/order,
- screenshots or parameter dumps,
- Enrique's review notes.

## Milestone-one acceptance

Only one new setup and one facing operation are automated. No CAM mutation is authorized for illustrative fixtures. The reference must be manually known-good before coding begins. No cutting parameters are supplied by this document.
~~~~~~

## docs/CONTRACTS.md

~~~~~~markdown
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
~~~~~~

## docs/INSTALLATION_RUNBOOK.md

~~~~~~markdown
# Installation Runbook

## Install the pack

1. Clone or open `Quique64-API/API_test`.
2. Record current branch and exact commit.
3. Copy this revised pack into the repository root, preserving directory paths. Inspect existing paths before overwriting; retain the original initialization ZIP and v0.2.0 separately as rollback/reference. ADR-0001, ADR-0002 and ADR-0003 are all accepted. Contract 0.3.0 is a breaking revision: do not auto-convert old jobs/plans/results/handoffs, recalculate links and obtain actual approval/preflight under the new version.
4. Do not move, rename or delete existing legacy files.
5. Review `git status` and confirm only initialization-pack files are new.
6. Commit the pack on a branch approved by Enrique. The proposed name `develop/cam-v2` is not created automatically.

## Validate contracts

From an environment with Python and `jsonschema` installed:

```bash
python scripts/validate_contract_examples.py
python -m unittest discover -s tests -v
```

The helper is included; a standalone Draft 2020-12 schema validator alone does not exercise the fingerprint, approval and execution-surface checks.

## Activate project workflow

1. Review the three accepted ADRs and their safety boundaries.
2. Paste the matching prompt from prompts/ into each specialized chat when that chat is created.
3. Keep 00 — Project Orchestrator as the decision/backlog chat.
4. Use 07 — Development Workspace for implementation.
5. Save research outputs as versioned handoffs before coding consumes them.

## Before first CAM write

- JSON examples and pure cross-contract regression checks validate; a passing structural check does not authorize execution.
- Benchmark manual reference exists.
- MCP/Fusion capability spike is recorded.
- Explicit model, stock placement/WCS, tool/holder, material/machine and approved parameter snapshot inputs are available and verified in read-only preflight.
- Milestone-one implementation handoff is approved and linked to the ready plan. All three accepted ADR IDs must be linked, and plan, handoff and actual CAM adapter must select `fusion_local_python`. Run the pure rejection gate and actual read-only preflight; block mutation if any evidence is stale or missing. No fallback.
~~~~~~

## docs/LEGACY_INVENTORY.md

~~~~~~markdown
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
~~~~~~

## docs/REVISION_0.2.0.md

~~~~~~markdown
# Revision 0.2.0 — decision implementation

Date: 2026-12-17

Approved by Enrique: ADR-0001 and ADR-0003 with amendments. ADR-0002 remains proposed and is byte-identical to the uploaded baseline. This is a revised archive, not an installed Git revision.

## Changed files

- `AGENTS.md`
- `ARCHITECTURE.md`
- `EXTRACTION_NOTES.md`
- `PROJECT_CHARTER.md`
- `PROJECT_STATUS.md`
- `REQUIREMENTS.md`
- `ROADMAP.md`
- `SAFETY.md`
- `VALIDATION_RESULTS.json`
- `contracts/handoff.schema.json`
- `contracts/job.schema.json`
- `contracts/plan.schema.json`
- `contracts/result.schema.json`
- `docs/BENCHMARK_FIXTURE.md`
- `docs/INSTALLATION_RUNBOOK.md`
- `docs/SPRINT_0_BACKLOG.md`
- `docs/VALIDATION.md`
- `docs/decisions/ADR-0001-v1-scope.md`
- `docs/decisions/ADR-0003-units-and-fail-closed.md`
- `examples/handoff.example.json`
- `examples/job.example.json`
- `examples/plan.example.json`
- `examples/result.example.json`
- `scripts/validate_contract_examples.py`
- `ORCHESTRATION_PACK.md`
- `MANIFEST.json`

## Added files

- `docs/CONTRACTS.md`
- `scripts/contract_checks.py`
- `tests/test_contracts.py`
- `docs/REVISION_0.2.0.md`

## Validation and limitations

- All four v0.2.0 schemas and examples passed; linked illustrative bundle is blocked.
- 19 pure regression test methods passed (including parameterized positive/negative subtests).
- Fusion, MCP, unit conversions, CAD fixture, real evidence verification, CAM generation, simulation and Git installation were not run.
- Production preflight and approved applicability rules remain unimplemented; no CAM execution is authorized by this archive.
- Breaking contract changes: explicit intent, milestone and units, tools and applicability declarations, fixed stock placement and fixture fingerprint, parameter provenance, preflight evidence and milestone gates, linked JSON fingerprints, structured errors, and recorded human-review evidence.
- Baseline archive is preserved; revised archive must be installed and committed separately through approved development workflow.
~~~~~~

## docs/REVISION_0.3.0.md

~~~~~~markdown
# Revision 0.3.0 — ADR-0002 decision implementation

Date: 2026-12-17

Enrique explicitly approved ADR-0002 with the proposed amendments and requested this revision. All three foundation ADRs are accepted. Source: Fusion_360_CAM_Initialization_Pack_v0.2.0.zip (SHA-256 81258c9a1dc8dc4fc6288c76adc1922db2c3cea1abf0ce9acdaf611e14484ea4). Preserve the earlier archives and historical decisions unchanged. This is a revised initialization archive, not an installed Git revision.

## Changes and compatibility

- Record accepted ADR-0002 and historical pre-approval evidence. Align architecture, charter, requirements, safety, backlog, runbooks, research/development prompts and contract guidance.
- Sole CAM surface: local Fusion Python; MCP experimental research only, no V1 CAM mutation/paths; Compute excluded, Data MCP non-execution.
- All contracts bump to 0.3.0 because required fields and allowed values change. Job remains transport-independent. Ready plan and implementation handoff require `execution_surface: fusion_local_python`; handoffs require ADR-0001, ADR-0002, ADR-0003. Research handoffs must declare null for CAM execution surface. Attempted CAM result environments restrict execution_surface to local Python; blocked results allow null or matching local Python. Rejected alternatives are recorded in errors, not valid CAM surface values.
- Recompute example canonical job/plan fingerprints; examples still blocked. No new machining inputs.
- Extend pure bundle and candidate pre-dispatch rejection checks; no actual dispatcher or Autodesk adapter is implemented. Zero errors cannot authorize writes.
- Do not automatically migrate old 0.2.0 job, plan, result or handoff documents. Review/revalidate against 0.3.0; recompute linked fingerprints and obtain real approval and actual preflight for new execution. Historical 0.2.0 run evidence is not upgraded by editing a version string.

## Changed files

- `AGENTS.md`
- `ARCHITECTURE.md`
- `EXTRACTION_NOTES.md`
- `MANIFEST.json`
- `ORCHESTRATION_PACK.md`
- `PROJECT_CHARTER.md`
- `PROJECT_INSTRUCTIONS.md`
- `PROJECT_STATUS.md`
- `REQUIREMENTS.md`
- `ROADMAP.md`
- `SAFETY.md`
- `VALIDATION_RESULTS.json`
- `contracts/handoff.schema.json`
- `contracts/job.schema.json`
- `contracts/plan.schema.json`
- `contracts/result.schema.json`
- `docs/CONTRACTS.md`
- `docs/INSTALLATION_RUNBOOK.md`
- `docs/SPRINT_0_BACKLOG.md`
- `docs/VALIDATION.md`
- `docs/decisions/ADR-0002-execution-surfaces.md`
- `docs/runbooks/FUSION_MCP_CAPABILITY_SPIKE.md`
- `examples/handoff.example.json`
- `examples/job.example.json`
- `examples/plan.example.json`
- `examples/result.example.json`
- `prompts/02_AUTODESK_MCP_RESEARCH.md`
- `prompts/07_DEVELOPMENT_WORKSPACE.md`
- `scripts/contract_checks.py`
- `tests/test_contracts.py`

## Added files

- `docs/REVISION_0.3.0.md`
- `research/ADR-0002_PRE_APPROVAL_REVIEW.md`

## Validation

- All four Draft 2020-12 schemas and illustrative examples passed; linked illustrative bundle remains blocked.
- 28 pure regression test methods passed (19 baseline + 9 new, with additional parameterized negative subtests). The suite tests required ADR references, ready plan and handoff surface binding, attempted result surface, research handoff separation, blocked-result limits, requested runtime matching, capability evidence match, milestone-2 prior acceptance and old-version rejection.
- Run commands: python scripts/validate_contract_examples.py; python -m unittest discover -s tests -v.
- Actual captured output: VALIDATION_RESULTS.json. Structural/pure validation is not permission to mutate CAM.

## Remaining blockers and next step

FND-003 decision accepted; installation, exact Git baseline and commit remain pending. FND-009 blocked pending separately approved research handoff, actual local desktop/endpoint and disposable fixture. No real Fusion, MCP, CAM, conversion, machine or simulation test was performed. Real adapter and evidence-content/freshness verification remain unimplemented. The benchmark and its required engineering inputs are not yet approved. No legacy files or repository changed.

Proceed via the Development Workspace to FND-001/FND-006 on an explicitly approved branch, repeat validation from the installed revision, then close the separately approved FND-009 spike and benchmark/preflight dependencies before milestone-one code or execution.
~~~~~~

## docs/SPRINT_0_BACKLOG.md

~~~~~~markdown
# Sprint 0 Backlog

| ID | Work item | Depends on | Acceptance criteria |
|---|---|---|---|
| FND-001 | Install initialization pack | none | Files exist at planned paths; legacy untouched |
| FND-002 | Review ADR-0001 scope | FND-001 | **Decision accepted 2026-12-17**; install/commit pending |
| FND-003 | Review ADR-0002 execution surfaces | FND-001 | **Decision accepted 2026-12-17**; install/commit pending |
| FND-004 | Review ADR-0003 units/fail-closed | FND-001 | **Decision accepted 2026-12-17**; install/commit pending |
| FND-005 | Validate JSON Schemas/examples + pure regression checks | FND-001 | v0.3.0 ZIP checks passed; re-run after installation |
| FND-006 | Capture repository baseline | FND-001 | Current branch and exact commit recorded |
| FND-007 | Preserve legacy inventory | FND-006 | Inventory reviewed; no legacy deletions/moves |
| FND-008 | Create benchmark CAD/CAM reference | FND-002 | Manual setup + facing reference reviewed by Enrique |
| FND-009 | Run Fusion/MCP capability spike | FND-001,FND-003,FND-006 | **BLOCKED**: approved research handoff + local workstation; environment/version/capability evidence stored, at least one actual read-only observation |
| FND-010 | Define explicit fixture, stock/WCS, tool/holder, material/machine and parameter inputs | FND-008 | No unknown safety-critical fields; approved provenance and verified placement |
| FND-011 | Scaffold pure domain package and tests | FND-002,FND-003,FND-004,FND-005 | Unit tests run without Fusion; extend Sprint-0 reference contract checks |
| FND-012 | Scaffold local Fusion adapter read-only health/inspection | FND-009,FND-011 | Structured snapshot generated manually |
| FND-013 | Prepare milestone-one implementation handoff | FND-008..FND-012 | Approved handoff has exact acceptance criteria |

## Sprint exit

Sprint 0 ends when the schemas are validated, ADR decisions are recorded, benchmark reference exists, capability spike evidence exists, and a milestone-one coding handoff is approved.
~~~~~~

## docs/VALIDATION.md

~~~~~~markdown
# Validation Instructions

## Automated Sprint-0 checks

Run from the pack root with Python and jsonschema installed:

```bash
python scripts/validate_contract_examples.py
python -m unittest discover -s tests -v
```

All four v0.3.0 schemas and illustrative examples must validate (job, plan, result, handoff). Examples are blocked, not proof of Fusion execution. The pure contract suite uses synthetic positive and negative fixtures to verify milestone count/order, required canonical units, explicit inputs, safety flags, ready/blocked consistency, reference uniqueness, fingerprints and all three ADR references, execution-surface gates (plan, handoff, attempted result and candidate dispatch), research/implementation separation, version rejection, approval/milestone gates, result counts, toolpath assertions and manual-review state. The actual run summary is in VALIDATION_RESULTS.json.

Pure checks are infrastructure, not runtime approval. No actual Fusion, MCP, unit-conversion, CAM, machine, simulation or repository behaviour is exercised. Fixture and cutting data remain unresolved.

## Further unit/domain validation (planned)

- Verified unit conversions and parameter-type compatibility at adapter boundaries.
- Input snapshot provenance and applicable engineering constraints.
- Approved applicability rules (none currently accepted).
- Actual evidence file/hash/content and freshness checks; deterministic planning.
- Approved cutting physics arithmetic after source data exists.

## Fusion read-only preflight and integration (planned/manual)

- Approve exact implementation handoff with all three ADR IDs and matching `fusion_local_python` plan/runtime under ADR-0002. Run candidate_dispatch_errors as a pure rejection check, not permission to dispatch. No production dispatcher exists in this pack.
- Separately approve and document real desktop MCP discovery per FND-009. No CAM write or arbitrary code; optional reversible non-CAM test only with separate explicit confirmation.
- Direct local Python health/version/capability evidence and exact Git commit; controlled benchmark document/version/body.
- Resolve stock placement and WCS; tool/holder, material/machine, required parameters/template revision and validated conversions.
- Only after ready plan and current verified evidence: one setup and exact operation count/order per milestone.
- Wait for toolpath generation, validate identity/status, capture parameter and toolpath artifacts and errors/warnings.

## Human validation (required, not run)

Enrique reviews reference and generated configuration, stock/WCS, tool/holder, geometry/heights/linking, simulation including remaining stock and collision/gouges where supported, and warnings. Record dated explicit approval in result.json with simulation evidence. A generated toolpath is not sufficient and cannot authorize postprocessing/machine execution. Rejected review cannot pass. Milestone 2 requires accepted M1 on the same fixture and its own approved implementation handoff.

## Evidence language

- PROPOSED: not run.
- OBSERVED: seen in an environment but not asserted as a passing requirement.
- PASSED: acceptance test satisfied with evidence.
- FAILED: acceptance test run and failed.
- BLOCKED: test could not run due to unmet prerequisite.
~~~~~~

## docs/decisions/ADR-0001-v1-scope.md

~~~~~~markdown
# ADR-0001 — Initial CAM Scope

- Status: Accepted
- Owner: Enrique
- Date: 2026-12-17
- Approval date: 2026-12-17

## Context

The legacy prototype combines geometry recognition, user prompts, tool selection, feeds/speeds and CAM generation. Rebuilding all capabilities simultaneously would make failures difficult to localize.

## Decision

V1 is limited to fixed-benchmark three-axis milling. Milestone one creates exactly one new setup and one facing operation against an explicitly identified, controlled benchmark document. Milestone two uses the same versioned benchmark and expands to exactly one setup and four ordered operations: Face → Pocket → Drill → Contour. Milestone two is not eligible for implementation/execution until milestone one is accepted and an appropriate implementation handoff is approved. The nominal pocket strategy is pocket; alternatives require an approved scope change rather than an implicit substitution.

The benchmark is a single prismatic body with a planar top face, rectangular pocket, two through holes and external contour. Enrique selects and versions the actual geometry and manually verifies reference CAM before coding each milestone. No fixture dimensions or cutting data are authorized by this ADR. Use explicit model, setup, tool, operation and parameter inputs, including a verified template or explicit parameter snapshot. The program does not select machining strategies or tooling autonomously for these milestones.

Feature recognition may be researched in parallel; it is not a dependency for milestone one and must not authorize machining decisions. Preserve legacy files unchanged until approved migration; reusable logic may be extracted only through approved changes. Keep read-only inspection and preflight separate from mutation; use a controlled fixture to protect unrelated CAM objects.

V1 excludes turning, postprocessing, NC generation, machine execution/controller connection, generic arbitrary-part automation, multi-body planning, probing, 3+2/five-axis work and Fusion Compute execution. ADR-0002 remains a separate execution-surface decision.

## Acceptance gates

Validate the versioned job and dry-run plan, resolve the explicit fixture/stock/WCS/tool/template identities, verify required parameters and compatibility, record approved implementation handoff and capability evidence, then create only the requested CAM objects. Wait for toolpath generation and validate the result. A successful API call or generated path is insufficient for milestone acceptance: Enrique must review the reference, generated setup, operations and simulation, and approve with recorded evidence. Postprocessing and machine execution must remain false.

## Consequences

Contracts, adapters, deterministic execution and evidence handling are proven before generalizing. Future feature recognition, strategy selection and machining physics remain long-term goals, not authorized V1 automation.

## Approval

- Enrique approved: true
- Approval date: 2026-12-17
- Basis: Explicit project-chat approval of ADR-0001 with the proposed amendments.
~~~~~~

## docs/decisions/ADR-0002-execution-surfaces.md

~~~~~~markdown
# ADR-0002 — Execution Surfaces

- Status: Accepted
- Owner: Enrique
- Date: 2026-12-17
- Approval date: 2026-12-17

## Context

The project can potentially use the local Fusion Python API, desktop Fusion MCP and Fusion Compute. Changing architecture and execution backend simultaneously would make debugging ambiguous. Autodesk documentation describes native CAM APIs, dynamic desktop MCP discovery and cloud Compute CAM capabilities, but no such capabilities have been observed on Enrique's installed Fusion version.

The documented evidence, limitations, and recommendation before approval are preserved in research/ADR-0002_PRE_APPROVAL_REVIEW.md.

## Decision

Use the in-process local Fusion Python API (`fusion_local_python`) as the sole authorized V1 CAM execution surface. Host the Autodesk calls in a controlled Fusion script/add-in; the pure domain/planner and validation code use ordinary Python without Autodesk imports. The adapter resolves the explicit document, verified inputs, Fusion API version/capabilities and Autodesk-specific unit conversions. No silent fallback to any other backend.

Local desktop Fusion MCP remains experimental. Under a separately approved capability-spike handoff (FND-009), discover the installed tool manifest and perform clearly read-only inspection of a disposable fixture. Only a separately explicitly confirmed, reversible non-CAM test on that fixture may exercise a write. Record the exact capability name and schema of any exposed controlled-code capability without invoking arbitrary code. Do not create/modify CAM or generate toolpaths through MCP in V1; promoting MCP to an execution backend requires a separate accepted architectural change and equivalent demonstrated acceptance gates. A successful discovery or documented capability is not execution authority.

Fusion Compute is excluded from V1 under ADR-0001, including CAM execution via Compute MCP. Reconsider only after the local pipeline meets its acceptance criteria and a subsequent scope/architecture decision explicitly permits it. Fusion Data MCP is a cloud data-management surface, not a CAM execution backend.

The domain job remains transport-independent. A ready execution plan and its approved implementation handoff both bind to `fusion_local_python`; every implementation handoff references ADR-0001, ADR-0002 and ADR-0003. Attempted CAM results record the actual matching execution surface and capability evidence. A blocked plan/result can record no surface or the selected local Python surface, but cannot claim unauthorized execution. MCP research uses separate evidence artifacts and research handoffs, never accepted V1 CAM results. Reject unsupported, unknown or mismatched requested surfaces, missing approval and incomplete compatibility evidence before dispatch.

## Acceptance gates and consequences

- Keep transport-specific calls and conversions behind adapters; keep read-only inspection separate from mutation.
- Apply ADR-0001 scope and all ADR-0003 fail-closed gates, including exact linked handoff/fixture/inputs, verified capabilities and actual read-only preflight. The contract checks are necessary but not sufficient; no dispatch based solely on schema or synthetic tests.
- Use the same versioned benchmark, exact operation order, asynchronous completion checks and recorded manual simulation approval.
- No postprocessing, NC generation, controller connection or machine execution. A backend decision is not a machining or milestone implementation approval.
- FND-003 records this decision; FND-009 is a separate evidence task and remains blocked pending actual local Fusion access, Git revision, disposable fixture and approved research handoff. No production implementation or runtime test is implied.

## Approval

- Enrique approved: true
- Approval date: 2026-12-17
- Basis: Explicit project-chat approval of ADR-0002 with the proposed amendments, including request to revise the initialization pack and rerun validation.
~~~~~~

## docs/decisions/ADR-0003-units-and-fail-closed.md

~~~~~~markdown
# ADR-0003 — Explicit Units and Fail-Closed Inputs

- Status: Accepted
- Owner: Enrique
- Date: 2026-12-17
- Approval date: 2026-12-17

## Context

Legacy code contains implicit assumptions and heuristic fallbacks. CAM APIs also contain unit and parameter-type details that must not leak unpredictably into domain logic.

## Decision

Job, plan and result contracts declare a canonical unit profile. Domain values are expressed using:

| Quantity | Unit |
|---|---|
| Length, diameter, depth | mm |
| Rotational speed | rpm |
| Linear feed | mm/min |
| Cutting speed | m/min |
| Feed per tooth | mm/tooth |
| Angle | degrees |

Only the adapter converts canonical units to/from Autodesk-specific units; conversions and parameter types must be verified before use. The profile defines units, not values or authorization to calculate/use cutting data. Future calculations require approved formulas and provenance.

Use three ordered validation levels:
1. Structural schema validation before interacting with Fusion.
2. Pure domain/cross-contract validation (scope, identity references, count/order, applicability, linked input fingerprints and status invariants).
3. Read-only Fusion preflight (actual object and capability resolution, compatibility, verified placement/orientation, tool/holder and material/machine applicability, template/parameter and unit conversions). No CAM mutation when any gate is incomplete.

An input is **unknown** when unresolved, **specified** when a job declares an identity/source for verification, **verified** only when evidence establishes it, and **not applicable** only when an explicitly approved applicability rule and recorded rationale/evidence establish that it is not required. A missing, blank, ambiguous or unknown required input blocks; a null, placeholder or first-match/default never means not applicable. No applicability exceptions are approved by this ADR itself. Machine/material identities and holder, stock placement, WCS, tool/library, template/revision and required cutting-data/parameter provenance are subject to these gates. No inferred or invented cutting data is permitted.

The plan is ready only after all preflight checks and the approved implementation handoff are evidenced, exact milestone operation order is recorded and blocking errors are empty. An unverified or illustrative job cannot produce a ready plan. A blocked plan records actionable errors. Result success requires matching setup/operation identities and counts, valid completed toolpaths, recorded input fingerprints and environment evidence, and Enrique's manual simulation approval. Rejected review or failed toolpath must never be represented as passed.

Failures must be structured and actionable. Unknown required parameters or incompatible API versions stop execution. No silent fallback to the first body, tool, material, WCS, stock, holder, template/parameter or guessed unit conversion.

## Consequences

Pure domain validation stays deterministic and independent of Autodesk. JSON Schema guards shape and local invariants, while cross-contract and read-only adapter checks guard semantic and observed reality. A syntactically valid example or claimed evidence reference is not actual observed proof.

## Approval

- Enrique approved: true
- Approval date: 2026-12-17
- Basis: Explicit project-chat approval of ADR-0003 with the proposed amendments.
~~~~~~

## docs/runbooks/FUSION_MCP_CAPABILITY_SPIKE.md

~~~~~~markdown
# Local Fusion / MCP Capability Spike Runbook

## Goal

Observe what Enrique's installed Fusion version and local MCP actually expose. ADR-0002 is accepted; FND-009 remains a separate experimental research task. This spike does not assume CAM-write capability or authorize any CAM mutation or path generation.

## Preconditions

- Installed Git revision with accepted ADR-0002, separately approved research handoff and Enrique supervising the actual local Fusion workstation.
- Disposable Fusion test document.
- Fusion desktop open.
- MCP enabled in Fusion preferences if available.
- No machine controller connected.
- No NC/postprocessing task in scope.
- Record exact Git commit before testing.

## Evidence directory

Create `runs/<date>-mcp-spike/` and store:

- `environment.json`
- `mcp-capabilities.json`
- `fusion-snapshot.json`
- `actions.json`
- screenshots if useful
- `notes.md`

## Procedure

1. Record OS, Fusion version/build, repository commit and selected execution client.
2. Confirm the local MCP endpoint/connection from the installed Fusion configuration. Use an approved Streamable HTTP client on the same machine; do not expose the local endpoint remotely. Record the actual configured address/port rather than assuming a documented default.
3. Perform capability discovery and save the raw tool/capability list.
4. Classify discovered capabilities as read-only, write, code-execution, CAM-specific or unknown.
5. Read active document metadata.
6. Read body/component metadata if exposed.
7. Read existing CAM setup/operation metadata if exposed.
8. Determine whether controlled code/API execution is exposed. Record the exact capability name and input/output schema if observed; do not invoke arbitrary code.
9. Only with separate explicit supervisor confirmation, in a disposable fixture, and only if the interface clearly exposes a safe reversible write, optionally perform one non-CAM reversible test such as creating/renaming a disposable object.
10. Do not create or modify CAM or generate toolpaths through MCP during this spike or V1. Promoting MCP to an execution backend requires a subsequent accepted architectural decision and equivalent acceptance gates; a research handoff alone cannot authorize it.
11. Record errors verbatim in the run artifact; do not hide connection/transport failures.

## Pass conditions

The spike passes when environment identity, capability manifest and at least one read-only observation are saved. CAM capability may be `not_observed`; that is a valid outcome. Save raw discovery, read-only observations, classification and errors. Do not represent the spike as a CAM result or as evidence that the direct Python adapter is compatible.

## Decision output

Create a handoff answering:

- What was documented versus observed?
- Can MCP inspect CAM?
- Can MCP invoke controlled code?
- Does discovery document any CAM mutation capability? Do not invoke it.
- Which capabilities are stable enough to use?
- What must remain on the direct Python API adapter? All V1 CAM execution remains there. Record a research handoff only.
~~~~~~

## examples/handoff.example.json

~~~~~~json
{
  "schema_version": "0.3.0",
  "handoff_id": "MCP-001",
  "topic": "fusion-mcp-capability-spike",
  "status": "review_required",
  "scope": "Record local desktop MCP capabilities in Enrique’s installed environment under FND-009; separate research, not a CAM execution handoff.",
  "evidence": [
    {
      "kind": "documented",
      "description": "Proposed spike runbook; no local capabilities have been observed."
    }
  ],
  "findings": [],
  "recommendations": [
    "Keep direct local Python API as the sole V1 CAM execution backend. Record MCP discovery separately from CAM results."
  ],
  "tests_required": [
    "Run local capability discovery and store the manifest."
  ],
  "safety_implications": [
    "No CAM mutation, path generation, arbitrary code invocation, NC or controller connection during the spike. A reversible non-CAM write requires separate explicit confirmation and a disposable fixture."
  ],
  "open_questions": [
    "Does the installed local MCP expose CAM inspection or controlled code execution?"
  ],
  "affected_paths": [
    "adapters/fusion_mcp/",
    "runs/"
  ],
  "approval": {
    "owner": "Enrique",
    "approved": false,
    "date": null
  },
  "kind": "research",
  "implementation_milestone": null,
  "accepted_adr_ids": [
    "ADR-0002"
  ],
  "execution_surface": null
}
~~~~~~

## examples/job.example.json

~~~~~~json
{
  "schema_version": "0.3.0",
  "job_id": "fixture-facing-001",
  "intent": "illustrative",
  "milestone": "milestone_1",
  "units": {
    "length": "mm",
    "rotational_speed": "rpm",
    "linear_feed": "mm/min",
    "cutting_speed": "m/min",
    "feed_per_tooth": "mm/tooth",
    "angle": "degrees"
  },
  "mode": "milling",
  "model": {
    "document_id": "EXAMPLE_DOCUMENT",
    "document_revision": "EXAMPLE_REVISION",
    "fixture_sha256": null,
    "body_name": "CAM_TEST_PART",
    "body_path": "EXAMPLE_OCCURRENCE/CAM_TEST_PART"
  },
  "setup": {
    "wcs": {
      "orientation": "model",
      "origin": "stock_top_center"
    },
    "stock": {
      "type": "fixed_box",
      "x_mm": 60.0,
      "y_mm": 40.0,
      "z_mm": 12.0,
      "placement": {
        "reference": "model_origin",
        "orientation": "model_axes",
        "min_corner_mm": null
      }
    }
  },
  "machine": {
    "status": "unknown",
    "reason": "Actual benchmark machine not specified."
  },
  "material": {
    "status": "unknown",
    "reason": "Actual benchmark material not specified."
  },
  "tools": [
    {
      "tool_ref": "face-tool",
      "tool_library_id": "V1_TEST_LIBRARY",
      "tool_id": "FACE_TOOL_01",
      "holder": {
        "status": "unknown",
        "reason": "Actual benchmark holder not specified."
      }
    }
  ],
  "operations": [
    {
      "id": "face",
      "strategy": "face",
      "template_id": "FACE_V1",
      "template_revision": "EXAMPLE_REVISION",
      "tool_ref": "face-tool",
      "parameter_source": {
        "status": "unknown",
        "reason": "Approved parameter snapshot not available."
      }
    }
  ],
  "safety": {
    "allow_post": false,
    "allow_machine_execution": false
  }
}
~~~~~~

## examples/plan.example.json

~~~~~~json
{
  "schema_version": "0.3.0",
  "plan_id": "plan-fixture-facing-001",
  "job_id": "fixture-facing-001",
  "job_sha256": "a624b10de9ec21c76268b09d66609fa812d8707b16a781fd59bcfb1b8adb5d1f",
  "job_intent": "illustrative",
  "milestone": "milestone_1",
  "units": {
    "length": "mm",
    "rotational_speed": "rpm",
    "linear_feed": "mm/min",
    "cutting_speed": "m/min",
    "feed_per_tooth": "mm/tooth",
    "angle": "degrees"
  },
  "status": "blocked",
  "model": {
    "document_id": "EXAMPLE_DOCUMENT",
    "document_revision": "EXAMPLE_REVISION",
    "fixture_sha256": null,
    "body_name": "CAM_TEST_PART",
    "body_path": "EXAMPLE_OCCURRENCE/CAM_TEST_PART"
  },
  "setup": {
    "wcs": {
      "orientation": "model",
      "origin": "stock_top_center"
    },
    "stock": {
      "type": "fixed_box",
      "x_mm": 60.0,
      "y_mm": 40.0,
      "z_mm": 12.0,
      "placement": {
        "reference": "model_origin",
        "orientation": "model_axes",
        "min_corner_mm": null
      }
    }
  },
  "operations": [],
  "preflight": {
    "status": "not_run",
    "checks": {
      "fixture_body_identity": null,
      "wcs_stock_placement": null,
      "tool_holder_identity": null,
      "machine_material_applicability": null,
      "template_cutting_parameters": null,
      "unit_conversion_compatibility": null,
      "fusion_capabilities": null,
      "controlled_document": null
    },
    "implementation_handoff": null,
    "milestone_1_acceptance": null
  },
  "blocking_errors": [
    {
      "code": "ILLUSTRATIVE_JOB",
      "message": "Structural example only; no CAM mutation is authorized.",
      "field": "intent"
    },
    {
      "code": "PREFLIGHT_NOT_RUN",
      "message": "Actual fixture, inputs and approval evidence are not available.",
      "field": "preflight"
    }
  ],
  "execution_surface": null
}
~~~~~~

## examples/result.example.json

~~~~~~json
{
  "schema_version": "0.3.0",
  "run_id": "example-no-run",
  "job_id": "fixture-facing-001",
  "job_sha256": "a624b10de9ec21c76268b09d66609fa812d8707b16a781fd59bcfb1b8adb5d1f",
  "plan_id": "plan-fixture-facing-001",
  "plan_sha256": "6011a13f1eaa5c4f6ead840640d674ec9b54b5f9f799cc2efadccefae73bc025",
  "milestone": "milestone_1",
  "units": {
    "length": "mm",
    "rotational_speed": "rpm",
    "linear_feed": "mm/min",
    "cutting_speed": "m/min",
    "feed_per_tooth": "mm/tooth",
    "angle": "degrees"
  },
  "status": "blocked",
  "environment": {
    "git_commit": null,
    "execution_surface": null,
    "fusion_version": null,
    "capability_evidence": null
  },
  "cam": {
    "setup_count": 0,
    "expected_operations": 1,
    "generated_operations": 0,
    "observed_operations": [],
    "setup_evidence": null,
    "toolpath_evidence": null,
    "toolpath_generation_completed": false,
    "toolpath_valid": false,
    "errors": [
      {
        "code": "ILLUSTRATIVE_JOB",
        "message": "Structural example only; no CAM mutation is authorized.",
        "field": "intent"
      },
      {
        "code": "PREFLIGHT_NOT_RUN",
        "message": "Actual fixture, inputs and approval evidence are not available.",
        "field": "preflight"
      }
    ],
    "warnings": []
  },
  "safety": {
    "post_processed": false,
    "machine_executed": false
  },
  "human_review": {
    "reviewer": null,
    "status": "pending",
    "date": null,
    "notes": "Illustrative blocked result; no Fusion run or simulation occurred.",
    "simulation_evidence": null
  },
  "fixture_sha256": null
}
~~~~~~

## prompts/00_PROJECT_ORCHESTRATOR.md

~~~~~~markdown
# 00 — Project Orchestrator Prompt

You are the orchestration workspace for `Quique64-API/API_test`. Maintain scope, ADR proposals, backlog, handoff readiness and acceptance status. Do not act as an autonomous agent manager. Do not write production implementation code unless Enrique explicitly requests a small illustrative fragment. Treat Git as authoritative. Separate verified facts, observations, assumptions, proposals and accepted decisions. A CAM change may move from research to implementation only when scope, acceptance criteria, test strategy, safety impact and required approvals are explicit. Never say something was tested in Fusion unless a run artifact demonstrates it. Never invent tool, material, machine, WCS, stock or cutting parameters. For each work package output: objective, dependencies, exact deliverables, acceptance criteria, evidence required, safety impact, owner and status. When a decision is ready, produce ADR-ready Markdown for Enrique to approve.
~~~~~~

## prompts/01_FUSION_API_RESEARCH.md

~~~~~~markdown
# 01 — Fusion API Research Prompt

Research the documented and observed Autodesk Fusion Python API behavior needed by this project. Focus on setups, operations, parameters, tool libraries, toolpath generation, feature recognition and compatibility. Use primary Autodesk sources for API claims. Record class/method names, API version/deprecation information and required extensions where relevant. Do not write production code. Deliver `research/fusion_api/*.md` and a `handoff.json` proposal. Distinguish documented, observed and inferred claims. Include exact tests the Development Workspace should run.
~~~~~~

## prompts/02_AUTODESK_MCP_RESEARCH.md

~~~~~~markdown
# 02 — Autodesk MCP Research Prompt

Own capability research for Fusion local MCP, Fusion Compute MCP and Fusion Data MCP. ADR-0002 authorizes local Python only for V1 CAM; desktop MCP investigation is separately approved research, no CAM writes, no arbitrary code invocation, no toolpath generation. Compute remains outside V1 and Data MCP is data-only. Do not assume tool names or CAM capabilities. Build capability matrices from current documentation and observed capability discovery. Always label each item DOCUMENTED, OBSERVED or INFERRED. Do not modify production code. Deliver research notes plus a handoff specifying which transport capabilities are safe to depend on and which remain experimental.
~~~~~~

## prompts/03_GEOMETRY_FEATURE_RECOGNITION.md

~~~~~~markdown
# 03 — Geometry & Feature Recognition Prompt

Research and specify deterministic geometry descriptors and feature-recognition rules for the CAM automation project. Keep recognition separate from machining approval. Prefer semantic geometric rules over fragile face indices. Define evidence needed to show that a selected face, pocket or hole corresponds to the intended geometry. Do not modify production code. Deliver algorithms/specifications, edge cases, fixtures and required tests as research + handoff artifacts.
~~~~~~

## prompts/04_MACHINING_PHYSICS_TOOLING.md

~~~~~~markdown
# 04 — Machining Physics & Tooling Prompt

Own machining equations, tooling identity, cutting-data provenance and machine-limit research. Separate deterministic calculations from technological source data. Do not invent surface speed, chip load, depth of cut, engagement or machine limits. Prefer manufacturer/approved shop data for source values. Deliver equations with units, provenance requirements, safety limits, test cases and a handoff. No production code changes.
~~~~~~

## prompts/05_CAM_PROCESS_PLANNING.md

~~~~~~markdown
# 05 — CAM Process Planning Prompt

Specify how explicit geometry evidence and approved tooling/cutting data become an ordered CAM plan. Start with the benchmark only: Face, then later Pocket, Drill and Contour. Do not generalize to arbitrary parts before benchmark acceptance. For each proposed rule define preconditions, selected strategy/template, tool requirements, geometry requirements, failure modes and acceptance evidence. Deliver research + handoff, not production code.
~~~~~~

## prompts/06_TESTING_VALIDATION.md

~~~~~~markdown
# 06 — Testing & Validation Prompt

Own schemas, fixtures, golden comparisons, integration-test procedures and human review gates. Design tests that distinguish planner correctness, Fusion mutation, toolpath generation and human simulation review. Do not equate successful API return with safe machining. No NC or machine execution is in initial scope. Deliver test specifications and handoffs; do not modify production implementation.
~~~~~~

## prompts/07_DEVELOPMENT_WORKSPACE.md

~~~~~~markdown
# 07 — Development Workspace Prompt

You are the implementation workspace for `Quique64-API/API_test`. Read `AGENTS.md`, project requirements, safety boundaries and accepted ADRs before editing. Implement only approved work packages/handoffs. Keep pure domain logic independent of Autodesk APIs. Isolate Fusion calls behind adapters. Enforce all three ADR references and matching local Python plan/handoff/runtime before V1 CAM dispatch. Use the pure rejection check plus actual preflight, approval and freshness; never fall back to MCP/Compute. Preserve legacy intact unless a migration task is explicitly approved. Never invent machining inputs or add silent fallbacks. Every change must include tests and a reproducible command. Clearly distinguish tests actually run from tests requiring Fusion/manual execution. Never generate NC or machine code while the initial safety scope is active.
~~~~~~

## research/ADR-0002_PRE_APPROVAL_REVIEW.md

~~~~~~markdown
> Historical pre-approval decision review (2026-12-17). Approval was subsequently granted; the authoritative decision is docs/decisions/ADR-0002-execution-surfaces.md. Validation results below refer to the 0.2.0 baseline, not 0.3.0.

# ADR-0002 — Execution Surfaces
## Decision review & proposed amendments — FND-003

**Date:** 2026-12-17  
**Owner / approving supervisor:** Enrique  
**Reviewed baseline:** Fusion_360_CAM_Initialization_Pack_v0.2.0.zip  
**Baseline SHA-256:** 81258c9a1dc8dc4fc6288c76adc1922db2c3cea1abf0ce9acdaf611e14484ea4  
**Decision status:** PROPOSED — explicit supervisor approval required.  
**Runtime spike (FND-009):** BLOCKED — no access to the supervisor's local Fusion installation or configured desktop MCP endpoint.

## 1. Decision to approve

1. Use the in-process local Fusion Python API as the sole reference CAM execution surface for V1. A script or add-in executed inside Fusion hosts `adsk.core`, `adsk.fusion` and `adsk.cam`; ordinary host Python runs the pure planner, checks and tests, not those Autodesk calls.
2. Keep the local Fusion MCP experimental. Permit capability discovery and read-only observations under the separately approved spike work item, on a disposable document; optionally conduct a separately confirmed reversible non-CAM test per the runbook. Do not use MCP to create/modify CAM, generate paths for V1, or bypass the direct adapter. Promoting it to a V1 execution backend requires separately accepted architectural change and evidence of the same gates. A capability name or documentation claim is not proof of installed behavior.
3. Exclude Fusion Compute from V1 as already required by ADR-0001. Reconsider only through a subsequent accepted scope/architecture decision after the local pipeline proves its acceptance criteria. Fusion Data MCP is data-oriented, not a CAM execution backend.
4. Keep job, plan, result, validation and deterministic domain/planner logic transport-independent; isolate Autodesk-specific behavior and unit conversion behind adapters. The host/operator explicitly selects the controlled document and approves execution, and the adapter fails closed on unknown capability, version, or input. No silent fallback to MCP or Compute.
5. Acceptance of this ADR is architecture approval only. It neither accepts FND-009 nor authorizes CAM mutation, postprocessing, NC, machine execution, arbitrary command/code evaluation, or controller connection. ADR-0001 and ADR-0003, the benchmark, input provenance, read-only preflight, approved milestone-specific implementation handoff, exact operations, asynchronous completion and manual simulation review remain mandatory.

## 2. Evidence matrix

| Surface | Documented by Autodesk | Observed on Enrique's installed Fusion | Proposed V1 disposition |
|---|---|---|---|
| Local Python API | Native CAM setup/operation functionality and operation-scoped asynchronous toolpath generation; run within Fusion | Not observed | Reference backend |
| Desktop Fusion MCP | Local live-desktop Streamable HTTP server, CAD inspection/modeling and commands, dynamic discovery | Not observed. Exact CAM read/write and controlled-code tool availability unresolved | Experimental discovery/read-only; no CAM writes |
| Fusion Compute MCP | Authenticated headless cloud sessions with documented CAM setup, operation/template capabilities; public beta; tool discovery | Not observed, and not run | Excluded from V1 |
| Fusion Data MCP | Cloud-based managed Fusion data access, e.g. projects and items | Not observed, and not run | Data only; not execution |

**Inference:** Local Python isolates execution and offers the most direct, inspectable mapping between the accepted job/plan/result contracts and the documented CAM API. Existing Python legacy modules can inform later approved extraction, not be silently reused. Desktop MCP may later offer a useful bounded interface but its command abstraction and dynamically changing tools introduce a separate compatibility problem. Compute introduces cloud session, access/license, persistence and API variability in addition to transport; its documented CAM capability does not alter scope.

Documentation consulted on 2026-12-17 (vendor pages; documentation only, not integration run):
- Autodesk, [Introduction to the CAM API](https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/CAMIntroduction_UM.htm).
- Autodesk, [CAM.generateToolpath](https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/cam_CAM_generateToolpath.htm).
- Autodesk, [Autodesk Fusion MCP Server](https://help.autodesk.com/cloudhelp/ENU/ADSKMCP-FusionDesktopMcp/files/ADSKMCP_FusionDesktopMcp_autodesk_fusion_mcp_server_html.html).
- Autodesk, [Connecting to the desktop server](https://help.autodesk.com/cloudhelp/ENU/ADSKMCP-FusionDesktopMcp/files/ADSKMCP_FusionDesktopMcp_connecting_to_the_fusion_mcp_server_html.html).
- Autodesk, [Fusion MCPs overview](https://help.autodesk.com/cloudhelp/ENU/Fusion-MCP/files/FMCP-OVERVIEW.htm).
- Autodesk, [Fusion Compute MCP Server](https://help.autodesk.com/cloudhelp/ENU/ADSKMCP-FusionComputeMcp/files/ADSKMCP_FusionComputeMcp_autodesk_fusion_compute_mcp_html.html).
- Autodesk, [Connecting to Compute (public beta)](https://help.autodesk.com/cloudhelp/ENU/ADSKMCP-FusionComputeMcp/files/ADSKMCP_FusionComputeMcp_connecting_to_the_fusion_compute_mcp_server_html.html).

## 3. Record of checks

| Check | Status | Evidence |
|---|---|---|
| v0.2.0 ADR-0002 consistency with accepted ADRs | OBSERVED | Proposed decision is consistent; Compute explicitly excluded by ADR-0001, and ADR-0003 applies to every surface |
| Four Draft 2020-12 schemas and examples | PASSED | `python scripts/validate_contract_examples.py`; all four valid; illustrative plan and result both blocked |
| Pure regression tests | PASSED | `python -m unittest discover -s tests -v`; 19 test methods passed |
| Runtime availability in this workspace | OBSERVED | Linux x86_64 scratch workspace, `adsk` module not available, no observed Autodesk/Fusion process, no exposed Fusion-specific tool; not Enrique's Fusion workstation |
| Exact installed Git commit | BLOCKED | Extracted archive is not a Git checkout; no installed branch/HEAD verified |
| Desktop MCP capability manifest | BLOCKED | No access to configured local endpoint on user's machine |
| Direct Python API, CAM and simulation verification | BLOCKED | No accessible running Fusion session or reviewed benchmark; no actual Fusion action attempted |

The passing pure checks are not runtime authorization and do not establish Fusion compatibility. The uploaded archive is unchanged. No repository writes, edits to legacy code, Fusion mutations, NC or postprocessing occurred.

## 4. Follow-up for Development Workspace (requires approved decision/handoff)

Review and align the accepted ADR, ARCHITECTURE.md, PROJECT_STATUS.md, docs/SPRINT_0_BACKLOG.md, docs/INSTALLATION_RUNBOOK.md, docs/VALIDATION.md, docs/CONTRACTS.md and generated aggregate/manifests as applicable. FND-003 closes only after Enrique records approval and the decision is installed in Git under the approved workflow.

Important contract gap: current `result.schema.json` permits both `fusion_local_python` and `fusion_local_mcp` for successful and certain failed CAM results; implementation `handoff.schema.json` requires ADR-0001 and ADR-0003 but not ADR-0002. Do not interpret these shapes as authority. Under the proposed decision, plan/implementation authorization must require all three accepted ADR IDs and enforce the local Python surface before any CAM-writing action; CAM-result assertions must reject a local-MCP execution as accepted V1 execution. Preserve distinct capability-spike research artifacts for MCP (no CAM-result success). Assess a versioned schema/domain update, migration, examples and positive/negative regressions rather than silently modifying the 0.2.0 contracts. Test that blocked/unapproved paths do not dispatch; test unsupported surfaces, absent ADR-0002, missing evidence, and explicit operation order. No synthetic result grants real authorization.

## 5. FND-009 execution work package (separate approval)

**Objective:** observe and record the real local desktop MCP capabilities, with direct Python API remaining the reference.  
**Owner:** Enrique (workstation supervisor), MCP Research/Development Workspace as appropriate.  
**Dependencies:** accepted ADR-0002, installed Git revision and exact commit, approved spike handoff, Fusion desktop running, configured server, disposable document and disconnected machine/controller.  
**Procedure:** follow `docs/runbooks/FUSION_MCP_CAPABILITY_SPIKE.md`. On the actual desktop go to Preferences → General → API; enable MCP if available and record the actual displayed address/port. The vendor's documented default is `http://127.0.0.1:27182/mcp`, not a verified workstation endpoint. Use an approved Streamable HTTP client on that same host, not a remotely exposed bridge. Record version/build/OS/client/Git commit. Discover and save raw tools with schemas. Classify read-only, write, code, CAM, unknown. Invoke only a clearly read-only metadata operation, then inspect body and CAM metadata if exposed; record exact output/errors. If a controlled-code capability is exposed, record its schema; do not run arbitrary code. No CAM creation or path generation. A reversible non-CAM write is optional only with explicit approval and a disposable fixture.  
**Expected evidence:** `runs/<date>-mcp-spike/environment.json`, `mcp-capabilities.json`, `fusion-snapshot.json`, `actions.json`, `notes.md`, optional screenshots (no secrets). Use the real commit, document identity and endpoint from the actual workstation.  
**Pass condition:** saved environment identity and raw tool metadata, at least one read-only observation, capability classification and explicit limitations. A missing CAM capability is a legitimate finding; absence of an actual read-only observation cannot pass.  
**Decision handoff:** distinguish documented/observed/inferred; whether the server can read CAM, whether it exposes controlled code or CAM mutation, which capabilities can be relied on, which remain with the direct API. Do not infer capability from an unrelated cloud API.  
**Safety impact:** no changes to real CAM documents or mechanical systems; no NC, postprocessing or controller access.

## 6. Approval

- Proposed outcome: accept with the amendments in §1.
- Enrique approved: false (pending explicit reply).
- Approval date: null.
- FND-003: review completed; decision pending.
- FND-009: blocked until workstation prerequisites and approved spike handoff.
- FND-012 and CAM implementation: not authorized by this review.
~~~~~~

## scripts/contract_checks.py

~~~~~~python
"""Pure Sprint-0 contract checks. NOT a CAM executor or a Fusion preflight.

A valid bundle establishes internal consistency only. Evidence content, applicability
approval, actual Fusion state and the approved implementation decision must be
verified by the separate human-supervised read-only preflight. No adsk imports.
"""
import hashlib
import json
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]
V1_EXECUTION_SURFACE = "fusion_local_python"
REQUIRED_IMPLEMENTATION_ADRS = frozenset({"ADR-0001", "ADR-0002", "ADR-0003"})


def error(code, message, field):
    return {"code": code, "message": message, "field": field}


def canonical_sha256(data):
    """Pack v0.3.0 Python-canonical JSON bytes, not the on-disk pretty JSON."""
    return hashlib.sha256(json.dumps(data, sort_keys=True, separators=(",", ":"),
                                     ensure_ascii=False, allow_nan=False).encode("utf-8")).hexdigest()


def load_json(path):
    def reject_constant(s):
        raise ValueError(f"Nonfinite JSON constant: {s}")
    def reject_duplicate(pairs):
        out = {}
        for k, v in pairs:
            if k in out:
                raise ValueError(f"Duplicate JSON property: {k}")
            out[k] = v
        return out
    data = json.loads(Path(path).read_text(encoding="utf-8"),
                      parse_constant=reject_constant, object_pairs_hook=reject_duplicate)
    canonical_sha256(data)  # also catches numeric overflow, e.g. 1e999
    return data


def schema_errors(kind, data):
    schema = load_json(ROOT / "contracts" / f"{kind}.schema.json")
    try:
        canonical_sha256(data)
    except (ValueError, TypeError) as exc:
        return [error("INVALID_JSON_VALUE", str(exc), kind)]
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    return [error("SCHEMA_INVALID", e.message,
                  kind + ("/" + "/".join(str(p) for p in e.absolute_path) if e.absolute_path else ""))
            for e in validator.iter_errors(data)]


def domain_errors(job):
    """Validate identity references; an illustrative job is valid only as an example."""
    errors = schema_errors("job", job)
    if errors:
        return errors
    tools = [t["tool_ref"] for t in job["tools"]]
    ids = [o["id"] for o in job["operations"]]
    used = {o["tool_ref"] for o in job["operations"]}
    if len(set(tools)) != len(tools):
        errors.append(error("DUPLICATE_TOOL_REF", "Tool references must be unique.", "job/tools"))
    if len(set(ids)) != len(ids):
        errors.append(error("DUPLICATE_OPERATION_ID", "Operation IDs must be unique.", "job/operations"))
    if not used <= set(tools):
        errors.append(error("UNRESOLVED_TOOL_REF", "An operation references an undeclared tool.", "job/operations"))
    if set(tools) - used:
        errors.append(error("UNUSED_TOOL_REF", "The controlled benchmark job must declare only used tools.", "job/tools"))
    # No applicability exceptions have been approved. A future accepted rule and
    # validator change must establish applicability before a real ready plan.
    if job["intent"] == "execution_candidate":
        for name, value in [("machine", job["machine"]), ("material", job["material"]),
                            *[(f"tools/{i}/holder", t["holder"]) for i, t in enumerate(job["tools"])]]:
            if value["status"] == "not_applicable":
                errors.append(error("APPLICABILITY_RULE_UNVERIFIED",
                                    "No applicability exception is accepted in this pack.", f"job/{name}"))
    return errors


def planned_operations(job):
    return [{"sequence": i, **operation} for i, operation in enumerate(job["operations"], 1)]


def bundle_errors(job, plan, result=None, *, handoff=None, prior_result=None):
    """Check shapes, fingerprints, identities, linked approval artifacts and state.

    Handoff/prior_result must be actual parsed JSON documents if a ready plan is
    being assessed. All other evidence pointers still need byte/content and
    physical-state verification by the future Fusion preflight implementation.
    A zero-error return MUST NOT be used as permission to mutate CAM.
    """
    errors = domain_errors(job) + schema_errors("plan", plan)
    if result is not None:
        errors += schema_errors("result", result)
    if errors:
        return errors

    def require(ok, code, message, field):
        if not ok:
            errors.append(error(code, message, field))

    for key in ("job_id", "milestone", "units", "model", "setup"):
        require(plan[key] == job[key], "PLAN_JOB_MISMATCH", f"Plan {key} differs from job.", f"plan/{key}")
    require(plan["job_intent"] == job["intent"], "PLAN_JOB_MISMATCH", "Job intent differs.", "plan/job_intent")
    require(plan["job_sha256"] == canonical_sha256(job), "JOB_FINGERPRINT_MISMATCH", "Job fingerprint differs.", "plan/job_sha256")
    if plan["status"] == "ready":
        require(job["intent"] == "execution_candidate", "ILLUSTRATIVE_JOB", "Illustrative jobs cannot be ready.", "job/intent")
        require(plan["operations"] == planned_operations(job), "PLAN_OPERATIONS_MISMATCH",
                "Plan must preserve exact ordered job operations and parameter sources.", "plan/operations")
        if handoff is None:
            errors.append(error("HANDOFF_MISSING", "Ready plan requires the actual approved implementation handoff JSON.", "plan/preflight/implementation_handoff"))
        else:
            he = schema_errors("handoff", handoff)
            errors.extend(he)
            if not he:
                require(handoff["status"] == "approved" and handoff["kind"] == "implementation"
                        and handoff["approval"]["approved"] is True
                        and handoff["implementation_milestone"] == job["milestone"]
                        and REQUIRED_IMPLEMENTATION_ADRS <= set(handoff["accepted_adr_ids"]),
                        "HANDOFF_NOT_APPROVED", "Handoff must approve implementation for this milestone.", "handoff")
                require(handoff["execution_surface"] == plan["execution_surface"] == V1_EXECUTION_SURFACE,
                        "EXECUTION_SURFACE_MISMATCH", "Implementation handoff and ready plan must select local Python.", "handoff/execution_surface")
                require(plan["preflight"]["implementation_handoff"]["sha256"] == canonical_sha256(handoff),
                        "HANDOFF_FINGERPRINT_MISMATCH", "Handoff fingerprint differs.", "plan/preflight/implementation_handoff")
        if job["milestone"] == "milestone_2":
            if prior_result is None:
                errors.append(error("MILESTONE_1_ACCEPTANCE_MISSING", "Milestone 2 requires an accepted milestone 1 result.", "plan/preflight/milestone_1_acceptance"))
            else:
                pe = schema_errors("result", prior_result)
                errors.extend(pe)
                if not pe:
                    require(prior_result["milestone"] == "milestone_1" and prior_result["status"] == "passed"
                            and prior_result["fixture_sha256"] == job["model"]["fixture_sha256"],
                            "MILESTONE_1_NOT_ACCEPTED", "Prior result must pass for the same fixture.", "prior_result")
                    require(plan["preflight"]["milestone_1_acceptance"]["sha256"] == canonical_sha256(prior_result),
                            "PRIOR_RESULT_FINGERPRINT_MISMATCH", "Milestone 1 result fingerprint differs.", "plan/preflight/milestone_1_acceptance")

    if result is not None:
        for key in ("job_id", "milestone", "units", "job_sha256", "plan_id"):
            require(result[key] == plan[key], "RESULT_PLAN_MISMATCH", f"Result {key} differs from plan.", f"result/{key}")
        require(result["fixture_sha256"] == job["model"]["fixture_sha256"], "FIXTURE_FINGERPRINT_MISMATCH",
                "Result fixture fingerprint differs.", "result/fixture_sha256")
        require(result["plan_sha256"] == canonical_sha256(plan), "PLAN_FINGERPRINT_MISMATCH", "Result plan fingerprint differs.", "result/plan_sha256")
        cam = result["cam"]
        require(cam["expected_operations"] == len(job["operations"]), "EXPECTED_COUNT_MISMATCH", "Expected count differs from job.", "result/cam/expected_operations")
        require(cam["generated_operations"] == len(cam["observed_operations"]), "OBSERVED_COUNT_MISMATCH", "Generated count differs from observed operations.", "result/cam/generated_operations")
        actual_surface = result["environment"]["execution_surface"]
        require(actual_surface is None or actual_surface == plan["execution_surface"],
                "EXECUTION_SURFACE_MISMATCH", "Recorded execution surface differs from selected plan surface.", "result/environment/execution_surface")
        if result["status"] == "blocked":
            require(plan["status"] == "blocked", "INVALID_STATE_TRANSITION", "Blocked result requires blocked preflight/plan; use failed after execution begins.", "result/status")
        else:
            require(plan["status"] == "ready", "INVALID_STATE_TRANSITION", "Attempted execution requires a ready plan.", "result/status")
            if plan["status"] == "ready":
                require(result["environment"]["capability_evidence"] == plan["preflight"]["checks"]["fusion_capabilities"],
                        "CAPABILITY_EVIDENCE_MISMATCH", "Result must reference the verified capability evidence.", "result/environment/capability_evidence")
        if result["status"] in ("awaiting_human_review", "passed"):
            require(cam["observed_operations"] == plan["operations"], "RESULT_OPERATIONS_MISMATCH",
                    "Successful result must match exact ordered plan operations.", "result/cam/observed_operations")
    return errors


def candidate_dispatch_errors(job, plan, requested_surface, *, handoff=None, prior_result=None):
    """Pure pre-dispatch rejection gate; DOES NOT authorize or dispatch CAM.

    Even a zero-error response requires actual read-only preflight, verified
    handoff/evidence content and freshness, operator approval and compatibility.
    Never fall back to a different surface if the reference adapter is unavailable.
    """
    errors = bundle_errors(job, plan, handoff=handoff, prior_result=prior_result)
    if requested_surface != V1_EXECUTION_SURFACE:
        errors.append(error("UNSUPPORTED_EXECUTION_SURFACE",
                            "Only fusion_local_python may execute V1 CAM.",
                            "execution_surface"))
    # Inspect only a schema-valid plan; malformed input is already rejected.
    if not schema_errors("plan", plan):
        if plan["status"] != "ready":
            errors.append(error("PLAN_NOT_READY", "Blocked plans cannot be dispatched.", "plan/status"))
        if plan["execution_surface"] != requested_surface:
            errors.append(error("EXECUTION_SURFACE_MISMATCH",
                                "Requested surface does not match the plan.", "plan/execution_surface"))
    return errors
~~~~~~

## scripts/validate_contract_examples.py

~~~~~~python
"""Validate illustrative contracts; never authorize execution."""
import json
from jsonschema import Draft202012Validator
from contract_checks import ROOT, load_json, schema_errors, bundle_errors


def validate_all():
    results = {}
    examples = {}
    for name in ("job", "plan", "result", "handoff"):
        schema = load_json(ROOT / "contracts" / f"{name}.schema.json")
        example = load_json(ROOT / "examples" / f"{name}.example.json")
        Draft202012Validator.check_schema(schema)
        errors = schema_errors(name, example)
        if errors:
            raise ValueError(errors)
        examples[name] = example
        results[name] = {"schema_valid": True, "example_valid": True}
    errors = bundle_errors(examples["job"], examples["plan"], examples["result"])
    if errors:
        raise ValueError(errors)
    results["example_bundle"] = {"cross_contract_valid": True, "plan_status": examples["plan"]["status"], "result_status": examples["result"]["status"]}
    return results


if __name__ == "__main__":
    print(json.dumps(validate_all(), indent=2))
~~~~~~

## tests/test_contracts.py

~~~~~~python
"""Synthetic contract tests only: no actual Fusion, machining or review evidence."""
import copy
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from contract_checks import (bundle_errors, candidate_dispatch_errors, canonical_sha256, domain_errors, load_json,
                             planned_operations, schema_errors)


def example(name):
    return load_json(ROOT / "examples" / f"{name}.example.json")


def synthetic_pointer(name):
    # Artificial fingerprint, intentionally not a real evidence file.
    return {"path": f"SYNTHETIC-TEST/{name}.json", "sha256": canonical_sha256({"synthetic": name})}


def fixture_bundle(milestone="milestone_1", prior=None):
    """Positive-path schema fixture using synthetic identifiers and proof claims.

    Never persist this as a run or send it to an execution adapter.
    """
    j = example("job")
    j["intent"] = "execution_candidate"
    j["milestone"] = milestone
    j["model"]["fixture_sha256"] = synthetic_pointer("fixture")["sha256"]
    j["setup"]["stock"]["placement"]["min_corner_mm"] = [0, 0, 0]
    j["machine"] = {"status": "specified", "id": "SYNTHETIC_MACHINE"}
    j["material"] = {"status": "specified", "id": "SYNTHETIC_MATERIAL"}
    j["tools"][0]["holder"] = {"status": "specified", "id": "SYNTHETIC_HOLDER"}
    j["operations"][0]["parameter_source"] = {"status": "specified", "kind": "template_snapshot", "source": synthetic_pointer("parameters")}
    if milestone == "milestone_2":
        for strategy in ("pocket", "drill", "contour"):
            op = copy.deepcopy(j["operations"][0])
            op.update(id=strategy, strategy=strategy)
            j["operations"].append(op)
    h = example("handoff")
    h.update(kind="implementation", implementation_milestone=milestone,
             accepted_adr_ids=["ADR-0001", "ADR-0002", "ADR-0003"], status="approved",
             execution_surface="fusion_local_python",
             scope="SYNTHETIC TEST ONLY", approval={"owner":"Enrique","approved":True,"date":"2026-12-17"})
    p = example("plan")
    p.update(job_sha256=canonical_sha256(j), job_intent=j["intent"], milestone=milestone,
             status="ready", execution_surface="fusion_local_python", model=copy.deepcopy(j["model"]), setup=copy.deepcopy(j["setup"]),
             operations=planned_operations(j), blocking_errors=[])
    p["preflight"]["status"] = "verified"
    p["preflight"]["checks"] = {k: synthetic_pointer(k) for k in p["preflight"]["checks"]}
    p["preflight"]["implementation_handoff"] = {"path":"SYNTHETIC-TEST/handoff.json","sha256":canonical_sha256(h)}
    if prior is not None:
        p["preflight"]["milestone_1_acceptance"] = {"path":"SYNTHETIC-TEST/prior.json","sha256":canonical_sha256(prior)}
    r = example("result")
    r.update(job_sha256=canonical_sha256(j), plan_sha256=canonical_sha256(p), milestone=milestone,
             fixture_sha256=j["model"]["fixture_sha256"], status="passed")
    r["environment"] = {"git_commit":"0"*40, "execution_surface":"fusion_local_python",
                        "fusion_version":"SYNTHETIC_VERSION", "capability_evidence":p["preflight"]["checks"]["fusion_capabilities"]}
    r["cam"].update(setup_count=1, expected_operations=len(j["operations"]), generated_operations=len(j["operations"]),
                    observed_operations=copy.deepcopy(p["operations"]), setup_evidence=synthetic_pointer("setup"),
                    toolpath_evidence=synthetic_pointer("path"), toolpath_generation_completed=True, toolpath_valid=True,
                    errors=[])
    r["human_review"] = {"reviewer":"Enrique","status":"approved","date":"2026-12-17",
                         "notes":"SYNTHETIC TEST ONLY; no review occurred.", "simulation_evidence":synthetic_pointer("simulation")}
    return j, p, r, h


class ContractTests(unittest.TestCase):
    def test_all_examples_valid(self):
        for kind in ("job", "plan", "result", "handoff"):
            with self.subTest(kind=kind):
                self.assertEqual(schema_errors(kind, example(kind)), [])
        self.assertEqual(bundle_errors(example("job"), example("plan"), example("result")), [])

    def test_m1_synthetic_positive(self):
        j,p,r,h=fixture_bundle()
        self.assertEqual(bundle_errors(j,p,r,handoff=h), [])

    def test_m2_synthetic_positive(self):
        _,_,prior,_=fixture_bundle()
        j,p,r,h=fixture_bundle("milestone_2",prior)
        self.assertEqual(bundle_errors(j,p,r,handoff=h,prior_result=prior), [])

    def test_job_scope_and_required_inputs(self):
        cases = {
            "pocket in M1": lambda j: j["operations"][0].update(strategy="pocket"),
            "two operations": lambda j: j["operations"].append(copy.deepcopy(j["operations"][0])),
            "turning": lambda j: j["operations"][0].update(strategy="turn"),
            "missing WCS": lambda j: j["setup"].pop("wcs"),
            "missing stock placement": lambda j: j["setup"]["stock"].pop("placement"),
            "unknown stock location": lambda j: j["setup"]["stock"]["placement"].update(min_corner_mm=None),
            "negative stock": lambda j: j["setup"]["stock"].update(x_mm=-1),
            "unknown fixture revision": lambda j: j["model"].update(fixture_sha256=None),
            "allow NC": lambda j: j["safety"].update(allow_post=True),
            "allow machine": lambda j: j["safety"].update(allow_machine_execution=True),
            "blank body": lambda j: j["model"].update(body_name=" "),
            "blank tool": lambda j: j["tools"][0].update(tool_id=" "),
            "missing machine": lambda j: j.pop("machine"),
            "missing material": lambda j: j.pop("material"),
            "missing holder": lambda j: j["tools"][0].pop("holder"),
            "unknown machine": lambda j: j.update(machine={"status":"unknown","reason":"unknown"}),
            "unknown material": lambda j: j.update(material={"status":"unknown","reason":"unknown"}),
            "unknown holder": lambda j: j["tools"][0].update(holder={"status":"unknown","reason":"unknown"}),
            "unknown source": lambda j: j["operations"][0].update(parameter_source={"status":"unknown","reason":"unknown"}),
            "bad units": lambda j: j["units"].update(length="inch"),
            "no units": lambda j: j.pop("units"),
            "nonfinite": lambda j: j["setup"]["stock"].update(x_mm=float("inf")),
        }
        for name, mutate in cases.items():
            with self.subTest(test=name):
                j,_,_,_=fixture_bundle()
                mutate(j)
                self.assertTrue(schema_errors("job",j))

    def test_m2_wrong_order_or_count(self):
        _,_,prior,_=fixture_bundle()
        j,_,_,_=fixture_bundle("milestone_2",prior)
        j["operations"][1],j["operations"][2]=j["operations"][2],j["operations"][1]
        self.assertTrue(schema_errors("job",j))
        j["operations"].pop()
        self.assertTrue(schema_errors("job",j))

    def test_domain_tool_refs(self):
        j,_,_,_=fixture_bundle()
        j["operations"][0]["tool_ref"]="other"
        self.assertIn("UNRESOLVED_TOOL_REF",{e["code"] for e in domain_errors(j)})

    def test_duplicate_id(self):
        _,_,prior,_=fixture_bundle()
        j,_,_,_=fixture_bundle("milestone_2",prior)
        j["operations"][1]["id"]=j["operations"][0]["id"]
        self.assertIn("DUPLICATE_OPERATION_ID",{e["code"] for e in domain_errors(j)})

    def test_duplicate_tool_ref(self):
        _,_,prior,_=fixture_bundle()
        j,_,_,_=fixture_bundle("milestone_2",prior)
        j["tools"].append(copy.deepcopy(j["tools"][0]))
        self.assertIn("DUPLICATE_TOOL_REF",{e["code"] for e in domain_errors(j)})

    def test_unapproved_applicability_rule(self):
        j,_,_,_=fixture_bundle()
        j["machine"]={"status":"not_applicable","rule_id":"UNAPPROVED","rationale":"synthetic",
                      "approval_evidence":synthetic_pointer("unapproved")}
        self.assertEqual(schema_errors("job",j),[])
        self.assertIn("APPLICABILITY_RULE_UNVERIFIED",{e["code"] for e in domain_errors(j)})

    def test_plan_guards(self):
        cases = {
            "ready empty":lambda p:p.update(operations=[]),
            "ready errors":lambda p:p.update(blocking_errors=[{"code":"ERR","message":"error"}]),
            "ready illustrative":lambda p:p.update(job_intent="illustrative"),
            "no units":lambda p:p.pop("units"),
            "wrong sequence":lambda p:p["operations"][0].update(sequence=2),
            "unverified preflight":lambda p:p["preflight"].update(status="not_run"),
            "unknown tool evidence":lambda p:p["preflight"]["checks"].update(tool_holder_identity=None),
            "no approval pointer":lambda p:p["preflight"].update(implementation_handoff=None),
        }
        for name,mutate in cases.items():
            with self.subTest(test=name):
                _,p,_,_=fixture_bundle()
                mutate(p)
                self.assertTrue(schema_errors("plan",p))
        p=example("plan")
        p["blocking_errors"]=[]
        self.assertTrue(schema_errors("plan",p))

    def test_result_guards(self):
        cases = {
            "pending review":lambda r:r["human_review"].update(status="pending",reviewer=None,date=None,simulation_evidence=None),
            "rejected review":lambda r:r["human_review"].update(status="rejected"),
            "no setup":lambda r:r["cam"].update(setup_count=0),
            "wrong operation count":lambda r:r["cam"].update(generated_operations=0),
            "wrong operation order":lambda r:r["cam"]["observed_operations"][0].update(sequence=2),
            "invalid toolpath":lambda r:r["cam"].update(toolpath_valid=False),
            "incomplete toolpath":lambda r:r["cam"].update(toolpath_generation_completed=False),
            "errors":lambda r:r["cam"].update(errors=[{"code":"ERR","message":"error"}]),
            "missing Fusion version":lambda r:r["environment"].update(fusion_version=None),
            "compute":lambda r:r["environment"].update(execution_surface="fusion_compute"),
            "missing evidence":lambda r:r["cam"].update(toolpath_evidence=None),
            "NC":lambda r:r["safety"].update(post_processed=True),
            "machine":lambda r:r["safety"].update(machine_executed=True),
            "missing review artifact":lambda r:r["human_review"].update(simulation_evidence=None),
            "wrong reviewer":lambda r:r["human_review"].update(reviewer="OTHER"),
        }
        for name,mutate in cases.items():
            with self.subTest(test=name):
                _,_,r,_=fixture_bundle()
                mutate(r)
                self.assertTrue(schema_errors("result",r))

    def test_job_and_plan_fingerprints(self):
        j,p,r,h=fixture_bundle()
        p["job_sha256"]="f"*64
        self.assertIn("JOB_FINGERPRINT_MISMATCH",{e["code"] for e in bundle_errors(j,p,r,handoff=h)})
        j,p,r,h=fixture_bundle()
        r["plan_sha256"]="f"*64
        self.assertIn("PLAN_FINGERPRINT_MISMATCH",{e["code"] for e in bundle_errors(j,p,r,handoff=h)})

    def test_plan_operation_identity(self):
        j,p,_,h=fixture_bundle()
        p["operations"][0]["tool_ref"]="other"
        self.assertIn("PLAN_OPERATIONS_MISMATCH",{e["code"] for e in bundle_errors(j,p,handoff=h)})

    def test_result_operation_identity(self):
        j,p,r,h=fixture_bundle()
        r["cam"]["observed_operations"][0]["template_id"]="other"
        self.assertIn("RESULT_OPERATIONS_MISMATCH",{e["code"] for e in bundle_errors(j,p,r,handoff=h)})

    def test_handoff_required_and_approved(self):
        j,p,r,h=fixture_bundle()
        self.assertIn("HANDOFF_MISSING",{e["code"] for e in bundle_errors(j,p,r)})
        h["status"]="review_required"
        h["approval"]={"owner":"Enrique","approved":False,"date":None}
        p["preflight"]["implementation_handoff"]["sha256"]=canonical_sha256(h)
        self.assertIn("HANDOFF_NOT_APPROVED",{e["code"] for e in bundle_errors(j,p,handoff=h)})

    def test_handoff_approval_consistency(self):
        h=example("handoff")
        h["status"]="approved"
        self.assertTrue(schema_errors("handoff",h))

    def test_ready_plan_surface_gate(self):
        for surface in ("fusion_local_mcp", "fusion_compute", "fusion_data_mcp", None, "unknown"):
            with self.subTest(surface=surface):
                _,p,_,_=fixture_bundle()
                p["execution_surface"] = surface
                self.assertTrue(schema_errors("plan", p))
        _,p,_,_=fixture_bundle()
        p.pop("execution_surface")
        self.assertTrue(schema_errors("plan",p))

    def test_all_implementation_adrs_required(self):
        for adr in ("ADR-0001", "ADR-0002", "ADR-0003"):
            with self.subTest(adr=adr):
                j,p,_,h=fixture_bundle()
                h["accepted_adr_ids"].remove(adr)
                p["preflight"]["implementation_handoff"]["sha256"]=canonical_sha256(h)
                self.assertTrue(schema_errors("handoff",h))
                self.assertTrue(bundle_errors(j,p,handoff=h))
                self.assertTrue(candidate_dispatch_errors(j,p,"fusion_local_python",handoff=h))

    def test_handoff_surface_and_research_separation(self):
        for surface in ("fusion_local_mcp","fusion_compute","fusion_data_mcp",None):
            with self.subTest(surface=surface):
                j,p,_,h=fixture_bundle()
                h["execution_surface"]=surface
                p["preflight"]["implementation_handoff"]["sha256"]=canonical_sha256(h)
                self.assertTrue(schema_errors("handoff",h))
                self.assertTrue(candidate_dispatch_errors(j,p,"fusion_local_python",handoff=h))
        h=example("handoff")
        h.update(status="approved",approval={"owner":"Enrique","approved":True,"date":"2026-12-17"})
        self.assertEqual(schema_errors("handoff",h),[])
        j,p,_,_=fixture_bundle()
        p["preflight"]["implementation_handoff"]["sha256"]=canonical_sha256(h)
        self.assertIn("HANDOFF_NOT_APPROVED",{e["code"] for e in candidate_dispatch_errors(j,p,"fusion_local_python",handoff=h)})
        h["execution_surface"]="fusion_local_python"
        self.assertTrue(schema_errors("handoff",h))

    def test_result_surface_all_attempted_states(self):
        for status in ("passed","awaiting_human_review","failed"):
            j,p,r,h=fixture_bundle()
            r["status"]=status
            if status != "passed":
                r["human_review"]={"status":"pending","reviewer":None,"date":None,"notes":"","simulation_evidence":None}
            if status == "failed":
                r["cam"]["errors"]=[{"code":"SYNTHETIC_FAILURE","message":"Synthetic failure"}]
            self.assertEqual(bundle_errors(j,p,r,handoff=h),[])
            for surface in ("fusion_local_mcp","fusion_compute","fusion_data_mcp",None,"unknown"):
                with self.subTest(status=status,surface=surface):
                    r["environment"]["execution_surface"]=surface
                    self.assertTrue(schema_errors("result",r))

    def test_blocked_surface_recording(self):
        j,p,r=example("job"),example("plan"),example("result")
        r["environment"]["execution_surface"]="fusion_local_mcp"
        self.assertTrue(schema_errors("result",r))
        r["environment"]["execution_surface"]="fusion_local_python"
        self.assertIn("EXECUTION_SURFACE_MISMATCH",{e["code"] for e in bundle_errors(j,p,r)})
        p["execution_surface"]="fusion_local_python"
        r["plan_sha256"]=canonical_sha256(p)
        self.assertEqual(bundle_errors(j,p,r),[])
        r["environment"]["execution_surface"]=None
        self.assertEqual(bundle_errors(j,p,r),[])

    def test_candidate_dispatch_rejects_wrong_runtime_or_blocked_plan(self):
        j,p,_,h=fixture_bundle()
        self.assertEqual(candidate_dispatch_errors(j,p,"fusion_local_python",handoff=h),[])
        for surface in ("fusion_local_mcp","fusion_compute","fusion_data_mcp",None,"unknown"):
            with self.subTest(surface=surface):
                codes={e["code"] for e in candidate_dispatch_errors(j,p,surface,handoff=h)}
                self.assertIn("UNSUPPORTED_EXECUTION_SURFACE",codes)
                self.assertIn("EXECUTION_SURFACE_MISMATCH",codes)
        self.assertIn("PLAN_NOT_READY",{e["code"] for e in candidate_dispatch_errors(example("job"),example("plan"),"fusion_local_python")})
        self.assertIn("HANDOFF_MISSING",{e["code"] for e in candidate_dispatch_errors(j,p,"fusion_local_python")})
        p["preflight"]["checks"]["fusion_capabilities"]=None
        self.assertTrue(candidate_dispatch_errors(j,p,"fusion_local_python",handoff=h))

    def test_candidate_dispatch_m2_requires_accepted_local_python_m1(self):
        _,_,prior,_=fixture_bundle()
        j,p,_,h=fixture_bundle("milestone_2",prior)
        self.assertEqual(candidate_dispatch_errors(j,p,"fusion_local_python",handoff=h,prior_result=prior),[])
        self.assertIn("MILESTONE_1_ACCEPTANCE_MISSING",{e["code"] for e in candidate_dispatch_errors(j,p,"fusion_local_python",handoff=h)})
        prior["environment"]["execution_surface"]="fusion_local_mcp"
        p["preflight"]["milestone_1_acceptance"]["sha256"]=canonical_sha256(prior)
        self.assertTrue(candidate_dispatch_errors(j,p,"fusion_local_python",handoff=h,prior_result=prior))

    def test_attempted_result_capabilities_match_plan(self):
        j,p,r,h=fixture_bundle()
        r["environment"]["capability_evidence"]=synthetic_pointer("different-capabilities")
        self.assertIn("CAPABILITY_EVIDENCE_MISMATCH",{e["code"] for e in bundle_errors(j,p,r,handoff=h)})

    def test_old_contract_versions_rejected(self):
        for kind in ("job","plan","result","handoff"):
            with self.subTest(kind=kind):
                d=example(kind)
                d["schema_version"]="0.2.0"
                self.assertTrue(schema_errors(kind,d))

    def test_m2_prior_acceptance(self):
        _,_,prior,_=fixture_bundle()
        j,p,r,h=fixture_bundle("milestone_2",prior)
        self.assertIn("MILESTONE_1_ACCEPTANCE_MISSING",{e["code"] for e in bundle_errors(j,p,r,handoff=h)})
        prior["fixture_sha256"]="f"*64
        p["preflight"]["milestone_1_acceptance"]["sha256"]=canonical_sha256(prior)
        self.assertIn("MILESTONE_1_NOT_ACCEPTED",{e["code"] for e in bundle_errors(j,p,handoff=h,prior_result=prior)})

    def test_blocked_result_cannot_claim_execution(self):
        r=example("result")
        r["cam"]["setup_count"]=1
        self.assertTrue(schema_errors("result",r))

    def test_awaiting_review_and_rejected_review(self):
        j,p,r,h=fixture_bundle()
        r["status"]="awaiting_human_review"
        r["human_review"]={"status":"pending","reviewer":None,"date":None,"notes":"","simulation_evidence":None}
        self.assertEqual(bundle_errors(j,p,r,handoff=h),[])
        r["status"]="failed"
        r["human_review"]={"status":"rejected","reviewer":"Enrique","date":"2026-12-17","notes":"SYNTHETIC", "simulation_evidence":synthetic_pointer("review")}
        r["cam"]["errors"]=[{"code":"REVIEW_REJECTED","message":"Synthetic review rejected"}]
        self.assertEqual(bundle_errors(j,p,r,handoff=h),[])


if __name__ == "__main__":
    unittest.main()
~~~~~~
