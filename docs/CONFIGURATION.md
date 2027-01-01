# Configuration reference

## Speech model research

MOSS-TTS, VoxCPM2, Kokoro and Pocket TTS were evaluated as speech-generation alternatives. The measured deployment and recovery evidence below is specifically scoped to MOSS; no benchmark or production-qualification claim is made for the other models.

## Recorded delivery boundaries

| Parameter | Recorded value or behavior |
|---|---|
| Speech engine | Pinned MOSS-only route |
| Local execution | Resident worker; independent and continuation groups |
| Local sample format | PCM16 mono, 24 kHz (Dec 26 verified short-job handoff) |
| Sample delivery | 48 source units, 2 groups; 345.2 seconds |
| Cloud execution | Separate authorized paid attempt and receipt |
| Recovery identity | Source/group identity, output identity, and receipt |

See [current deployment evidence](../evidence/recruiter-source-records.json). The 228-output recovery collection is a separate workload; it is not a new cloud deployment proof.

## Reuse the recovery method

1. Freeze the source, model and voice binding.
2. Separate independent chains from ordered continuations; permit concurrent chains only when topology and resources support it.
3. Keep each accepted WAV and output receipt.
4. If work fails, isolate only its dependent suffix; do not resubmit resolved groups without approval.
5. Reconcile recorded frame counts and duration before reusing assets. Rehash physical WAV bytes and review actual listening quality separately.
6. Run the [receipt-only reconciliation demonstration](../demo/README.md).

Exact runtime/model weights, cloud credentials, and full speech assets are not distributed. These guides do not authorize paid compute.
