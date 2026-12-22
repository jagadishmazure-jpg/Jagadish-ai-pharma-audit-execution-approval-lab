"""Audit trail, execution record, and expert-approval logic (fictional company).

NorthHarvest Biologics is fictional. Offline, deterministic, standard library only.
Learning model of record-keeping controls; not legal advice and not a validated
GxP system. A real system needs validation under the site quality system.
"""
import hashlib, json
from dataclasses import dataclass, field

ROLES=("runner","changer","approver","viewer")
PERMISSIONS={"runner":{"run","view"},"changer":{"change","view"},
             "approver":{"approve","view"},"viewer":{"view"}}

def can(role, action):
    return action in PERMISSIONS.get(str(role).strip().lower(), set())

@dataclass
class AuditTrail:
    """Who created, changed, or deleted a record, and when. Append-only here,
    hash-chained so silent edits are detectable in this learning model."""
    entries:list=field(default_factory=list)
    def append(self,user,timestamp,action,record_id,old="",new=""):
        if action not in ("create","modify","delete"): raise ValueError("action must create/modify/delete")
        prev=self.entries[-1]["hash"] if self.entries else "GENESIS"
        body={"user":user,"timestamp":timestamp,"action":action,"record_id":record_id,
              "old":old,"new":new,"prev":prev}
        body["hash"]=hashlib.sha256(json.dumps(body,sort_keys=True).encode()).hexdigest()[:16]
        self.entries.append(body); return body
    def verify_chain(self):
        prev="GENESIS"
        for e in self.entries:
            body={k:e[k] for k in ("user","timestamp","action","record_id","old","new","prev")}
            if e["prev"]!=prev: return False
            if hashlib.sha256(json.dumps(body,sort_keys=True).encode()).hexdigest()[:16]!=e["hash"]: return False
            prev=e["hash"]
        return True

@dataclass
class ExecutionRecord:
    """How a result was produced: sources, evidence, rules, uncertainty, draft."""
    run_id:str; owner:str; approved_sources:tuple=(); evidence:tuple=(); rules:tuple=()
    uncertainty:tuple=(); draft:str=""; review:str=""; approval:str=""
    def missing(self):
        m=[]
        if not self.owner.strip(): m.append("owner")
        if not self.approved_sources: m.append("approved_sources")
        if not self.evidence: m.append("evidence")
        if not self.draft.strip(): m.append("draft")
        return tuple(m)
    def uses_only_approved(self,used_sources):
        return set(used_sources)<=set(self.approved_sources)

APPROVAL_ITEMS=("what_reviewed","what_produced_it","uncertainty","who_approved",
                "decision","override_reason","signature_meaning")

@dataclass
class ApprovalRecord:
    what_reviewed:str=""; what_produced_it:str=""; uncertainty:str=""; who_approved:str=""
    decision:str=""; override_reason:str=""; signature_meaning:str=""
    override_happened:bool=False
    def missing(self):
        m=[i for i in APPROVAL_ITEMS if i!="override_reason" and not str(getattr(self,i)).strip()]
        if self.override_happened and not self.override_reason.strip(): m.append("override_reason")
        return tuple(m)
    def complete(self): return not self.missing()

@dataclass(frozen=True)
class ESignature:
    printed_name:str; signed_at:str; meaning:str
    def valid(self):
        return bool(self.printed_name.strip() and self.signed_at.strip()
                    and self.meaning.strip().lower() in ("review","approval","responsibility","authorship"))

def expert_approval_established(approval, signature):
    """A person in the loop is not the same as a named expert approval."""
    return approval.complete() and signature.valid()

@dataclass
class WorkflowRun:
    run_id:str; approval_bypassed:bool=False; bypass_recorded:bool=False; bypass_reason:str=""
    def bypass_ok(self):
        # A bypass that can happen silently is not a control.
        return (not self.approval_bypassed) or (self.bypass_recorded and bool(self.bypass_reason.strip()))
