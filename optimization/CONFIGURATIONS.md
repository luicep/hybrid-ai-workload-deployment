# Configuration and model identity

MOSS-TTS, VoxCPM2, Kokoro and Pocket TTS were evaluated as speech-generation alternatives. The measured deployment and recovery evidence below is specifically scoped to MOSS; no benchmark or production-qualification claim is made for the other models.

| Component | Recorded identity |
|---|---|
| Engine family | MOSS, pinned supported route; exact checkpoint/revision not available in public selected receipts |
| Local execution | Resident worker; independent and dependent continuation chains |
| Runtime | Python/PyTorch/ROCm environment; exact tested versions not captured in selected summary |
| Audio | 24 kHz PCM16 mono certified short-job output; do not infer model-native sample format |
| Alignment | CPU CTC (connectionist temporal classification) after real audio delivery |
| Batch | Screen 1, 2, 3 only with equal work and quality; historical screening separate from current approval |
| Recovery | Request/group identity, accepted output identity and receipt; immutable assembly order |
| Cloud | Separate explicitly authorized paid attempt; no credentials/remote addresses distributed |

[Upstream MOSS family and model cards](https://github.com/OpenMOSS/MOSS-TTS) lists different checkpoints, runtimes and modalities. They are alternatives, not evidence of which checkpoint generated the historical audio. The pinned source identity and local measured handoff are summarized in [recorded scope](../evidence/recruiter-source-records.json).

Lower VRAM: use an upstream supported smaller model/runtime only after voice/quality tests; don't assume it is a drop-in replacement. One GPU: use ordered continuation and modest batch size. Two GPUs: distribute independent chain heads rather than splitting one dependent chain blindly. Compare per-lane model resident memory, data movement and audio quality. Local/cloud throughput must include provisioning, transfer and elapsed costs as distinct fields.
