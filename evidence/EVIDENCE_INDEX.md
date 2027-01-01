# Case study evidence

Current presentation navigation. The original detailed evidence register below retains its exhibit numbering.

| Slide | Topic |
|---:|---|
| 1 | Cover / introduction |
| 2 | Recovered work without restarting the entire job |
| 3 | I needed a way to recover interrupted work |
| 4 | Local and cloud speech deployment |
| 5 | Scheduling follows dependencies, not just GPU count |
| 6 | The MOSS handoff was verified on real audio |
| 7 | Recovery starts with completed work |
| 8 | The choice depends on capacity, cost and recovery |
| 9 | I began by inventorying what survived |
| 10 | A group number was not enough to identify an output |
| 11 | I added the audio sample counts independently |
| 12 | A recovered job still needs integrity and quality checks |
| 13 | Recovery is a transferable workload-management skill |
| 14 | Sources and original evidence |

[Demonstrations and verification](../demo/README.md) · [Community references](../references/COMMUNITY-REFERENCES.md)

## Current implementation

[MOSS-only deployment and measured handoff source summary](recruiter-source-records.json) identifies the active speech engine and the physical Dec 26 short-job scope.

## Detailed investigation exhibit register

# Evidence index

Presentation exhibits trace to selected sanitized records and source excerpts. Conceptual diagrams illustrate the tested architecture, rather than documenting an unrecorded live event. Original raw evidence remains private.

## E01 - The lab: distributed work with local recovery

**Observed result:** The local recovery directory and receipt records were collected. The public evidence does not independently replay or prove the remote worker provisioning history.

**Interpretation and next step:** Start by identifying what arrived rather than assuming that every submitted request finished.

**Evidence:** [evidence/recovery.json](recovery.json)

## E02 - Inventory the outputs that survived

**Observed result:** The equal directory counts indicate that both audio and record artifacts were present. Counts alone do not prove that every WAV matches its receipt.

**Interpretation and next step:** Look at the recorded identity of each output, rather than just the file count or the group number.

**Evidence:** [evidence/recovery.json](recovery.json)

## E03 - Group numbers are insufficient as unique identifiers

**Observed result:** Reviewing the individual records found repeated ordinals. Across all 228 receipts, the recorded WAV hashes were distinct.

**Interpretation and next step:** Use the receipt identities when reconciling completed outputs. Next, independently check the total amount of audio recorded by the receipts.

**Evidence:** [evidence/recovery.json](recovery.json)

## E04 - Reconcile the audio using sample counts

**Observed result:** The 228 individual receipt sample counts sum to exactly 332,977,920 frames, equivalent to 3 hours, 51 minutes and 14 seconds.

**Interpretation and next step:** Compare the independent sum with the assembly record to see whether the recorded total reconciles.

**Evidence:** [evidence/recovery.json](recovery.json)

## E05 - Assembly reconciles with the per-output receipts

**Observed result:** The recorded total matches exactly. Two alignment receipts also record 228 groups. The physical WAV bytes were not rehashed in this collection.

**Interpretation and next step:** Check which aspects of qualification remain separate: actual file identity, source order and listening accuracy.

**Evidence:** [evidence/recovery.json](recovery.json)

## E06 - Distinguish recovery from production approval

**Observed result:** The offline verifier passed the exported evidence checks. The assembly explicitly records no listening approval and no production release.

**Interpretation and next step:** Preserve the recovered work and qualify the media before making a release or accuracy claim.

**Evidence:** [evidence/verification.txt](verification.txt), [evidence/recovery.json](recovery.json)

## Verification
Run `python3 verify_evidence.py` to check the retained exported evidence. This does not replay the original workload. Additional selected screening and design records include the original source SHA-256 where available.
