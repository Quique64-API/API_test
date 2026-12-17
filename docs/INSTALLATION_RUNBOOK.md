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
