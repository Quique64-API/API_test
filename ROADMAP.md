# Roadmap

## Foundation

Create project instructions, ADRs, schemas, validation rules, runbooks, prompts, test structure and legacy inventory. No new CAM behavior.

## Milestone one — Deterministic facing

Inputs are explicit. Produce one milling setup and one facing operation using the sole approved local Fusion Python surface under ADR-0002. Generate and validate the toolpath. Record structured evidence and human simulation review. No NC.

## Milestone two — Four-operation benchmark

Only after milestone one acceptance and approved next handoff, use the same versioned benchmark part and controlled inputs. Expand to exactly one setup and Face → Pocket → Drill → Contour. Preserve explicit tool selection, operation order and validation.

## Geometry and recognition

Research can proceed separately from milestone one without becoming an execution dependency. Extract pure geometry descriptors, update hole recognition to current APIs, recognize holes/pockets as candidate features, and keep feature recognition separate from machining-strategy approval.

## Tooling and machining physics

Separate approved cutting-data sources from deterministic calculations. Add machine limits, tool/holder identity, engagement and provenance. No AI-invented feeds/speeds.

## Generalization

Run against controlled geometric variants, reject unsupported geometry deterministically, and add planning rules only after benchmarks prove each new capability.

## Turning

Revisit legacy turning work as a separate pipeline after the milling path is stable.

## Compute backend

Desktop MCP research can characterize observed capabilities but cannot execute V1 CAM. Consider MCP or Fusion Compute execution only after the local backend satisfies the same contract and acceptance tests and a new accepted scope/architecture decision explicitly permits it.
