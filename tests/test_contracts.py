"""Synthetic contract tests only: no actual Fusion, machining or review evidence."""
import copy
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from contract_checks import (bundle_errors, candidate_dispatch_errors, canonical_sha256, domain_errors, load_json,
                             planned_operations, schema_errors)


def example(name):
    return load_json(ROOT / "examples" / f"{name}.example.json")


def synthetic_pointer(name):
    # Artificial fingerprint, intentionally not a real evidence file.
    return {"path": f"SYNTHETIC-TEST/{name}.json", "sha256": canonical_sha256({"synthetic": name})}


def fixture_bundle(milestone="milestone_1", prior=None):
    """Positive-path schema fixture using synthetic identifiers and proof claims.

    Never persist this as a run or send it to an execution adapter.
    """
    j = example("job")
    j["intent"] = "execution_candidate"
    j["milestone"] = milestone
    j["model"]["fixture_sha256"] = synthetic_pointer("fixture")["sha256"]
    j["setup"]["stock"]["placement"]["min_corner_mm"] = [0, 0, 0]
    j["machine"] = {"status": "specified", "id": "SYNTHETIC_MACHINE"}
    j["material"] = {"status": "specified", "id": "SYNTHETIC_MATERIAL"}
    j["tools"][0]["holder"] = {"status": "specified", "id": "SYNTHETIC_HOLDER"}
    j["operations"][0]["parameter_source"] = {"status": "specified", "kind": "template_snapshot", "source": synthetic_pointer("parameters")}
    if milestone == "milestone_2":
        for strategy in ("pocket", "drill", "contour"):
            op = copy.deepcopy(j["operations"][0])
            op.update(id=strategy, strategy=strategy)
            j["operations"].append(op)
    h = example("handoff")
    h.update(kind="implementation", implementation_milestone=milestone,
             accepted_adr_ids=["ADR-0001", "ADR-0002", "ADR-0003"], status="approved",
             execution_surface="fusion_local_python",
             scope="SYNTHETIC TEST ONLY", approval={"owner":"Enrique","approved":True,"date":"2026-12-17"})
    p = example("plan")
    p.update(job_sha256=canonical_sha256(j), job_intent=j["intent"], milestone=milestone,
             status="ready", execution_surface="fusion_local_python", model=copy.deepcopy(j["model"]), setup=copy.deepcopy(j["setup"]),
             operations=planned_operations(j), blocking_errors=[])
    p["preflight"]["status"] = "verified"
    p["preflight"]["checks"] = {k: synthetic_pointer(k) for k in p["preflight"]["checks"]}
    p["preflight"]["implementation_handoff"] = {"path":"SYNTHETIC-TEST/handoff.json","sha256":canonical_sha256(h)}
    if prior is not None:
        p["preflight"]["milestone_1_acceptance"] = {"path":"SYNTHETIC-TEST/prior.json","sha256":canonical_sha256(prior)}
    r = example("result")
    r.update(job_sha256=canonical_sha256(j), plan_sha256=canonical_sha256(p), milestone=milestone,
             fixture_sha256=j["model"]["fixture_sha256"], status="passed")
    r["environment"] = {"git_commit":"0"*40, "execution_surface":"fusion_local_python",
                        "fusion_version":"SYNTHETIC_VERSION", "capability_evidence":p["preflight"]["checks"]["fusion_capabilities"]}
    r["cam"].update(setup_count=1, expected_operations=len(j["operations"]), generated_operations=len(j["operations"]),
                    observed_operations=copy.deepcopy(p["operations"]), setup_evidence=synthetic_pointer("setup"),
                    toolpath_evidence=synthetic_pointer("path"), toolpath_generation_completed=True, toolpath_valid=True,
                    errors=[])
    r["human_review"] = {"reviewer":"Enrique","status":"approved","date":"2026-12-17",
                         "notes":"SYNTHETIC TEST ONLY; no review occurred.", "simulation_evidence":synthetic_pointer("simulation")}
    return j, p, r, h


class ContractTests(unittest.TestCase):
    def test_all_examples_valid(self):
        for kind in ("job", "plan", "result", "handoff"):
            with self.subTest(kind=kind):
                self.assertEqual(schema_errors(kind, example(kind)), [])
        self.assertEqual(bundle_errors(example("job"), example("plan"), example("result")), [])

    def test_m1_synthetic_positive(self):
        j,p,r,h=fixture_bundle()
        self.assertEqual(bundle_errors(j,p,r,handoff=h), [])

    def test_m2_synthetic_positive(self):
        _,_,prior,_=fixture_bundle()
        j,p,r,h=fixture_bundle("milestone_2",prior)
        self.assertEqual(bundle_errors(j,p,r,handoff=h,prior_result=prior), [])

    def test_job_scope_and_required_inputs(self):
        cases = {
            "pocket in M1": lambda j: j["operations"][0].update(strategy="pocket"),
            "two operations": lambda j: j["operations"].append(copy.deepcopy(j["operations"][0])),
            "turning": lambda j: j["operations"][0].update(strategy="turn"),
            "missing WCS": lambda j: j["setup"].pop("wcs"),
            "missing stock placement": lambda j: j["setup"]["stock"].pop("placement"),
            "unknown stock location": lambda j: j["setup"]["stock"]["placement"].update(min_corner_mm=None),
            "negative stock": lambda j: j["setup"]["stock"].update(x_mm=-1),
            "unknown fixture revision": lambda j: j["model"].update(fixture_sha256=None),
            "allow NC": lambda j: j["safety"].update(allow_post=True),
            "allow machine": lambda j: j["safety"].update(allow_machine_execution=True),
            "blank body": lambda j: j["model"].update(body_name=" "),
            "blank tool": lambda j: j["tools"][0].update(tool_id=" "),
            "missing machine": lambda j: j.pop("machine"),
            "missing material": lambda j: j.pop("material"),
            "missing holder": lambda j: j["tools"][0].pop("holder"),
            "unknown machine": lambda j: j.update(machine={"status":"unknown","reason":"unknown"}),
            "unknown material": lambda j: j.update(material={"status":"unknown","reason":"unknown"}),
            "unknown holder": lambda j: j["tools"][0].update(holder={"status":"unknown","reason":"unknown"}),
            "unknown source": lambda j: j["operations"][0].update(parameter_source={"status":"unknown","reason":"unknown"}),
            "bad units": lambda j: j["units"].update(length="inch"),
            "no units": lambda j: j.pop("units"),
            "nonfinite": lambda j: j["setup"]["stock"].update(x_mm=float("inf")),
        }
        for name, mutate in cases.items():
            with self.subTest(test=name):
                j,_,_,_=fixture_bundle()
                mutate(j)
                self.assertTrue(schema_errors("job",j))

    def test_m2_wrong_order_or_count(self):
        _,_,prior,_=fixture_bundle()
        j,_,_,_=fixture_bundle("milestone_2",prior)
        j["operations"][1],j["operations"][2]=j["operations"][2],j["operations"][1]
        self.assertTrue(schema_errors("job",j))
        j["operations"].pop()
        self.assertTrue(schema_errors("job",j))

    def test_domain_tool_refs(self):
        j,_,_,_=fixture_bundle()
        j["operations"][0]["tool_ref"]="other"
        self.assertIn("UNRESOLVED_TOOL_REF",{e["code"] for e in domain_errors(j)})

    def test_duplicate_id(self):
        _,_,prior,_=fixture_bundle()
        j,_,_,_=fixture_bundle("milestone_2",prior)
        j["operations"][1]["id"]=j["operations"][0]["id"]
        self.assertIn("DUPLICATE_OPERATION_ID",{e["code"] for e in domain_errors(j)})

    def test_duplicate_tool_ref(self):
        _,_,prior,_=fixture_bundle()
        j,_,_,_=fixture_bundle("milestone_2",prior)
        j["tools"].append(copy.deepcopy(j["tools"][0]))
        self.assertIn("DUPLICATE_TOOL_REF",{e["code"] for e in domain_errors(j)})

    def test_unapproved_applicability_rule(self):
        j,_,_,_=fixture_bundle()
        j["machine"]={"status":"not_applicable","rule_id":"UNAPPROVED","rationale":"synthetic",
                      "approval_evidence":synthetic_pointer("unapproved")}
        self.assertEqual(schema_errors("job",j),[])
        self.assertIn("APPLICABILITY_RULE_UNVERIFIED",{e["code"] for e in domain_errors(j)})

    def test_plan_guards(self):
        cases = {
            "ready empty":lambda p:p.update(operations=[]),
            "ready errors":lambda p:p.update(blocking_errors=[{"code":"ERR","message":"error"}]),
            "ready illustrative":lambda p:p.update(job_intent="illustrative"),
            "no units":lambda p:p.pop("units"),
            "wrong sequence":lambda p:p["operations"][0].update(sequence=2),
            "unverified preflight":lambda p:p["preflight"].update(status="not_run"),
            "unknown tool evidence":lambda p:p["preflight"]["checks"].update(tool_holder_identity=None),
            "no approval pointer":lambda p:p["preflight"].update(implementation_handoff=None),
        }
        for name,mutate in cases.items():
            with self.subTest(test=name):
                _,p,_,_=fixture_bundle()
                mutate(p)
                self.assertTrue(schema_errors("plan",p))
        p=example("plan")
        p["blocking_errors"]=[]
        self.assertTrue(schema_errors("plan",p))

    def test_result_guards(self):
        cases = {
            "pending review":lambda r:r["human_review"].update(status="pending",reviewer=None,date=None,simulation_evidence=None),
            "rejected review":lambda r:r["human_review"].update(status="rejected"),
            "no setup":lambda r:r["cam"].update(setup_count=0),
            "wrong operation count":lambda r:r["cam"].update(generated_operations=0),
            "wrong operation order":lambda r:r["cam"]["observed_operations"][0].update(sequence=2),
            "invalid toolpath":lambda r:r["cam"].update(toolpath_valid=False),
            "incomplete toolpath":lambda r:r["cam"].update(toolpath_generation_completed=False),
            "errors":lambda r:r["cam"].update(errors=[{"code":"ERR","message":"error"}]),
            "missing Fusion version":lambda r:r["environment"].update(fusion_version=None),
            "compute":lambda r:r["environment"].update(execution_surface="fusion_compute"),
            "missing evidence":lambda r:r["cam"].update(toolpath_evidence=None),
            "NC":lambda r:r["safety"].update(post_processed=True),
            "machine":lambda r:r["safety"].update(machine_executed=True),
            "missing review artifact":lambda r:r["human_review"].update(simulation_evidence=None),
            "wrong reviewer":lambda r:r["human_review"].update(reviewer="OTHER"),
        }
        for name,mutate in cases.items():
            with self.subTest(test=name):
                _,_,r,_=fixture_bundle()
                mutate(r)
                self.assertTrue(schema_errors("result",r))

    def test_job_and_plan_fingerprints(self):
        j,p,r,h=fixture_bundle()
        p["job_sha256"]="f"*64
        self.assertIn("JOB_FINGERPRINT_MISMATCH",{e["code"] for e in bundle_errors(j,p,r,handoff=h)})
        j,p,r,h=fixture_bundle()
        r["plan_sha256"]="f"*64
        self.assertIn("PLAN_FINGERPRINT_MISMATCH",{e["code"] for e in bundle_errors(j,p,r,handoff=h)})

    def test_plan_operation_identity(self):
        j,p,_,h=fixture_bundle()
        p["operations"][0]["tool_ref"]="other"
        self.assertIn("PLAN_OPERATIONS_MISMATCH",{e["code"] for e in bundle_errors(j,p,handoff=h)})

    def test_result_operation_identity(self):
        j,p,r,h=fixture_bundle()
        r["cam"]["observed_operations"][0]["template_id"]="other"
        self.assertIn("RESULT_OPERATIONS_MISMATCH",{e["code"] for e in bundle_errors(j,p,r,handoff=h)})

    def test_handoff_required_and_approved(self):
        j,p,r,h=fixture_bundle()
        self.assertIn("HANDOFF_MISSING",{e["code"] for e in bundle_errors(j,p,r)})
        h["status"]="review_required"
        h["approval"]={"owner":"Enrique","approved":False,"date":None}
        p["preflight"]["implementation_handoff"]["sha256"]=canonical_sha256(h)
        self.assertIn("HANDOFF_NOT_APPROVED",{e["code"] for e in bundle_errors(j,p,handoff=h)})

    def test_handoff_approval_consistency(self):
        h=example("handoff")
        h["status"]="approved"
        self.assertTrue(schema_errors("handoff",h))

    def test_ready_plan_surface_gate(self):
        for surface in ("fusion_local_mcp", "fusion_compute", "fusion_data_mcp", None, "unknown"):
            with self.subTest(surface=surface):
                _,p,_,_=fixture_bundle()
                p["execution_surface"] = surface
                self.assertTrue(schema_errors("plan", p))
        _,p,_,_=fixture_bundle()
        p.pop("execution_surface")
        self.assertTrue(schema_errors("plan",p))

    def test_all_implementation_adrs_required(self):
        for adr in ("ADR-0001", "ADR-0002", "ADR-0003"):
            with self.subTest(adr=adr):
                j,p,_,h=fixture_bundle()
                h["accepted_adr_ids"].remove(adr)
                p["preflight"]["implementation_handoff"]["sha256"]=canonical_sha256(h)
                self.assertTrue(schema_errors("handoff",h))
                self.assertTrue(bundle_errors(j,p,handoff=h))
                self.assertTrue(candidate_dispatch_errors(j,p,"fusion_local_python",handoff=h))

    def test_handoff_surface_and_research_separation(self):
        for surface in ("fusion_local_mcp","fusion_compute","fusion_data_mcp",None):
            with self.subTest(surface=surface):
                j,p,_,h=fixture_bundle()
                h["execution_surface"]=surface
                p["preflight"]["implementation_handoff"]["sha256"]=canonical_sha256(h)
                self.assertTrue(schema_errors("handoff",h))
                self.assertTrue(candidate_dispatch_errors(j,p,"fusion_local_python",handoff=h))
        h=example("handoff")
        h.update(status="approved",approval={"owner":"Enrique","approved":True,"date":"2026-12-17"})
        self.assertEqual(schema_errors("handoff",h),[])
        j,p,_,_=fixture_bundle()
        p["preflight"]["implementation_handoff"]["sha256"]=canonical_sha256(h)
        self.assertIn("HANDOFF_NOT_APPROVED",{e["code"] for e in candidate_dispatch_errors(j,p,"fusion_local_python",handoff=h)})
        h["execution_surface"]="fusion_local_python"
        self.assertTrue(schema_errors("handoff",h))

    def test_result_surface_all_attempted_states(self):
        for status in ("passed","awaiting_human_review","failed"):
            j,p,r,h=fixture_bundle()
            r["status"]=status
            if status != "passed":
                r["human_review"]={"status":"pending","reviewer":None,"date":None,"notes":"","simulation_evidence":None}
            if status == "failed":
                r["cam"]["errors"]=[{"code":"SYNTHETIC_FAILURE","message":"Synthetic failure"}]
            self.assertEqual(bundle_errors(j,p,r,handoff=h),[])
            for surface in ("fusion_local_mcp","fusion_compute","fusion_data_mcp",None,"unknown"):
                with self.subTest(status=status,surface=surface):
                    r["environment"]["execution_surface"]=surface
                    self.assertTrue(schema_errors("result",r))

    def test_blocked_surface_recording(self):
        j,p,r=example("job"),example("plan"),example("result")
        r["environment"]["execution_surface"]="fusion_local_mcp"
        self.assertTrue(schema_errors("result",r))
        r["environment"]["execution_surface"]="fusion_local_python"
        self.assertIn("EXECUTION_SURFACE_MISMATCH",{e["code"] for e in bundle_errors(j,p,r)})
        p["execution_surface"]="fusion_local_python"
        r["plan_sha256"]=canonical_sha256(p)
        self.assertEqual(bundle_errors(j,p,r),[])
        r["environment"]["execution_surface"]=None
        self.assertEqual(bundle_errors(j,p,r),[])

    def test_candidate_dispatch_rejects_wrong_runtime_or_blocked_plan(self):
        j,p,_,h=fixture_bundle()
        self.assertEqual(candidate_dispatch_errors(j,p,"fusion_local_python",handoff=h),[])
        for surface in ("fusion_local_mcp","fusion_compute","fusion_data_mcp",None,"unknown"):
            with self.subTest(surface=surface):
                codes={e["code"] for e in candidate_dispatch_errors(j,p,surface,handoff=h)}
                self.assertIn("UNSUPPORTED_EXECUTION_SURFACE",codes)
                self.assertIn("EXECUTION_SURFACE_MISMATCH",codes)
        self.assertIn("PLAN_NOT_READY",{e["code"] for e in candidate_dispatch_errors(example("job"),example("plan"),"fusion_local_python")})
        self.assertIn("HANDOFF_MISSING",{e["code"] for e in candidate_dispatch_errors(j,p,"fusion_local_python")})
        p["preflight"]["checks"]["fusion_capabilities"]=None
        self.assertTrue(candidate_dispatch_errors(j,p,"fusion_local_python",handoff=h))

    def test_candidate_dispatch_m2_requires_accepted_local_python_m1(self):
        _,_,prior,_=fixture_bundle()
        j,p,_,h=fixture_bundle("milestone_2",prior)
        self.assertEqual(candidate_dispatch_errors(j,p,"fusion_local_python",handoff=h,prior_result=prior),[])
        self.assertIn("MILESTONE_1_ACCEPTANCE_MISSING",{e["code"] for e in candidate_dispatch_errors(j,p,"fusion_local_python",handoff=h)})
        prior["environment"]["execution_surface"]="fusion_local_mcp"
        p["preflight"]["milestone_1_acceptance"]["sha256"]=canonical_sha256(prior)
        self.assertTrue(candidate_dispatch_errors(j,p,"fusion_local_python",handoff=h,prior_result=prior))

    def test_attempted_result_capabilities_match_plan(self):
        j,p,r,h=fixture_bundle()
        r["environment"]["capability_evidence"]=synthetic_pointer("different-capabilities")
        self.assertIn("CAPABILITY_EVIDENCE_MISMATCH",{e["code"] for e in bundle_errors(j,p,r,handoff=h)})

    def test_old_contract_versions_rejected(self):
        for kind in ("job","plan","result","handoff"):
            with self.subTest(kind=kind):
                d=example(kind)
                d["schema_version"]="0.2.0"
                self.assertTrue(schema_errors(kind,d))

    def test_m2_prior_acceptance(self):
        _,_,prior,_=fixture_bundle()
        j,p,r,h=fixture_bundle("milestone_2",prior)
        self.assertIn("MILESTONE_1_ACCEPTANCE_MISSING",{e["code"] for e in bundle_errors(j,p,r,handoff=h)})
        prior["fixture_sha256"]="f"*64
        p["preflight"]["milestone_1_acceptance"]["sha256"]=canonical_sha256(prior)
        self.assertIn("MILESTONE_1_NOT_ACCEPTED",{e["code"] for e in bundle_errors(j,p,handoff=h,prior_result=prior)})

    def test_blocked_result_cannot_claim_execution(self):
        r=example("result")
        r["cam"]["setup_count"]=1
        self.assertTrue(schema_errors("result",r))

    def test_awaiting_review_and_rejected_review(self):
        j,p,r,h=fixture_bundle()
        r["status"]="awaiting_human_review"
        r["human_review"]={"status":"pending","reviewer":None,"date":None,"notes":"","simulation_evidence":None}
        self.assertEqual(bundle_errors(j,p,r,handoff=h),[])
        r["status"]="failed"
        r["human_review"]={"status":"rejected","reviewer":"Enrique","date":"2026-12-17","notes":"SYNTHETIC", "simulation_evidence":synthetic_pointer("review")}
        r["cam"]["errors"]=[{"code":"REVIEW_REJECTED","message":"Synthetic review rejected"}]
        self.assertEqual(bundle_errors(j,p,r,handoff=h),[])


if __name__ == "__main__":
    unittest.main()
