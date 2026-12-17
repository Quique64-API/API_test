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
