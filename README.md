# AI Pharma Audit, Execution Record and Approval Lab

By Aventure Cloud

Companion lab for AI in Pharma 2027, Part 3. Append-only hash-chained audit trail, execution records with approved-source checks, seven-item approval records, e-signature meaning checks, role access, and bypass recording.

NorthHarvest Biologics is a fictional company. Everything runs offline with the Python standard library only. No real product, patient, batch, or company data is used.

## Run

```bash
python3 demo.py
python3 eval_gate.py
~/.local/bin/uv run --with pytest python -m pytest -q
```

(`demo.py` and `eval_gate.py` expect `src` on the path; run with `PYTHONPATH=src python3 demo.py` if needed. The pytest configuration in `pyproject.toml` sets the path for tests.)

## Honest limits

- This is a learning model of regulatory ideas, not legal advice and not a compliance determination.
- Draft regulatory texts can change; check the current adopted text before any real decision.
- Nothing here is a validated GxP system, and nothing is deployed.
- Figures in the companion document are reported claims, not measurements from this lab.
