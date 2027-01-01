# GitHub-centered planning and repeatable engineering

GitHub holds the active project requirements, engineering standards and implementation decisions. I define the scope and approval boundaries, review outcomes against the acceptance criteria, and retain the verified decisions for subsequent work.

| Stage | What happens | Why it matters |
|---|---|---|
| Request | I define the goal, constraints and approval boundary. | Keep the work aligned with the intended outcome. |
| Review standards | Review the applicable architecture, active standards, decisions and implementation notes. Review the applicable version before making changes. | Avoid stale or competing instructions. |
| Plan | Identify affected components, required inputs, protected behavior, dependencies, acceptance checks and rollback scope. | Make changes bounded and repeatable. |
| Execute | Follow the approved plan and the existing source/asset contracts. Work that requires paid compute or a material scope change needs explicit authorization. | Prevent unintended modifications, spend and source drift. |
| QA | Compare against the baseline, run relevant regression and mechanical checks, verify physical or media artifacts when required. Label synthetic tests, measured runs and untested conditions independently. | Separate passing tests from proven runtime outcomes. |
| Reconcile | Record the implementation revision, results, decisions and remaining limits. Update the active standard and dated decision record together for approved reusable changes. | Subsequent work starts from the approved method, with earlier decisions and verified results preserved. |

## What the versioned standards contain

Architecture ownership and integration boundaries; accepted inputs and immutable hashes; model-specific authoring instructions; operational procedures; source and media compatibility; approval and spending constraints; quality and regression criteria; failure handling, reuse and rollback. Historical standards remain provenance rather than active instructions. An unavailable or mismatched source must be reported, not silently substituted.

## Application of the workflow

Speech workload scheduling, recovery, artifact identity and measured handoff. The project’s own [technical results](../findings/PROJECT_RESULTS.md) record the measured outcomes and their limits.

## Application to this project

Apply versioned source, request and media identities to MOSS workloads. Keep local and cloud-specific admission records separate; verify completed outputs before reuse, preserve source order, and require separate paid authorization. The 228-output reconciliation and Dec 26 local handoff are separate evidence scopes.

## Evidence

[Governance source summary](../evidence/workflow-governance.json) · [Project evidence index](../evidence/EVIDENCE_INDEX.md).
