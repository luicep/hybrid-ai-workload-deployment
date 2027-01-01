# Benchmark and recovery method

1. Select a neutral, owned short script and consented or synthetic voice reference; pin model/audio settings privately. Record word count and source fingerprint. Never distribute reference audio or private text.
2. Compare attention (eager vs SDPA) and batch settings 1/2/3 independently; warm up separately, repeat, hold requested work and quality settings fixed; report initialization and queue separately. SDPA setting alone does not prove the dispatched kernel.
3. Measure audio duration / elapsed wall seconds, words/minute, request errors, VRAM and power. Audio duration can vary with sampling; use same input and quality gate.
4. Verify file integrity, sample rate, channels, frame counts, exact expected request identities, chunk continuity, alignment and listening quality. Do not infer quality from a fast successful render.
5. Test failure recovery with neutral fixtures: interrupt a job, preserve verified outputs, inventory missing/invalid groups, regenerate only permitted unresolved groups and reconcile ordered assembly.
6. Recalculate frame totals with [offline reconciliation](../demo/README.md). Live hardware, listening and release are separate acceptance gates. No paid cloud action is triggered.

Upstream: [MOSS-TTS](https://github.com/OpenMOSS/MOSS-TTS) · [AMD ROCm](https://rocm.docs.amd.com/).
