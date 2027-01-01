# Reconcile an interrupted workload

```sh
python3 demo/reconcile.py
python3 verify_evidence.py
```

[Reconciliation output](reconciliation.json) recalculates all 228 exported receipts. The sum matches the assembly receipt. This is a fresh calculation from historical records, not a new GPU job or physical rehash of the original WAVs.

Illustrative recovery: if jobs A and C write valid artifacts and B fails, verify A and C, submit only B, then assemble all three in original order. Production recovery needs original asset hashes, expected source IDs, error logs, and release review. A duplicate ordinal alone does not identify a duplicate artifact.

Cloud spending is separately authorized and is not measured by this recovery calculation. A cost estimate needs GPU hourly price, billed duration, storage and transfer charges. No paid provider execution is initiated by the demo.
