import pytest
from audit_execution_approval import *
def full_approval(**kw):
    d=dict(what_reviewed="v1",what_produced_it="m2/p5/s3",uncertainty="one flag",
           who_approved="J. Reviewer",decision="accepted",signature_meaning="approval")
    d.update(kw); return ApprovalRecord(**d)
def test_audit_chain_valid():
    t=AuditTrail(); t.append("u","t1","create","R1"); t.append("u","t2","modify","R1",old="a",new="b")
    assert t.verify_chain() and len(t.entries)==2
def test_audit_tamper_detected():
    t=AuditTrail(); t.append("u","t1","create","R1",new="a"); t.entries[0]["new"]="tampered"
    assert not t.verify_chain()
def test_audit_bad_action_rejected():
    with pytest.raises(ValueError): AuditTrail().append("u","t","overwrite","R1")
def test_execution_record_missing_parts():
    r=ExecutionRecord("r1",owner=""); assert "owner" in r.missing() and "evidence" in r.missing()
def test_only_approved_sources():
    r=ExecutionRecord("r1","o",approved_sources=("a","b"),evidence=("e",),draft="d")
    assert r.uses_only_approved(["a"]) and not r.uses_only_approved(["a","secret"])
def test_approval_seven_items():
    assert len(APPROVAL_ITEMS)==7 and full_approval().complete()
@pytest.mark.parametrize("field_name",["what_reviewed","what_produced_it","uncertainty","who_approved","decision","signature_meaning"])
def test_each_approval_item_required(field_name):
    assert field_name in full_approval(**{field_name:""}).missing()
def test_override_reason_required_only_when_override():
    assert full_approval().complete()
    assert "override_reason" in full_approval(override_happened=True).missing()
    assert full_approval(override_happened=True,override_reason="source checked by hand").complete()
def test_esignature_needs_name_time_meaning():
    assert ESignature("J. Reviewer","2027-01-05T10:00","approval").valid()
    assert not ESignature("J. Reviewer","2027-01-05T10:00","").valid()
    assert not ESignature("","2027-01-05T10:00","approval").valid()
    assert not ESignature("J. Reviewer","","approval").valid()
def test_esignature_meaning_must_be_recognised():
    assert not ESignature("J. Reviewer","t","clicked").valid()
def test_hitl_alone_is_not_expert_approval():
    assert not expert_approval_established(ApprovalRecord(),ESignature("J","t","approval"))
    assert expert_approval_established(full_approval(),ESignature("J","t","approval"))
def test_access_control_roles():
    assert can("approver","approve") and not can("viewer","approve") and not can("runner","change")
    assert can("changer","change") and not can("nobody","view")
def test_silent_bypass_not_ok():
    assert not WorkflowRun("r",approval_bypassed=True).bypass_ok()
    assert WorkflowRun("r",approval_bypassed=True,bypass_recorded=True,bypass_reason="urgent, QA notified").bypass_ok()
    assert WorkflowRun("r").bypass_ok()
