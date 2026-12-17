# Safety Boundaries

## Non-negotiable initial boundaries

- Do not generate NC code.
- Do not postprocess.
- Do not execute machine code.
- Do not connect this project to a machine controller.
- Do not infer missing machining inputs.
- V1 CAM is permitted only through local Fusion Python, with a matching ready plan, approved implementation handoff referencing ADR-0001/0002/0003 and verified capability evidence. No MCP or Compute fallback; desktop MCP research cannot mutate CAM.
- Do not treat feature recognition as proof of machinability.
- Do not treat toolpath generation as proof of collision-free machining.

## Fail-closed conditions

Execution must stop with a structured blocking error when any required input is unknown, ambiguous or incompatible, including target body/document revision, WCS definition, stock and its explicit placement, tool/library/holder identity, material/machine identity and required limits, template/revision, CAM parameter identity and provenance, or unit conversion. Required values must be verified during read-only preflight. Unknown and unverified are distinct from explicitly not applicable; the latter requires an accepted applicability rule and evidence (none is approved in this pack). No placeholder, omitted value or null grants permission. Schema/domain validation precedes Fusion interaction; unsupported, unknown or mismatched execution surfaces and missing ADR/approval links are blocking errors; capability and actual state verification precede mutation.

## Human review

A result cannot be passed without matching observed setup/operation identities/counts, completed/valid toolpaths, no blocking errors, and Enrique's recorded approval and simulation evidence. Warnings must be reviewed. For each Fusion integration milestone Enrique must inspect, at minimum: target body, setup orientation, WCS origin, stock definition, tool/holder, operation geometry, heights, linking/entry behavior, generated toolpath, remaining stock where relevant, collisions/gouges where the available simulation supports them, and warnings.

## Cutting data

The system may calculate RPM/feed from approved source data and formulas, but it may not invent source values such as surface speed, chip load, axial/radial depth or engagement. Approved source/provenance must be stored with the configuration.

## Error handling

Production code must not suppress exceptions with `except: pass`. Compatibility fallbacks must be explicit, tested and recorded. Unsupported API versions must produce a compatibility error rather than guess.

## Future NC boundary

A later ADR must explicitly define machine, controller, postprocessor, work offsets, test environment and approval gates before NC generation can enter scope.
