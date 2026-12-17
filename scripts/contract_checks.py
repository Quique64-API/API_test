"""Pure Sprint-0 contract checks. NOT a CAM executor or a Fusion preflight.

A valid bundle establishes internal consistency only. Evidence content, applicability
approval, actual Fusion state and the approved implementation decision must be
verified by the separate human-supervised read-only preflight. No adsk imports.
"""
import hashlib
import json
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]
V1_EXECUTION_SURFACE = "fusion_local_python"
REQUIRED_IMPLEMENTATION_ADRS = frozenset({"ADR-0001", "ADR-0002", "ADR-0003"})


def error(code, message, field):
    return {"code": code, "message": message, "field": field}


def canonical_sha256(data):
    """Pack v0.3.0 Python-canonical JSON bytes, not the on-disk pretty JSON."""
    return hashlib.sha256(json.dumps(data, sort_keys=True, separators=(",", ":"),
                                     ensure_ascii=False, allow_nan=False).encode("utf-8")).hexdigest()


def load_json(path):
    def reject_constant(s):
        raise ValueError(f"Nonfinite JSON constant: {s}")
    def reject_duplicate(pairs):
        out = {}
        for k, v in pairs:
            if k in out:
                raise ValueError(f"Duplicate JSON property: {k}")
            out[k] = v
        return out
    data = json.loads(Path(path).read_text(encoding="utf-8"),
                      parse_constant=reject_constant, object_pairs_hook=reject_duplicate)
    canonical_sha256(data)  # also catches numeric overflow, e.g. 1e999
    return data


def schema_errors(kind, data):
    schema = load_json(ROOT / "contracts" / f"{kind}.schema.json")
    try:
        canonical_sha256(data)
    except (ValueError, TypeError) as exc:
        return [error("INVALID_JSON_VALUE", str(exc), kind)]
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    return [error("SCHEMA_INVALID", e.message,
                  kind + ("/" + "/".join(str(p) for p in e.absolute_path) if e.absolute_path else ""))
            for e in validator.iter_errors(data)]


def domain_errors(job):
    """Validate identity references; an illustrative job is valid only as an example."""
    errors = schema_errors("job", job)
    if errors:
        return errors
    tools = [t["tool_ref"] for t in job["tools"]]
    ids = [o["id"] for o in job["operations"]]
    used = {o["tool_ref"] for o in job["operations"]}
    if len(set(tools)) != len(tools):
        errors.append(error("DUPLICATE_TOOL_REF", "Tool references must be unique.", "job/tools"))
    if len(set(ids)) != len(ids):
        errors.append(error("DUPLICATE_OPERATION_ID", "Operation IDs must be unique.", "job/operations"))
    if not used <= set(tools):
        errors.append(error("UNRESOLVED_TOOL_REF", "An operation references an undeclared tool.", "job/operations"))
    if set(tools) - used:
        errors.append(error("UNUSED_TOOL_REF", "The controlled benchmark job must declare only used tools.", "job/tools"))
    # No applicability exceptions have been approved. A future accepted rule and
    # validator change must establish applicability before a real ready plan.
    if job["intent"] == "execution_candidate":
        for name, value in [("machine", job["machine"]), ("material", job["material"]),
                            *[(f"tools/{i}/holder", t["holder"]) for i, t in enumerate(job["tools"])]]:
            if value["status"] == "not_applicable":
                errors.append(error("APPLICABILITY_RULE_UNVERIFIED",
                                    "No applicability exception is accepted in this pack.", f"job/{name}"))
    return errors


def planned_operations(job):
    return [{"sequence": i, **operation} for i, operation in enumerate(job["operations"], 1)]


def bundle_errors(job, plan, result=None, *, handoff=None, prior_result=None):
    """Check shapes, fingerprints, identities, linked approval artifacts and state.

    Handoff/prior_result must be actual parsed JSON documents if a ready plan is
    being assessed. All other evidence pointers still need byte/content and
    physical-state verification by the future Fusion preflight implementation.
    A zero-error return MUST NOT be used as permission to mutate CAM.
    """
    errors = domain_errors(job) + schema_errors("plan", plan)
    if result is not None:
        errors += schema_errors("result", result)
    if errors:
        return errors

    def require(ok, code, message, field):
        if not ok:
            errors.append(error(code, message, field))

    for key in ("job_id", "milestone", "units", "model", "setup"):
        require(plan[key] == job[key], "PLAN_JOB_MISMATCH", f"Plan {key} differs from job.", f"plan/{key}")
    require(plan["job_intent"] == job["intent"], "PLAN_JOB_MISMATCH", "Job intent differs.", "plan/job_intent")
    require(plan["job_sha256"] == canonical_sha256(job), "JOB_FINGERPRINT_MISMATCH", "Job fingerprint differs.", "plan/job_sha256")
    if plan["status"] == "ready":
        require(job["intent"] == "execution_candidate", "ILLUSTRATIVE_JOB", "Illustrative jobs cannot be ready.", "job/intent")
        require(plan["operations"] == planned_operations(job), "PLAN_OPERATIONS_MISMATCH",
                "Plan must preserve exact ordered job operations and parameter sources.", "plan/operations")
        if handoff is None:
            errors.append(error("HANDOFF_MISSING", "Ready plan requires the actual approved implementation handoff JSON.", "plan/preflight/implementation_handoff"))
        else:
            he = schema_errors("handoff", handoff)
            errors.extend(he)
            if not he:
                require(handoff["status"] == "approved" and handoff["kind"] == "implementation"
                        and handoff["approval"]["approved"] is True
                        and handoff["implementation_milestone"] == job["milestone"]
                        and REQUIRED_IMPLEMENTATION_ADRS <= set(handoff["accepted_adr_ids"]),
                        "HANDOFF_NOT_APPROVED", "Handoff must approve implementation for this milestone.", "handoff")
                require(handoff["execution_surface"] == plan["execution_surface"] == V1_EXECUTION_SURFACE,
                        "EXECUTION_SURFACE_MISMATCH", "Implementation handoff and ready plan must select local Python.", "handoff/execution_surface")
                require(plan["preflight"]["implementation_handoff"]["sha256"] == canonical_sha256(handoff),
                        "HANDOFF_FINGERPRINT_MISMATCH", "Handoff fingerprint differs.", "plan/preflight/implementation_handoff")
        if job["milestone"] == "milestone_2":
            if prior_result is None:
                errors.append(error("MILESTONE_1_ACCEPTANCE_MISSING", "Milestone 2 requires an accepted milestone 1 result.", "plan/preflight/milestone_1_acceptance"))
            else:
                pe = schema_errors("result", prior_result)
                errors.extend(pe)
                if not pe:
                    require(prior_result["milestone"] == "milestone_1" and prior_result["status"] == "passed"
                            and prior_result["fixture_sha256"] == job["model"]["fixture_sha256"],
                            "MILESTONE_1_NOT_ACCEPTED", "Prior result must pass for the same fixture.", "prior_result")
                    require(plan["preflight"]["milestone_1_acceptance"]["sha256"] == canonical_sha256(prior_result),
                            "PRIOR_RESULT_FINGERPRINT_MISMATCH", "Milestone 1 result fingerprint differs.", "plan/preflight/milestone_1_acceptance")

    if result is not None:
        for key in ("job_id", "milestone", "units", "job_sha256", "plan_id"):
            require(result[key] == plan[key], "RESULT_PLAN_MISMATCH", f"Result {key} differs from plan.", f"result/{key}")
        require(result["fixture_sha256"] == job["model"]["fixture_sha256"], "FIXTURE_FINGERPRINT_MISMATCH",
                "Result fixture fingerprint differs.", "result/fixture_sha256")
        require(result["plan_sha256"] == canonical_sha256(plan), "PLAN_FINGERPRINT_MISMATCH", "Result plan fingerprint differs.", "result/plan_sha256")
        cam = result["cam"]
        require(cam["expected_operations"] == len(job["operations"]), "EXPECTED_COUNT_MISMATCH", "Expected count differs from job.", "result/cam/expected_operations")
        require(cam["generated_operations"] == len(cam["observed_operations"]), "OBSERVED_COUNT_MISMATCH", "Generated count differs from observed operations.", "result/cam/generated_operations")
        actual_surface = result["environment"]["execution_surface"]
        require(actual_surface is None or actual_surface == plan["execution_surface"],
                "EXECUTION_SURFACE_MISMATCH", "Recorded execution surface differs from selected plan surface.", "result/environment/execution_surface")
        if result["status"] == "blocked":
            require(plan["status"] == "blocked", "INVALID_STATE_TRANSITION", "Blocked result requires blocked preflight/plan; use failed after execution begins.", "result/status")
        else:
            require(plan["status"] == "ready", "INVALID_STATE_TRANSITION", "Attempted execution requires a ready plan.", "result/status")
            if plan["status"] == "ready":
                require(result["environment"]["capability_evidence"] == plan["preflight"]["checks"]["fusion_capabilities"],
                        "CAPABILITY_EVIDENCE_MISMATCH", "Result must reference the verified capability evidence.", "result/environment/capability_evidence")
        if result["status"] in ("awaiting_human_review", "passed"):
            require(cam["observed_operations"] == plan["operations"], "RESULT_OPERATIONS_MISMATCH",
                    "Successful result must match exact ordered plan operations.", "result/cam/observed_operations")
    return errors


def candidate_dispatch_errors(job, plan, requested_surface, *, handoff=None, prior_result=None):
    """Pure pre-dispatch rejection gate; DOES NOT authorize or dispatch CAM.

    Even a zero-error response requires actual read-only preflight, verified
    handoff/evidence content and freshness, operator approval and compatibility.
    Never fall back to a different surface if the reference adapter is unavailable.
    """
    errors = bundle_errors(job, plan, handoff=handoff, prior_result=prior_result)
    if requested_surface != V1_EXECUTION_SURFACE:
        errors.append(error("UNSUPPORTED_EXECUTION_SURFACE",
                            "Only fusion_local_python may execute V1 CAM.",
                            "execution_surface"))
    # Inspect only a schema-valid plan; malformed input is already rejected.
    if not schema_errors("plan", plan):
        if plan["status"] != "ready":
            errors.append(error("PLAN_NOT_READY", "Blocked plans cannot be dispatched.", "plan/status"))
        if plan["execution_surface"] != requested_surface:
            errors.append(error("EXECUTION_SURFACE_MISMATCH",
                                "Requested surface does not match the plan.", "plan/execution_surface"))
    return errors
