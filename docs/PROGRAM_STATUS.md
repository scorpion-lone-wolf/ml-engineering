# PROGRAM STATUS — Global Track Gate

> This is the compact global resume point. Keep it current at the end of meaningful sessions.

## Current Snapshot — AUTHORITATIVE (fresh run after 2026-12-03 reset)

- **Program state:** ACTIVE
- **Active track:** Track 1 — Classical ML + Production ML/MLOps
- **Track 1 state:** ACTIVE
- **Track 2 state:** LOCKED
- **Current Track 1 stage:** Stage 0 — Environment and Engineering Setup
- **Current sub-stage/topic:** 0.4 — Package management and pip
- **Last verified completed item (this run):** 0.3 IDE workflow MASTERED (2027-01-01); 0.2 notebooks/scripts and 0.1 environment setup also MASTERED
- **Blocking prerequisite gap:** None recorded; detailed sys.path entries deferred and native extension return-conversion check not closed (non-blocking)
- **Reset rule:** Pre-reset history is reference only; ADR-001, ADR-002 and ADR-003 remain Accepted.
- **Last updated:** 2027-01-01

## Exact Global Next Action

Resume Stage 0 at 0.4 — Package management and pip. Deep Learning remains locked. Read docs/WEEKLY_PLAN.md after the normal startup read order and report the current week's goals and deliverable; preserve mastery gates and revise weekly targets when needed.

## Exact Next Teaching Step

Start 0.4 with direct vs. transitive dependencies and the problem of compatible versions/dependency resolution. Verify already-demonstrated pip/interpreter knowledge briefly rather than repeat 0.1–0.3; teach one concept at a time. Cover pip fundamentals before pyproject.toml and uv per ADR-001. After the 0.4 gate, move to 0.5 Git/GitHub.

## Exact Next Practice / Engineering Step

Use the existing Stage 0 project-local Conda .venv to inspect installed packages and their dependency metadata (e.g., pip list/show/check), predict effects of installs/version constraints, and verify outcomes with small safe exercises. Use a disposable environment for intentional conflicts if needed. Require learner reasoning and actual evidence; review pushed code and accept pasted terminal outputs per ADR-005. No Stage 0 completion until template and gate pass.

## Current weekly target

Current Week 1 (2027-01-01 to 2027-01-07): 0.1–0.3 mastered, 3/15 topic count; Jan 1 suggested targets complete. Jan 2 suggested targets: 0.4 package management and 0.5 Git/GitHub. Finish 0.4–0.15 and Stage 0 template/gate if mastery permits. Aim for both tracks and all required projects within 8–10 months; 43-week target plan in docs/WEEKLY_PLAN.md, not a completion promise. Variable study hours; no fixed commitment. ADR-004 preserves weekly planning and gate constraints.

---

## Pre-Reset Snapshot — HISTORICAL (superseded by the 2026-12-03 reset; do not resume from here)

- **Program state:** ACTIVE
- **Active track:** Track 1 — Classical ML + Production ML/MLOps
- **Track 1 state:** ACTIVE
- **Track 2 state:** LOCKED
- **Current Track 1 stage:** Stage 1 — ML Python Ecosystem Checkpoint
- **Current sub-stage/topic:** Stage 1 SciPy where relevant — `scipy.spatial` distances next
- **Last verified completed item:** SciPy sparse matrices completed for Stage 1 scope, including COO/CSR/CSC representation reasoning, sparse matrix-vector multiplication, memory reasoning, format selection, and final mastery gate
- **Blocking prerequisite gap:** None blocking Stage 1. Probability/statistics baseline is near-zero and will be taught contextually when required.
- **Initialized:** 2026-09-14

## Pre-Reset Global Next Action — HISTORICAL

Continue **Track 1 Stage 1 — ML Python Ecosystem Checkpoint**. Deep Learning remains locked.

## Pre-Reset Next Teaching Step — HISTORICAL

Begin `scipy.spatial` distances from first principles: establish what distance means in 1D and 2D, derive Euclidean distance manually, extend the reasoning to multiple features, and only then introduce SciPy distance APIs.

## Pre-Reset Next Practice / Engineering Step — HISTORICAL

Work through manual distance calculations and prediction checks before adding any new code. Connect distance reasoning to ML use cases such as KNN and clustering, including why feature scale matters.

---

## Track Gate Table

| Track | State | Entry Requirement | Exit Requirement |
|---|---|---|---|
| Track 1 — Classical ML + Production | ACTIVE | Program start | All Track 1 stages/projects/readiness criteria passed with evidence |
| Track 2 — Deep Learning | LOCKED | Track 1 explicitly `COMPLETE` + final readiness gate passed | All DL stages/projects/readiness criteria passed with evidence |

## Track 1 → Track 2 Unlock Checklist

All must be true before changing Track 2 to `ACTIVE`:

- [ ] Every required Track 1 stage/sub-stage completion gate passed
- [ ] Required Track 1 portfolio work completed to the curriculum quality bar
- [ ] Classical ML/statistics/experimentation readiness demonstrated
- [ ] Production/MLOps/scale/reliability readiness demonstrated
- [ ] ML system-design readiness demonstrated
- [ ] Research-literacy / Staff+ Track 1 gate demonstrated
- [ ] `ML/docs/ML_LEARNING_STATE.md` has no unresolved core prerequisite gap
- [ ] `ML/docs/ML_MILESTONE_STATUS.md` marks final Track 1 readiness `COMPLETE`
- [ ] Track 1 completion recorded in the history below

---

## Status History — Append Only

### 2026-09-14 — Program initialized

- Track 1 set to `ACTIVE — INITIAL SETUP`.
- Track 2 set to `LOCKED`.
- No learning or implementation milestones were fabricated as complete.
- Initial next action: first-ever Track 1 diagnostic/setup flow.

### 2026-09-16 — Initial diagnostic completed; Stage 0 environment isolation demonstrated

- Learner baseline recorded across SQL, ML exposure, probability/statistics, NumPy/Pandas, Git/Linux, Docker, AWS, study capacity, and interview horizon.
- Stage 0 moved from initial setup to active learning.
- Project-local Conda environment creation/activation and interpreter verification demonstrated.
- ADR-001 records Conda as the local environment/interpreter manager, with pip fundamentals taught before uv is introduced.
- Exact next topic: dependency declaration and reproducibility with `pyproject.toml` and lockfiles.


### 2026-09-16 — Stage 0 project structure implementation verified

- Verified the pushed `ML/exercises/stage_00_project_structure/` exercise in the repository.
- Reusable package/module code and runnable script are present and match the earlier successful terminal output.
- Packaging/project-structure internals remain in the learner review queue; implementation is accepted without falsely marking conceptual mastery.
- Exact next topic: configuration vs. environment variables vs. secrets.


### 2026-09-19 — Configuration, logging, and testing checkpoint verified

- Implemented environment-driven log level and validated batch-size configuration with defaults, type conversion, positive-value validation, and fail-fast errors.
- Implemented Python logging with runtime log-level filtering, module logger usage, correct WARNING vs. ERROR branching, and avoidance of logging secrets.
- Added pytest as a development dependency and verified unit tests for cleaning behavior, boundary cases, environment-driven configuration, expected exceptions, monkeypatch isolation, and parameterized non-positive values.
- Testing nuance retained: a failed assertion proves actual behavior differs from the test expectation; the defect can be in application code, test expectation, or test setup.
- Stage 0 remains ACTIVE. Exact next topic: debugging fundamentals.


### 2026-09-19 — Debugging fundamentals learning checkpoint completed

- Learner practiced the debugging loop: define expected vs. actual behavior, reproduce, isolate, inspect relevant state, form a hypothesis, test the hypothesis, make a minimal fix, and verify.
- Learner correctly distinguished a hypothesis from an inspection technique after correction and applied the process to arithmetic and Stage 0 configuration examples.
- Reinforced that the crash/error location is not always the root-cause location, and that silent fallback can be more dangerous than a clear failure for invalid explicit configuration.
- No new implementation artifact was created for this checkpoint, so no implementation evidence was fabricated.
- Stage 0 remains ACTIVE. Exact next topic: Git/GitHub workflow and `.gitignore` checkpoint.


### 2026-09-20 — Git/GitHub and `.gitignore` checkpoint completed

- Learner correctly explained working tree/unstaged state, staging/index after `git add`, local commits, and remote publication via `git push`.
- Learner correctly explained that `.gitignore` applies to intentionally untracked files and does not retroactively remove already-tracked files from history.
- Learner correctly identified that an already-committed/pushed secret must be treated as exposed and rotated/revoked; history cleanup may also be required.
- Repository root `.gitignore` already contains Stage 0-relevant exclusions including `.venv/`, `.env`, `__pycache__/`, `.pytest_cache/`, coverage/build artifacts, and generated Python files.
- Learner reported the practical `git status` / `git check-ignore -v` verification succeeded; command output was not independently captured in chat.
- Stage 0 remains ACTIVE. Exact next topic: basic Linux/CLI checkpoint.


### 2026-09-20 — Basic Linux/CLI conceptual checkpoint completed

- Learner correctly explained parent-directory navigation with `cd ..`, copy vs. move semantics, overwrite vs. append redirection, and stdout-to-stdin piping.
- Covered `pwd`, `cd`, `ls`, `mkdir`, `rm`, `cp`, `mv`, `cat`, `less`, `which`, environment variables, stdin/stdout/stderr, pipes, and output redirection.
- Corrected terminology: `|` is a pipe, not pip; it connects stdout from the left command to stdin of the right command.
- No new repository artifact was created for this conceptual checkpoint.
- Stage 0 remains ACTIVE. Exact next topic: Python packaging mental-model review.


### 2026-09-20 — Python packaging mental-model review completed

- Learner correctly distinguished `.venv/` as the Python environment from `src/` as the source-layout directory and `ml_stage0/` as the importable package.
- Learner correctly identified `config.py` as a module and explained why a src-layout package may not be importable until the environment is configured through installation.
- Learner correctly explained `python -m pip install -e .`: use pip from the selected Python, install the project in the current directory in editable/development mode, read project/build metadata from `pyproject.toml`, and make the development source importable.
- Important refinement retained: editable mode is still an installation; the exact mechanism is build-backend dependent and should not be memorized simply as “a symlink.”
- Ordinary Python source edits are reflected without reinstalling after an editable install; packaging metadata or compiled-extension changes can require reinstall/rebuild.
- Packaging/src-layout/editable-install review item is now closed.
- Stage 0 remains ACTIVE. Exact next topic: clean-code fundamentals.


### 2026-09-21 — Clean-code checkpoint completed

- Verified pushed commit `3f8999af2dce00c8e55e42311aa00ff2f20b2070` in the repository.
- `src/ml_stage0/config.py` now preserves the original integer-conversion exception as the cause of the clearer configuration error using `raise ... from exc`.
- `scripts/demo_cleaning.py` now has an explicit `main() -> None` application entry point guarded by `if __name__ == "__main__":`.
- Learner demonstrated clean-code reasoning around focused responsibilities, accurate naming, avoiding duplicated preprocessing logic, mutation awareness, useful type hints, and avoiding premature abstraction.
- Repository contents were independently verified; local test execution was not independently observed in this checkpoint.
- Stage 0 remains ACTIVE. Exact next topic: reproducibility checkpoint.


### 2026-09-21 — Clean-code runtime verification completed

- Verified the follow-up cleanup commit on `master`: the invalid-count comprehension now uses the clearer `cleaned_age` variable name.
- Learner provided terminal evidence showing all 9 pytest cases passed after the refactor.
- Learner also provided runtime output showing INFO configuration logs, the expected all-invalid ERROR log, and the resulting cleaned list of `None` values.
- Clean-code checkpoint is fully complete with repository and runtime evidence.
- Exact next topic remains: reproducibility checkpoint.


### 2026-09-22 — Reproducibility dependency layer verified

- Learner derived the reproducibility model across code version, runtime, dependencies, configuration, inputs, and execution procedure.
- Generated and committed `ML/exercises/stage_00_project_structure/requirements.lock` using uv's pip-compatible compile workflow; the lock records pytest plus its transitive dependencies at exact resolved versions.
- Demonstrated `uv pip sync requirements.lock --dry-run`, correctly predicted that the editable local project would be removed because it is not part of the external dependency lock, then performed the actual sync.
- Reinstalled the current source checkout with `uv pip install -e .`; learner-provided runtime evidence then showed 9/9 pytest cases passing and the demo script producing the expected current output.
- Repository commit `60b6ab5c24f0913ffbe5a5812ccdad38b38de2da` is verified for the lockfile addition.
- Open correction: that commit also changed `requires-python` from the compatibility range `>=3.11` to `==3.14.7`. The exact tested runtime should be documented separately from project compatibility, so this must be corrected before the reproducibility checkpoint closes.
- `.env.example` is not yet present in the pushed repository; configuration documentation therefore remains open.
- Stage 0 remains ACTIVE. Exact next work: finish runtime/configuration/README reproducibility, verify clean recreation, then perform the final Stage 0 audit including IDE workflow.


### 2026-09-22 — Python compatibility declaration corrected

- Verified commit `50bb70d42a72859eae5e143d77ebc6156eadca5c` restoring `requires-python = ">=3.11"` in the Stage 0 project.
- This correctly separates project compatibility from the exact tested development runtime (Python 3.14.7), which still needs to be documented in the reproducible setup instructions.
- The committed dependency lock remains intact.
- `.env.example` and the README/setup refresh are not yet present, so the reproducibility checkpoint remains open.


### 2026-09-23 — Reproducibility checkpoint completed

- Verified repository artifacts now include the committed exact dependency lock, corrected project compatibility declaration, committed `.env.example`, and README setup instructions documenting Python 3.14.7 as the tested runtime.
- README now documents the actual Conda → locked dependency sync → editable install → configuration → tests → application workflow and the current expected demo output.
- Learner reported successful clean recreation from a fresh clone using the documented workflow.
- Runtime recreation evidence is learner-reported rather than independently captured terminal output in this checkpoint.
- Reproducibility checkpoint is closed. Exact next topic: the remaining explicit IDE workflow checkpoint, followed by the final Stage 0 audit/mastery gate.


### 2026-09-23 — IDE workflow checkpoint completed

- Learner uses VS Code for the Stage 0 project.
- Integrated terminal was activated with the project-local Conda environment at `.venv`; `which python` resolved to the project-local interpreter and `python --version` reported Python 3.14.7.
- Initial pytest failure correctly exposed that pytest was not installed in that local environment; dependency synchronization fixed the environment rather than masking the issue.
- Learner then reported the IDE workflow completed successfully with all 9 pytest cases passing.
- IDE workflow checkpoint is complete. Exact next work: final Stage 0 curriculum/reusable-template audit and mastery gate.


### 2026-09-23 — Stage 0 completed

- Final Stage 0 audit found all required curriculum items covered with repository and learning evidence.
- Learner correctly explained why reusable preprocessing such as `clean_age` should live in shared modules rather than be duplicated across notebooks/training/testing/inference, explicitly identifying drift/inconsistency risk.
- Learner correctly described Jupyter notebooks as appropriate for exploration, prototyping, and quick proofs of concept, with stable reusable logic moved into Python modules for production/reuse.
- The reusable Stage 0 project template includes a src-layout package, configuration, logging, tests, dependency metadata, exact dependency lock, safe configuration template, documented reproducible setup, and verified IDE workflow.
- Stage 0 is COMPLETE. Exact next stage: Stage 1 — ML Python Ecosystem Checkpoint.


### 2026-09-26 — Stage 1 NumPy diagnostic progress

- Learner correctly demonstrated shape/ndim reasoning, axis-based aggregation, 1D-vs-2D array distinction, broadcasting compatibility, boolean masking, combined boolean conditions, and vectorized filtering/transformation.
- Broadcasting initially exposed a singleton-dimension misconception; after correction, learner successfully reasoned through harder 3D broadcasting cases using right-to-left comparison and the dimension-equal-or-one rule.
- Boolean masking initially exposed a gap between a comparison mask and the selected values; after correction, learner demonstrated correct mask construction and filtering with compound conditions.
- Vectorization is now demonstrated conceptually and practically: learner correctly expressed even-number filtering and multiplication as `x[x % 2 == 0] * 10`, explained the boolean mask, selected values, and vectorized transformation, and predicted the final output.
- NumPy diagnostic is not yet fully closed because indexing/slicing still needs one explicit check before moving to Pandas.


### 2026-09-30 — NumPy diagnostic closed; Pandas merge validation reached

- NumPy diagnostic was completed through the final integrated check: shapes/axes, broadcasting, masking, indexing/slicing, reshape, transpose, dtype basics, numerical operations, vectorization, and element-wise vs dot-product reasoning.
- Pandas diagnostic progressed through Series vs DataFrame, loc/iloc, filtering, missing values, dtype conversion and dirty numeric parsing, derived columns, groupby/aggregations, sorting, uniqueness/counts, duplicates, merge/join types, join cardinality, table grain, row multiplication, and merge validation.
- Merge-validation understanding demonstrated for one-to-one, one-to-many, many-to-one, and permissive many-to-many validation; learner correctly selected the strictest expected validation mode.
- Exact next topic: row-count validation before/after merges, including silent row loss and unexpected row growth.


### 2026-10-01 — Pandas diagnostic completed

- Final integrated Pandas diagnostic passed.
- Demonstrated Series/DataFrame reasoning, loc/iloc, filtering, missing values, dtype conversion, string cleaning, datetime parsing/filtering, grouping/aggregation, duplicates, merge types, cardinality, validation, row-count/grain reasoning, and common debugging checks.
- Minor precision retained: a merged row represents one matching pair at the resulting grain; repeated keys can create multiple rows per entity.
- Exact next topic: Matplotlib / visualization diagnostic.


### 2026-10-02 — Visualization diagnostic completed

- Matplotlib / visualization diagnostic passed.
- Demonstrated line, bar, histogram, scatter, labels/titles, legends, plot selection, trend/distribution/relationship interpretation, misleading-axis awareness, clutter awareness, and association-vs-causation discipline.
- Precision corrections retained: distinguish overall trend from linear/strictly increasing behavior; histogram y-axis is frequency per bin; bar height is any numeric metric, not only count; do not infer distribution family or causality from a chart alone.
- Exact next topic: SciPy where relevant.


### 2026-10-04 — Teaching contract made non-negotiable

- ADR-002 records the program-wide understanding-first teaching contract.
- Instruction must be step by step, use simple precise language, avoid unexplained jumps, and use examples that directly illuminate the mechanism being taught.
- Topic completion is subordinate to demonstrated understanding.
- Learner reports zero prior SciPy knowledge; SciPy will therefore be taught from first principles with code, not handled as a compressed diagnostic.
- Exact next topic: sparse matrices from first principles.


### 2026-10-09 — SciPy sparse matrices completed

- Stage 1 SciPy sparse-matrix scope passed a strict final mastery gate.
- Learner independently derived COO, CSR, and CSC representations; explained `data`, `indices`, and `indptr`; handled empty rows/columns; selected formats by construction/access pattern; and reasoned through sparse matrix-vector multiplication.
- Learner demonstrated dense-vs-sparse memory reasoning, including that CSR stores one index per stored entry plus row-boundary metadata and that sparse storage is not automatically smaller than dense storage.
- Verified pushed exercise at `ML/exercises/stage_01_scipy/scripts/sparse_basics.py`, covering dense inspection, COO, CSR, CSC, row/column inspection, matrix-vector multiplication, and dense-vs-CSR array-storage comparison.
- Exact next teaching topic: `scipy.spatial` distances from first principles; do not skip directly to APIs.


### 2026-12-03 — Progress reset / fresh run (recorded here on 2026-12-12)

- Learner requested a complete restart of Track 1 progress with the curricula unchanged.
- `ML/docs/ML_LEARNING_STATE.md` and `ML/docs/ML_MILESTONE_STATUS.md` were reset on 2026-12-03; this global file was missed at the time and has now been corrected.
- All history entries above (2026-09-14 → 2026-10-09) are pre-reset history. They remain for reference but are not current-run evidence.
- Pre-reset exercise folders under `ML/exercises/` were removed from the working tree in commit `e747339`; paths referenced in the history above exist only in Git history.
- ADR-001 and ADR-002 remain Accepted across the reset (see ADR-003).
- Exact next action: initial diagnostic, then Stage 0 from the beginning.

### 2026-12-30 — Fresh-run diagnostic and environment conceptual checkpoint

- Diagnostic completed; self-report recorded in active learning-state profile. Conceptual environment coverage 0.1.1–0.1.10, with minor deferrals recorded and corrected pip lookup misconception.
- No implementation evidence or stage completion; exact next action: 0.1.11 — Practical Exercise and Mastery Check (create and verify an actual project-local Conda environment on macOS).
- Learner requested 8–10 month full-program target and weekly milestones. Added ADR-004 and docs/WEEKLY_PLAN.md; strict gates and curricula unchanged.

### 2026-12-30 — Weekly schedule date adjustment

- Learner requested January 1, 2027 as formal Week 1 start; all 43 weeks shifted accordingly. No learning or milestone changes. Resume at 0.1.11.

### 2026-12-31 — Stage 0 environment mastery passed

- 0.1.11 practical lab and final prediction check passed with learner terminal screenshots and explanations (E-0001). Environment setup 0.1 MASTERED, Stage 0 remains in progress; Track 2 LOCKED.
- Non-blocking review deferrals remain. No Stage 0 template completed, no source files submitted for commit, no study hours supplied. Weekly plan dates and gates unchanged; progress precedes formal Week 1.
- Exact continuation: 0.2 Jupyter notebooks vs. Python scripts.

### 2027-01-01 — Notebook/script and IDE workflow mastery passed

- 0.2 and 0.3 MASTERED (E-0002/E-0003). GitHub exercise files reviewed; actual runtime output learner-provided or saved in notebook, debugger learner-reported. Stage 0 PRACTICING, Track 2 LOCKED.
- Today's suggested targets complete; 3/15 Stage 0 topics mastered. Remaining dates unchanged. GitHub-first exercise review preference accepted (ADR-005).
- Exact continuation: 0.4 package management and pip, then 0.5 Git/GitHub if gate passes.
