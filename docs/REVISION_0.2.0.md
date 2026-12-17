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
