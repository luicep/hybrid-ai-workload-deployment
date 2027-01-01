# Hybrid AI Workload Deployment & Recovery

Developed a hybrid local and cloud workflow for generating long-form narration from written text using MOSS-TTS. Instead of treating a long speech job as one disposable execution, the system organizes work into tracked groups, preserves completed outputs and supports recovery of interrupted jobs.

The engineering focused on GPU worker scheduling, ordered narration continuations, artifact identities, verified audio handoff and reliable local assembly. Separate local and cloud execution paths preserve their own receipts so completed work can be reused while unresolved work is identified and retried under approval.

## Speech model research

MOSS-TTS, VoxCPM2, Kokoro and Pocket TTS were evaluated as speech-generation alternatives. The measured deployment and recovery evidence below is specifically scoped to MOSS; no benchmark or production-qualification claim is made for the other models.

## System at a glance

![Tracked narration groups, local and cloud workers, receipt validation, assembly and retry; separate short local certification](assets/engineering-overview.png)

Local and cloud execution evidence stays separate. Reuse is conditional on compatible identities, output validation and approval; receipt reconciliation alone does not prove final audio quality.

The recovered collection and the verified local short job are distinct workloads. Receipt arithmetic is verified; full original collection rehashing, original remote provisioning and full listening/release approval were not independently established.

<details>
<summary>Recorded measurements and benchmark scope</summary>

| Recorded result | Meaning |
|---|---|
| **3 h 51 m 14 s** | Recorded duration of separate recovered narration workload |
| **228 WAVs / 228 receipts** | Recorded delivery inventory |
| **332,977,920 sample frames** | Exact reconciliation of recorded audio assembly |
| **345.2 s, 48 source units** | Separate short local MOSS job with native physical certification and measured alignment |

</details>

## Project presentation

<p align="center">
  <a href="presentation/hybrid-ai-deployment-case-study.pdf"><img src="assets/previews/01-cover.png" width="62%" alt="Open the project case study (PDF)"></a>
</p>

<p align="center"><a href="presentation/hybrid-ai-deployment-case-study.pdf"><strong>Read the full case study (PDF)</strong></a></p>

## Engineering contributions

| Engineering area | Contribution |
|---|---|
| **Hybrid deployment** | MOSS speech workloads across local resident GPU workers and separate authorized cloud executions. |
| **Workload orchestration** | Track independent chains, preserve ordered continuations and manage GPU resources. |
| **Recovery engineering** | Identify completed outputs, preserve attempt/receipt identities and retry unresolved work. |
| **Artifact integrity** | Validate audio sample counts, source bindings and ordered assembly. |
| **Measured handoff** | Certify short local audio jobs and derive timing for downstream production. |

## Technical resources

| Purpose | Resources |
|---|---|
| **Reproduce and tune** | [Hardware-adaptive guide](optimization/README.md) · [Benchmarks](optimization/BENCHMARKS.md) · [Test methodology](optimization/METHODOLOGY.md) |
| **Configure and operate** | [Practical configuration](docs/CONFIGURATION.md) · [Configuration reference](optimization/CONFIGURATIONS.md) · [Engineering workflow and QA](docs/WORKFLOW.md) |
| **Inspect evidence** | [Technical results](findings/PROJECT_RESULTS.md) · [Evidence index](evidence/EVIDENCE_INDEX.md) · [Demonstration and verification](demo/README.md) |

I maintain planning, engineering standards and accepted decisions in GitHub. Each change is scoped against current requirements, validated and documented for reuse.

<details>
<summary>Detailed investigation, source references and supporting records</summary>

- [Detailed investigation (PDF)](presentation/technical-investigation.pdf)
- [Clickable sources and evidence links](references/SOURCES.md)
- [Community references and engineering decisions](references/COMMUNITY-REFERENCES.md)
- [Recovery records](evidence/recovery.json)
- [Current MOSS deployment and handoff](evidence/recruiter-source-records.json)

Run the packaged evidence check with Python 3:

```sh
python3 verify_evidence.py
```

This checks exported evidence, not an independent rerun of the historical production workload. The demonstrations identify what they actually execute. Private project content and exact proprietary instructions are withheld.

</details>
