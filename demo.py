from audit_execution_approval import *
print("NorthHarvest Biologics (fictional) - audit / execution / approval demo")
trail=AuditTrail()
trail.append("a.quality","2027-01-05T09:00:00","create","DEV-1042",new="draft")
trail.append("a.quality","2027-01-05T09:20:00","modify","DEV-1042",old="draft",new="in review")
print("audit entries:",len(trail.entries),"chain valid:",trail.verify_chain())
rec=ExecutionRecord("run-7",owner="quality-team",approved_sources=("batch-record","lab-report"),
    evidence=("BR p.12 yield","lab result 44"),rules=("flag missing fields",),
    uncertainty=("one illegible entry flagged",),draft="Investigation evidence summary v1")
print("execution missing:",rec.missing(),"only approved sources:",rec.uses_only_approved(["batch-record"]))
print("unapproved source blocked:",not rec.uses_only_approved(["personal-notebook"]))
appr=ApprovalRecord(what_reviewed="summary v1",what_produced_it="model m2, prompt p5, schema s3",
    uncertainty="one flagged entry",who_approved="J. Reviewer (qualified reviewer)",
    decision="accepted with correction",signature_meaning="approval")
sig=ESignature("J. Reviewer","2027-01-05T10:00:00","approval")
print("approval complete:",appr.complete(),"expert approval established:",expert_approval_established(appr,sig))
print("can approver approve:",can("approver","approve"),"| can viewer approve:",can("viewer","approve"))
