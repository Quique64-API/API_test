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
