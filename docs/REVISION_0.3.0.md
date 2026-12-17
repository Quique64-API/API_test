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
