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
