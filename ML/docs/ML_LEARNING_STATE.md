# ML LEARNING STATE — Demonstrated Understanding

> Track 1 learner-understanding source of truth. Update the current snapshot as learning progresses; preserve checkpoint/history sections.

## Current Snapshot

- **Track:** Track 1 — Classical ML + Production ML/MLOps
- **State:** PRACTICING
- **Current stage:** Stage 0 — Environment and Engineering Setup
- **Current topic:** 0.1.11 — Practical Exercise and Mastery Check (create and verify an actual project-local Conda environment on macOS)
- **Last verified conceptual checkpoint:** 0.1.10 — Integrated environment verification; practical mastery gate pending
- **Unresolved core prerequisite gaps:** None demonstrated as blocking next lab
- **Needs review:** individual sys.path entries deferred by learner; reinforce header/native extension concept briefly during relevant practice if needed; no full mastery claimed for 0.1 until hands-on evidence
- **Reset rule:** Previous-run exercises, commits, and historical Git evidence may remain in the repository, but they do **not** count as mastery evidence for this run unless the learner demonstrates the competency again after this reset.
  - *Update 2026-12-12:* pre-reset exercise folders were later removed from the working tree (commit `e747339`); they now exist only in Git history. `docs/PROGRAM_STATUS.md` has been corrected to match this fresh run.
- **Last updated:** 2026-12-30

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
| Study hours per week | Variable; no fixed commitment | 2026-12-30 |
| Machine / OS / GPU | macOS, Apple Silicon, 8 GB RAM or less | 2026-12-30 |
| Cloud budget | Up to INR 1,000/month | 2026-12-30 |
| Target roles | — | — |
| Interview / job horizon | — | — |
| Preferred pace | Slow and thorough; target both tracks and required projects in 8–10 months, subject to mastery | 2026-12-30 |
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
| SQL | Beginner (self-report) | Depth calibration only |
| ML fundamentals | Basic (self-report) | Teach from first principles |
| Probability | Basic exposure (self-report) | Not assumed mastered; first principles in context |
| Statistics | Basic exposure (self-report) | Not assumed mastered; first principles in context |
| Linear algebra | BASIC ASSUMPTION ONLY | Verify/review contextually when needed |
| Calculus | BASIC ASSUMPTION ONLY | Verify/review contextually when needed |
| Linux/Git | Linux beginner; Git intermediate (self-report) | Verify during Stage 0 |
| Docker | Beginner (self-report) | Verify in relevant stages |
| Cloud | None (self-report) | Teach from first principles |
| Spark/Kafka/Kubernetes | NO ASSUMPTION | Curriculum teaches from first principles |

---

## Stage Learning Ledger

| Stage | Learning Status | Conceptual | Math/Stats | Coding | Applied Reasoning | Notes |
|---|---|---:|---:|---:|---:|---|
| 0 — Environment/Engineering Setup | PRACTICING | 0.1.1–0.1.10 checks passed (with noted deferrals) | N/A | Pending lab | Conceptual debugging passed | Next 0.1.11; all other Stage 0 topics pending |
| 1 — ML Python Ecosystem | NOT STARTED | Individual sys.path entries | Learner explicitly deferred detailed breakdown; fundamentals passed | Revisit during module/import/project structure work | NEEDS REVIEW |
| Native headers/include and return conversion | Header declarations, compilation and Python/C representation checks passed; final conversion question not answered before learner requested move on | Revisit briefly only when native dependency/build issues arise | NEEDS REVIEW | |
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

### 2026-12-30 — pip executable vs Python module lookup (resolved)
- Learner initially expected python -m pip to fall back to another pip on PATH when pip was missing.
- Correct model: shell finds Python via PATH, Python finds pip via its own module search paths; missing pip raises No module named pip under standard isolation.
- Recheck: learner correctly predicted global pip for bare pip and failure for python -m pip; later integrated diagnosis confirmed this distinction.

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

### 0.1 Python Environment Setup — conceptual evidence, 2026-12-30
- 0.1.1–0.1.6: explained interpreter/PVM vs machine instructions, version compatibility, package import failure, shared site-packages, dependency conflicts and isolated environment behavior.
- 0.1.7: predicted venv Python version, base vs local package lookup, pyvenv.cfg isolation flag, direct bin/python execution, code vs dist-info metadata; explained C compilation and function declaration/header inclusion. Detailed native extension return conversion was not checked to closure; learner requested wrap-up.
- 0.1.8: reasoned through Conda vs venv, separate Python runtimes, base, named/path-based environments, dependency solving, cache reuse, Python upgrades, listing/removal.
- 0.1.9: predicted PATH resolution, activation/deactivation, separate shell sessions, current directory independence, pip mismatch and IDE runtime mismatch; corrected pip module-lookup misconception.
- 0.1.10: correctly identified sys.executable/version_info/prefix/base_prefix behavior including venv vs Conda, sys.path vs PATH, package version/location and integrated wrong-pip diagnosis. Detailed sys.path entries deferred by learner.
- Final integrated check: correct project interpreter, bare pip resolves to base, project pip absent, install pip into project then use python -m pip to install NumPy. Exact required NumPy version pin explained by mentor.
- Evidence is learner explanations/predictions in chat; no actual terminal runs or project artifacts supplied for this run. 0.1 practical mastery gate remains open.

---

## Evidence Format for Mastery Entries (Addition)

When a topic is marked mastered, needs review, or a gap is closed, record:

```markdown
- <topic> — <evidence: explanation / prediction / derivation / code / debugging / deliverable> — <YYYY-MM-DD> — Stage N, <sub-topic>
```

---

## Exact Continuation Point

### Next Teaching Step

Resume 0.1.11 — Practical Exercise and Mastery Check (create and verify an actual project-local Conda environment on macOS). Do not restart theory; verify actual commands/output and remediate any failures. After passing 0.1, proceed to 0.2 Jupyter vs. Python scripts. Read docs/WEEKLY_PLAN.md for weekly goals; no skipping gates.

### Practice Before/With Next Lesson

Create a new current-run exercise folder and project-local Conda .venv, activate, verify interpreter/pip/version/paths, install a small package and verify import, test deactivate/reactivate, diagnose a mismatch. Require actual output before marking environment setup mastered. Do not commit .venv.

---

## Session Checkpoint History — Append Only

### 2026-12-03 — Progress reset / fresh run initialized

- User requested a complete restart of Track 1 learning progress while keeping the master curriculum unchanged.
- All current-run mastery, diagnostic completion, review status, and stage completion markers were reset.
- Previous exercise files and Git commits were intentionally left in the repository as historical artifacts.
- Previous-run artifacts must not be treated as current-run evidence unless the learner demonstrates the relevant competency again after this reset.
- Next step: run the curriculum's initial diagnostic, then begin Stage 0 from the start.

### 2026-12-30 — Initial diagnostic and Stage 0 environment conceptual checkpoint

- Initial diagnostic complete; self-reported baseline and study/hardware constraints recorded above. Target roles, job horizon and other commitments not confirmed.
- Learner answered integrated conceptual troubleshooting correctly; no actual lab output or exercise files supplied.
- Next: 0.1.11 — Practical Exercise and Mastery Check (create and verify an actual project-local Conda environment on macOS); then Stage 0 remaining topics in curriculum order. Weekly target plan established in docs/WEEKLY_PLAN.md; see ADR-004. No stage or project complete.
