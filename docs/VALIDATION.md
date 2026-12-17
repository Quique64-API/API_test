# Validation Instructions

## Automated Sprint-0 checks

Run from the pack root with Python and jsonschema installed:

```bash
python scripts/validate_contract_examples.py
python -m unittest discover -s tests -v
```

All four v0.3.0 schemas and illustrative examples must validate (job, plan, result, handoff). Examples are blocked, not proof of Fusion execution. The pure contract suite uses synthetic positive and negative fixtures to verify milestone count/order, required canonical units, explicit inputs, safety flags, ready/blocked consistency, reference uniqueness, fingerprints and all three ADR references, execution-surface gates (plan, handoff, attempted result and candidate dispatch), research/implementation separation, version rejection, approval/milestone gates, result counts, toolpath assertions and manual-review state. The actual run summary is in VALIDATION_RESULTS.json.

Pure checks are infrastructure, not runtime approval. No actual Fusion, MCP, unit-conversion, CAM, machine, simulation or repository behaviour is exercised. Fixture and cutting data remain unresolved.

## Further unit/domain validation (planned)

- Verified unit conversions and parameter-type compatibility at adapter boundaries.
- Input snapshot provenance and applicable engineering constraints.
- Approved applicability rules (none currently accepted).
- Actual evidence file/hash/content and freshness checks; deterministic planning.
- Approved cutting physics arithmetic after source data exists.

## Fusion read-only preflight and integration (planned/manual)

- Approve exact implementation handoff with all three ADR IDs and matching `fusion_local_python` plan/runtime under ADR-0002. Run candidate_dispatch_errors as a pure rejection check, not permission to dispatch. No production dispatcher exists in this pack.
- Separately approve and document real desktop MCP discovery per FND-009. No CAM write or arbitrary code; optional reversible non-CAM test only with separate explicit confirmation.
- Direct local Python health/version/capability evidence and exact Git commit; controlled benchmark document/version/body.
- Resolve stock placement and WCS; tool/holder, material/machine, required parameters/template revision and validated conversions.
- Only after ready plan and current verified evidence: one setup and exact operation count/order per milestone.
- Wait for toolpath generation, validate identity/status, capture parameter and toolpath artifacts and errors/warnings.

## Human validation (required, not run)

Enrique reviews reference and generated configuration, stock/WCS, tool/holder, geometry/heights/linking, simulation including remaining stock and collision/gouges where supported, and warnings. Record dated explicit approval in result.json with simulation evidence. A generated toolpath is not sufficient and cannot authorize postprocessing/machine execution. Rejected review cannot pass. Milestone 2 requires accepted M1 on the same fixture and its own approved implementation handoff.

## Evidence language

- PROPOSED: not run.
- OBSERVED: seen in an environment but not asserted as a passing requirement.
- PASSED: acceptance test satisfied with evidence.
- FAILED: acceptance test run and failed.
- BLOCKED: test could not run due to unmet prerequisite.
