# Sprint 0 Backlog

| ID | Work item | Depends on | Acceptance criteria |
|---|---|---|---|
| FND-001 | Install initialization pack | none | **PASSED 2026-12-17** — exact v0.3.0 archive files installed; legacy unchanged. See `docs/REPOSITORY_BASELINE.md`. |
| FND-002 | Review ADR-0001 scope | FND-001 | **Decision accepted 2026-12-17**; installed in Git |
| FND-003 | Review ADR-0002 execution surfaces | FND-001 | **Decision accepted 2026-12-17**; installed in Git |
| FND-004 | Review ADR-0003 units/fail-closed | FND-001 | **Decision accepted 2026-12-17**; installed in Git |
| FND-005 | Validate JSON Schemas/examples + pure regression checks | FND-001 | v0.3.0 ZIP and committed-input checks passed (four schema/example checks and 28 pure regression tests); evidence available for Orchestrator acceptance |
| FND-006 | Capture repository baseline | FND-001 | **PASSED 2026-12-17** — exact remote `main` baseline and tree/blob IDs recorded in `docs/REPOSITORY_BASELINE.md`. |
| FND-007 | Preserve legacy inventory | FND-006 | Inventory reviewed; no legacy deletions/moves |
| FND-008 | Create benchmark CAD/CAM reference | FND-002 | Manual setup + facing reference reviewed by Enrique |
| FND-009 | Run Fusion/MCP capability spike | FND-001,FND-003,FND-006 | **BLOCKED**: approved research handoff + local workstation; environment/version/capability evidence stored, at least one actual read-only observation |
| FND-010 | Define explicit fixture, stock/WCS, tool/holder, material/machine and parameter inputs | FND-008 | No unknown safety-critical fields; approved provenance and verified placement |
| FND-011 | Scaffold pure domain package and tests | FND-002,FND-003,FND-004,FND-005 | Unit tests run without Fusion; extend Sprint-0 reference contract checks |
| FND-012 | Scaffold local Fusion adapter read-only health/inspection | FND-009,FND-011 | Structured snapshot generated manually |
| FND-013 | Prepare milestone-one implementation handoff | FND-008..FND-012 | Approved handoff has exact acceptance criteria |

## Sprint exit

Sprint 0 ends when the schemas are validated, ADR decisions are recorded, benchmark reference exists, capability spike evidence exists, and a milestone-one coding handoff is approved.
