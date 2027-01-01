# Troubleshooting

| Symptom | Diagnose | Action |
|---|---|---|
| GPU OOM / stalled worker | Batch memory, resident model and competing workloads | Reduce batch, isolate devices and preserve outputs |
| Continuity differences | Ordered chain, voice/reference binding and sampling | Revisit failed group and dependent suffix; re-listen |
| Mismatched duration | Sample format, frame count and alignment | Compare physical WAV metadata with receipt |
| Duplicate outputs | Group/request identities and model/settings digest | Reuse only exact matching verified outputs |
| Network loss / interrupted cloud | Local receipts and completed artifacts | Reconcile before paid resubmission; shut down only with owner approval |

Use synthetic inputs and consenting voices. Don't copy production prompts, voice references, cloud endpoints or credential-bearing logs.
