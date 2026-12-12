# ML LEARNING STATE — Demonstrated Understanding

> Track 1 learner-understanding source of truth. Update the current snapshot as learning progresses; preserve checkpoint/history sections.

## Current Snapshot

- **Track:** Track 1 — Classical ML + Production ML/MLOps
- **State:** FRESH START
- **Current stage:** Initial diagnostic before Stage 0
- **Current topic:** Curriculum diagnostic — calibrate SQL, ML, probability/statistics exposure, Linux/Git, Docker/cloud, study time, hardware/cloud budget, and preferred pace
- **Last mastered topic:** None in this reset run
- **Unresolved core prerequisite gaps:** None recorded yet
- **Needs review:** Nothing carried forward as mastered; reassess from the beginning
- **Reset rule:** Previous-run exercises, commits, and historical Git evidence may remain in the repository, but they do **not** count as mastery evidence for this run unless the learner demonstrates the competency again after this reset.
  - *Update 2026-12-12:* pre-reset exercise folders were later removed from the working tree (commit `e747339`); they now exist only in Git history. `docs/PROGRAM_STATUS.md` has been corrected to match this fresh run.
- **Last updated:** 2026-12-03

## Learner Baseline

### Assume Known

- Core Python programming.
- Basic linear algebra familiarity only.
- Basic calculus familiarity only.

### Do Not Assume

- Probability foundations.
- Statistics foundations.
- Advanced linear algebra/calculus.
- Optimization theory beyond explicitly taught material.
- Any ML concept merely because related mathematics has been seen before.

### Teaching Rule for Mathematics / Statistics

Teach mathematical and statistical prerequisites **inside the ML topic that needs them**, not as a detached math course.

Examples:

- Naive Bayes → conditional probability + Bayes' theorem.
- Logistic regression → sigmoid, likelihood/log-loss, derivatives/gradients as needed.
- Evaluation/experimentation → sampling, bootstrap, confidence intervals, hypothesis tests, p-values, Type I/II error, effect size, statistical power.
- PCA → variance/covariance, projection, eigenvectors/eigenvalues, SVD.
- Optimization topics → required derivative/gradient/convexity intuition at point of use.

If a supposedly "basic" linear-algebra/calculus concept is shaky when needed, teach/review it briefly and continue from the paused ML topic.

---

## Learner Profile — Persists Across Resets (Addition)

> Facts about the learner's situation, not mastery. A progress reset must not clear this section. Fill it during the §4 diagnostic; pre-reset answers (recorded 2026-09-16) are in Git history and may be reused if the learner confirms they are unchanged.

| Field | Value | Last confirmed |
|---|---|---|
| Study hours per week | — | — |
| Machine / OS / GPU | — | — |
| Cloud budget | — | — |
| Target roles | — | — |
| Interview / job horizon | — | — |
| Preferred pace | — | — |
| Other parallel learning commitments | — | — |

---

## Teaching Interaction Contract

> **Permanent learner preference (addition):** this contract and ADR-002 in `docs/DECISIONS.md` must survive any progress reset. How they combine with the curriculum's teaching structure is defined in `docs/PROGRAM_INDEX.md` §12 (stricter rule wins).


- Stage 1 diagnostics must be treated as a strict competency assessment, not a soft checkpoint. Do not infer mastery from partially correct answers or familiarity with syntax alone.
- For each Stage 1 area, assess conceptual understanding, shape/data reasoning, ability to predict behavior without running code, ability to debug mistakes, and practical use on data problems.
- If the learner is weak, inconsistent, guessing, or relying on memorized API behavior, stop progression and teach that area thoroughly before moving on.
- Do not compress a topic merely because the learner has seen it before; compress only after demonstrated understanding.
- The target is strong ML-engineering fluency, so retain rigorous standards while keeping explanations step-by-step and understandable.

- **NON-NEGOTIABLE:** Teach every new or weak concept step by step. Never jump over an intermediate idea that is necessary to understand the next step.
- Optimize for durable understanding, not topic completion speed. A topic is not complete because its API or definition was mentioned.
- Use this instructional sequence unless the concept is already demonstrably mastered: **problem -> why it matters -> naive/simple approach -> limitation/failure -> core idea -> small concrete example -> implementation/code/formula -> output/prediction -> common confusion -> learner check -> ML/data/engineering relevance**.
- Use simple, precise language. Introduce technical terminology, but explain it before relying on it.
- Examples must be directly related to the mechanism being taught. Avoid vague analogies, arbitrary toy examples, or examples that add syntax without improving conceptual understanding.
- Do not present top-level summaries as substitutes for teaching when the learner has zero or weak prior knowledge.
- Prefer deriving the idea through small questions and observable examples before presenting the finished implementation.
- Require demonstrated reasoning or application before marking a concept mastered; familiarity, recognition, or memorized syntax is insufficient.
- When private/internal reasoning cannot be exposed, provide a user-facing derivation/rationale sufficient to understand why each step is valid.


## Diagnostic Status

| Area | Status | Evidence / Notes |
|---|---|---|
| Core Python | ASSUMED SUFFICIENT | Curriculum assumption; do not reteach as a prerequisite course |
| NumPy/Pandas/scientific Python | UNASSESSED | Re-evaluate in Stage 1 |
| SQL | UNASSESSED | Initial diagnostic required |
| ML fundamentals | UNASSESSED | Initial diagnostic required |
| Probability | NOT ASSUMED | Curriculum requires first-principles teaching when needed |
| Statistics | NOT ASSUMED | Curriculum requires first-principles teaching when needed |
| Linear algebra | BASIC ASSUMPTION ONLY | Verify/review contextually when needed |
| Calculus | BASIC ASSUMPTION ONLY | Verify/review contextually when needed |
| Linux/Git | UNASSESSED | Initial diagnostic required |
| Docker | UNASSESSED | Initial diagnostic required |
| Cloud | UNASSESSED | Initial diagnostic required |
| Spark/Kafka/Kubernetes | NO ASSUMPTION | Curriculum teaches from first principles |

---

## Stage Learning Ledger

| Stage | Learning Status | Conceptual | Math/Stats | Coding | Applied Reasoning | Notes |
|---|---|---:|---:|---:|---:|---|
| 0 — Environment/Engineering Setup | NOT STARTED | — | N/A | — | — | Begin after initial diagnostic |
| 1 — ML Python Ecosystem | NOT STARTED | — | — | — | — | |
| 2 — SQL/Data Handling | NOT STARTED | — | — | — | — | |
| 3 — Contextual Math/Probability/Stats Bridge | NOT STARTED | — | — | — | — | Integration checkpoint, not standalone math course |
| 4 — EDA/Preprocessing | NOT STARTED | — | — | — | — | |
| 4b — Evaluation Foundations | NOT STARTED | — | — | — | — | |
| 5 — Core Supervised ML | NOT STARTED | — | — | — | — | |
| 6 — Evaluation/Validation/Statistical Inference | NOT STARTED | — | — | — | — | |
| 7 — Feature Engineering/Model Improvement | NOT STARTED | — | — | — | — | |
| 8 — Unsupervised/Specialized Classical ML | NOT STARTED | — | — | — | — | |
| 9 — Production ML/MLOps Foundations | NOT STARTED | — | — | — | — | |
| 10A — Serving/Inference Modes | NOT STARTED | — | — | — | — | |
| 10B — PySpark | NOT STARTED | — | — | — | — | |
| 10C — Kafka/Streaming | NOT STARTED | — | — | — | — | |
| 10D — Cloud | NOT STARTED | — | — | — | — | |
| 10E — Kubernetes | NOT STARTED | — | — | — | — | |
| 11 — Monitoring/Reliability/Continuous ML | NOT STARTED | — | — | — | — | |
| 12 — ML System Design | NOT STARTED | — | — | — | — | |
| 13 — Responsible/Professional ML | NOT STARTED | — | — | — | — | |
| 14 — Staff+ / Research Literacy / Technical Leadership | NOT STARTED | — | — | — | — | |

Use qualitative evidence in notes rather than turning scores into false precision.

---

## Open Prerequisite Gaps

None recorded yet. Add entries only when an actual gap is demonstrated.

### Gap Entry Template

```markdown
### GAP-XXX — <Concept>
- **Detected in:** Stage/topic
- **Why it blocks progress:**
- **Repair needed:**
- **Evidence required to close:**
- **Status:** OPEN | CLOSED
- **Closed on:**
```

---

## Misconception Log — Append Only

No misconceptions recorded in the reset run yet.

```markdown
### YYYY-MM-DD — <Misconception>
- What I believed:
- Correct model:
- How it was tested/repaired:
- Recheck date/topic:
```

---

## Review Queue

| Topic | Reason | Review Trigger/Date | Status |
|---|---|---|---|
| — | — | — | — |

---

## Topic / Mastery Notes — Append as Topics Close

For important topics, keep compact retention notes:

```markdown
### <Topic>
- Problem it solves:
- Core intuition:
- Key math/statistics:
- Assumptions:
- Failure mode:
- Implementation pattern:
- Evaluation concern:
- Engineering implication:
- Evidence/project where used:
```

No topic is currently marked mastered in this reset run.

---

## Evidence Format for Mastery Entries (Addition)

When a topic is marked mastered, needs review, or a gap is closed, record:

```markdown
- <topic> — <evidence: explanation / prediction / derivation / code / debugging / deliverable> — <YYYY-MM-DD> — Stage N, <sub-topic>
```

---

## Exact Continuation Point

### Next Teaching Step

Run the curriculum's short **initial diagnostic** from Section 4. Use it only to calibrate depth and pace; do not use prior-run mastery to skip foundations.

After the diagnostic, begin **Stage 0 — Environment and Engineering Setup** from the start.

### Practice Before/With Next Lesson

None. This is a fresh run.

---

## Session Checkpoint History — Append Only

### 2026-12-03 — Progress reset / fresh run initialized

- User requested a complete restart of Track 1 learning progress while keeping the master curriculum unchanged.
- All current-run mastery, diagnostic completion, review status, and stage completion markers were reset.
- Previous exercise files and Git commits were intentionally left in the repository as historical artifacts.
- Previous-run artifacts must not be treated as current-run evidence unless the learner demonstrates the relevant competency again after this reset.
- Next step: run the curriculum's initial diagnostic, then begin Stage 0 from the start.
