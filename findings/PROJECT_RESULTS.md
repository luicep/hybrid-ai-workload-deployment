# Hybrid AI Workload Deployment and Recovery

The supported speech engine is MOSS, with an established cloud path and a separately qualified local audio handoff on Fedora. Instead of discarding an interrupted job, I recovered completed work, retained individual output receipts and assembled the received audio locally.

## What I worked on
- Divide long jobs into independently tracked groups and retain request identities.
- Recover completed outputs rather than regenerate successful work.
- Deliver WAV files and matching execution receipts to local storage.
- Validate sample counts and assemble audio in source order.

## Current MOSS implementation

The pinned MOSS-only release identifies the sole supported TTS model. Local resident workers preserve chain ordering, certify audio and use the existing measured interface. On Dec 26 the native local short-job certification and CTC alignment passed: 48 source units, 2 groups, 345.2 seconds at 24 kHz. The 228-output recovery below represents a separate collected workload. See [current source summary](../evidence/recruiter-source-records.json).

## Results

| Recovery observation | Result |
|---|---:|
| WAV files found in delivery directory | 228 |
| Receipt-named JSON files found | 228 |
| Distinct WAV hashes in individual receipts | 228 |
| Total sample frames recorded by individual receipts | 332,977,920 |
| Sample rate | 24 kHz |
| Assembly duration | 13,874.08 seconds (3 h 51 min 14 s) |

The independent sum of the 228 per-output receipt frame counts exactly matches the assembly receipt. Original ordinal values repeat across groups, so uniqueness is checked by recorded WAV hashes, not ordinal values. The captured alignment receipts record 228 groups. No full audio files are published; the collection counted the files rather than independently hashing each. The assembly receipt explicitly records no listening approval or production release approval.

[Delivery counts, individual receipt excerpts and assembly record](../evidence/recovery.json).

## Check the evidence
Run `python3 verify_evidence.py` from this directory. It checks the exported evidence and recalculates measurements, not the original workload. [Actual verifier output](../evidence/verification.txt).

## Investigation progression

The expanded presentation and [evidence index](../evidence/EVIDENCE_INDEX.md) document the intermediate experiments, interpretation, and remaining validation actions. Selected new excerpts are derived from the original private archive and identified by original file hash.

## Compute and recovery architecture

The native speech workload uses approved source/model/voice identities. Local resident GPU workers may advance independent compatible chains in parallel; a continuation remains ordered within a chain. A cloud execution needs its own permission and original attempt/trace record. Certified local and cloud outputs must retain exact physical audio and source/alignment identities, but the execution receipts are not interchangeable. Recovery validates known outputs and retries only unresolved work under approval. The recorded 228-output reconciliation is a separate historical workload; original WAV bytes were not rehashed.

The example electricity estimate assumes two GPUs at 0.30 kW each for one hour × $0.12/kWh = **$0.072**. This is hypothetical, GPU-only and excludes host power, hardware, storage, data transfer and provider fees. No matched cloud invoice or measured time/cost avoidance is available.

### Architecture source references

- [Local MOSS worker and deployment architecture](../evidence/recruiter-source-records.json)
- [Contextual pacing and reliability](../evidence/recruiter-source-records.json)
- [Local/cloud delivery boundary](../evidence/recruiter-source-records.json)

The linked evidence contains sanitized summaries and original source fingerprints. The complete implementation remains private.
