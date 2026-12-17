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
