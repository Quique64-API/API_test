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
