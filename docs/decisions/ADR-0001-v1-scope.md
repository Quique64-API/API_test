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
