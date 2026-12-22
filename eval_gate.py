"""Eval gate: bypass and reject paths must fail closed."""
from audit_execution_approval import *
checks=[]
def check(name,cond): checks.append((name,bool(cond))); print(("PASS" if cond else "FAIL"),name)
t=AuditTrail(); t.append("u","t1","create","R1",new="a"); t.entries[0]["new"]="edited silently"
check("silent audit edit detected", not t.verify_chain())
r=ExecutionRecord("r1","o",approved_sources=("a",),evidence=("e",),draft="d")
check("unapproved source rejected", not r.uses_only_approved(["outside"]))
check("incomplete approval rejected", not ApprovalRecord(who_approved="J").complete())
check("signature without meaning rejected", not ESignature("J","t","").valid())
check("viewer cannot approve", not can("viewer","approve"))
check("silent approval bypass rejected", not WorkflowRun("r",approval_bypassed=True).bypass_ok())
check("complete approval accepted", ApprovalRecord("v1","m/p/s","flag","J","accepted","","approval").complete())
raise SystemExit(0 if all(v for _,v in checks) else 1)
