# ML MILESTONE STATUS — Implementation, Practice and Deliverables

> Track 1 evidence-of-work source of truth. A concept being explained does not complete a milestone.

## Current Snapshot

- **Track state:** ACTIVE
- **Current stage:** Stage 0 — Environment and Engineering Setup
- **Current implementation milestone:** 0.4 — Package management and pip
- **Current project:** Stage 0 reusable template (in progress through environment, notebook/script/module and IDE exercises; final template not yet complete)
- **Last verified completed deliverable:** 0.2 notebook/script/shared-module and 0.3 IDE workflow labs; no completed Stage 0 template or portfolio deliverable yet
- **Exact next work step:** 0.4 — Package management and pip
- **Reset rule:** Existing pre-reset exercise files and commits remain historical only and must not be counted as current-run implementation evidence until re-demonstrated after the reset.
  - *Update 2026-12-12:* pre-reset exercise folders were removed from the working tree in commit `e747339`; they exist only in Git history.
- **Last updated:** 2027-01-01

---

## Stage / Sub-stage Milestones

| Stage | Status | Required Evidence / Deliverable | Evidence Location |
|---|---|---|---|
| 0 — Environment and Engineering Setup | PRACTICING | Reusable professional ML project template; environment/reproducibility/testing workflow demonstrated | E-0001–E-0003 (environment, notebook/script and IDE labs) |
| 1 — ML Python Ecosystem Checkpoint | NOT STARTED | Gap-focused scientific-Python/data tasks; messy-data mini work | — |
| 2 — SQL and Data Handling | NOT STARTED | Correct ML-oriented SQL tasks including point-in-time/leakage reasoning | — |
| 3 — Contextual Math/Probability/Stats Bridge | NOT STARTED | Integration checkpoint demonstrating prerequisites needed for upcoming algorithms | — |
| 4 — EDA and Preprocessing | NOT STARTED | Data-quality report + leakage-safe preprocessing pipeline | — |
| 4b — Evaluation Foundations | NOT STARTED | Correct split + trivial baseline + justified metric | — |
| 5 — Core Supervised ML | NOT STARTED | Algorithm exercises, selected from-scratch implementations, sklearn application/debugging | — |
| 6 — Evaluation/Validation/Statistical Inference | NOT STARTED | Rigorous validation + uncertainty/statistical experiment analysis + metric/threshold reasoning | — |
| 7 — Feature Engineering/Model Improvement | NOT STARTED | Reproducible feature pipeline + model-diagnosis/improvement evidence | — |
| 8 — Unsupervised/Specialized Classical ML | NOT STARTED | Clustering/PCA/anomaly/recsys/NLP/retrieval/time-series/RL-foundation applied work as required | — |
| 9 — Production ML/MLOps Foundations | NOT STARTED | Reproducible train/package/register/serve/test/container/CI-CD workflow | — |
| 10A — Model Serving/Inference Modes | NOT STARTED | Batch/online/asynchronous/streaming inference reasoning and implementation exercises | — |
| 10B — PySpark | NOT STARTED | Rebuild an earlier feature pipeline in PySpark + explain scale trade-offs | — |
| 10C — Kafka/Streaming | NOT STARTED | Minimal producer/consumer → rolling feature computation → inference endpoint | — |
| 10D — Cloud | NOT STARTED | Deploy/map core ML building blocks on one primary cloud with security/cost reasoning | — |
| 10E — Kubernetes | NOT STARTED | Deploy/scale an ML inference service using minimum relevant K8s primitives | — |
| 11 — Monitoring/Reliability/Continuous ML | NOT STARTED | Monitoring + drift/retraining exercise with reliability reasoning | — |
| 12 — ML System Design | NOT STARTED | Multiple end-to-end design exercises + trade-off reviews | — |
| 13 — Responsible/Professional ML | NOT STARTED | Governance/security/privacy/fairness/documentation/professional-engineering evidence | — |
| 14 — Staff+ / Research / Technical Leadership | NOT STARTED | Paper/result reproduction, ablation/benchmark, technical RFC/review/incident-style exercises | — |

---

## Active Stage Sub-Topic Checklist (Addition)

Stage-level rows above are too coarse to resume precisely. Keep a sub-topic checklist for the **active stage only**, taken from the curriculum's stage text (plus any §6.2 gap-fill topics tagged to that stage). Replace it when the stage changes; move the completed checklist into the history section.

### Stage 0 — Environment and Engineering Setup (from `ML/ML_CURRICULUM.md` §6, Stage 0)

- [x] Python environment setup / virtual environments (ADR-001: Conda) — 0.1 MASTERED; practical 0.1.11 passed (E-0001, 2026-12-31)
- [x] Jupyter vs. Python scripts; notebooks vs. production code — 0.2 MASTERED (E-0002, 2027-01-01)
- [x] IDE workflow — 0.3 MASTERED (E-0003, 2027-01-01)
- [ ] Package management (pip fundamentals → `pyproject.toml` → lockfiles / uv per ADR-001)
- [ ] Git/GitHub (+ `.gitignore`)
- [ ] Basic Linux shell
- [ ] Project directory structure (src layout, packages/modules)
- [ ] Dependency files
- [ ] Configuration management basics
- [ ] Environment variables (config vs. secrets)
- [ ] Logging basics
- [ ] Debugging
- [ ] Testing fundamentals
- [ ] Clean-code practices
- [ ] Reproducibility
- [ ] **Deliverable:** reusable professional ML project template

---

## Portfolio-Grade Track 1 Systems

| Project | Status | Minimum Purpose |
|---|---|---|
| Project A — Tabular Risk/Fraud/Churn System | NOT STARTED | End-to-end imbalanced tabular production ML |
| Project B — Recommendation/Ranking System | NOT STARTED | Candidate generation/ranking/cold-start/evaluation/serving |
| Project C — Time-Series Forecasting System | NOT STARTED | Backtesting, feature pipelines, forecast service/job, monitoring |
| Project F — ML Platform / Reusable Training Pipeline | NOT STARTED | Configurable reproducible training/registry/validation/deployment/monitoring |

Projects may be combined only when the resulting artifact genuinely demonstrates the required competencies.

---

## Evidence Registry

Add evidence instead of writing "done" without proof.

| Evidence ID | Stage/Project | Type | Repository/File/PR | What It Proves | Verified? |
|---|---|---|---|---|---|
| E-0001 | Stage 0 / 0.1 | Learner terminal screenshots + reasoning | Local `ML/exercises/stage_00_environment/.venv` (ignored); learning-state mastery notes | Conda creation, activation, separate Python and pip paths, NumPy installation/import/version/location, reactivation persistence; simulated mismatch and prediction gate | Screenshots reviewed; reasoning checked; not independently executed; no tracked exercise source |

| E-0002 | Stage 0 / 0.2 | Source, saved notebook outputs, screenshots, reasoning | `ML/exercises/stage_00_environment/{analysis.py,preprocessing.py,exploration.ipynb}` at `9b1b5d9239c86a5add9926e51ace028365411540` | Correct kernel, hidden-state demonstration, equivalent script, shared filter, final mastery gate | Source and saved notebook outputs verified on GitHub; screenshots and answers reviewed; no independent execution |
| E-0003 | Stage 0 / 0.3 | Source, pasted runtime output, learner debugger observations, reasoning | `ML/exercises/stage_00_environment/verify_ide.py` at `9b1b5d9239c86a5add9926e51ace028365411540`; existing preprocessing module | IDE-selected interpreter, correct runtime versions, static vs runtime diagnosis, function stepping, final mastery gate | Source verified on GitHub; runtime and debugger observations learner-provided; actual Step Out not observed |

Previous-run repository artifacts are historical and are deliberately excluded from the active evidence registry. They can be added back only when the learner re-demonstrates the corresponding competency in this reset run.

Evidence can include code, tests, experiment reports, design docs, benchmark reports, deployment manifests, dashboards, postmortems, project retrospectives, and mastery-review notes.

---

## Active Work

Initial diagnostic and 0.1–0.3 labs/gates completed. Current-run exercise files present remotely. Remaining Stage 0 topics 0.4–0.15 and final reusable template/gate pending. Weekly targets: docs/WEEKLY_PLAN.md.

### Exact Next Engineering / Practice Step

Use the existing Stage 0 project-local Conda .venv to inspect installed packages and their dependency metadata (e.g., pip list/show/check), predict effects of installs/version constraints, and verify outcomes with small safe exercises. Use a disposable environment for intentional conflicts if needed. Require learner reasoning and actual evidence; review pushed code and accept pasted terminal outputs per ADR-005. No Stage 0 completion until template and gate pass.

---

## Track 1 Final Readiness Gate

Do not mark `COMPLETE` until all are evidenced:

- [ ] Classical ML fundamentals and contextual mathematics
- [ ] Probability/statistics/inference/experimentation competency
- [ ] Correct modeling/evaluation/error-analysis workflow
- [ ] SQL/data/feature correctness including temporal leakage and point-in-time reasoning
- [ ] Production lifecycle: packaging, serving, containers, CI/CD, registry/versioning
- [ ] Spark/Kafka/cloud/Kubernetes scale fundamentals
- [ ] Monitoring/reliability/retraining/rollback reasoning
- [ ] ML system design across several representative systems
- [ ] Responsible/professional ML engineering
- [ ] Research reproduction + ablation/benchmark discipline
- [ ] Staff+-style RFC/design-review/incident/technical-strategy exercises
- [ ] Portfolio artifacts meet stated quality bar
- [ ] Interview readiness demonstrated
- [ ] No unresolved core prerequisite gap in `ML_LEARNING_STATE.md`

---

## Completion / Milestone History — Append Only

### 2026-12-03 — Progress reset / fresh run initialized

- User requested that Track 1 progress be restarted from the beginning.
- The master curriculum file is intentionally unchanged.
- All stage completion and active evidence markers were reset.
- Existing pre-reset exercise artifacts remain in Git history/repository but do not count as current-run evidence until re-demonstrated.
- Next step: curriculum diagnostic, then Stage 0 from the beginning.

### 2026-12-30 — Initial diagnostic and environment theory checkpoint

- Conceptual checks through 0.1.10 passed, including final troubleshooting; no actual exercise file or terminal output to register. Keep environment checklist unchecked until 0.1.11 passes.
- Current-week target: Stage 0 template, subject to gates; see docs/WEEKLY_PLAN.md. Track 2 remains locked.

### 2026-12-31 — 0.1 environment lab passed

- E-0001 registered: actual learner terminal evidence for environment creation, activation, interpreter/pip/package verification and deactivation/reactivation; simulated mismatch reasoning and final prediction gate passed.
- Base: Python 3.13.9, NumPy 2.4.6; project: Python 3.12.0, pip 26.2.1, NumPy 2.6.0. No tracked source file supplied; local `.venv/` intentionally not committed.
- Environment checkbox closed; reusable template still pending. Next: 0.2 Jupyter notebooks vs. Python scripts.

### 2027-01-01 — 0.2 and 0.3 practical mastery passed

- E-0002 and E-0003 added. Learner's four exercise files verified in the latest parent commit `9b1b5d9239c86a5add9926e51ace028365411540`; files already pushed by learner and retained unchanged. Notebook saved outputs `[40, 50]`, 45.0 verified; runtime screenshots/text and debugger observations reviewed with limitations noted.
- Stage 0 checklist has 3 of 15 learning topics checked; final template and stage gate pending. Next 0.4 package management/pip. No study hours supplied.
