# WEEKLY PLAN — Both Tracks (target, not completion evidence)

- Start: 2027-01-01; target window: September–November 2027 (8–10 months from start). Week 1 begins 2027-01-01; week 43 ends 2027-10-28. Weeks run Friday–Thursday. The 43-week plan targets the longer end; eight months is a stretch, not a promise.
- Learner reported variable availability and slow/thorough preference. Proposed workload for planning only: 20–30 focused hours/week (not a confirmed commitment); actual sustainable hours to be calibrated weekly. This schedule is aggressive for the full curriculum, especially portfolio and Staff+ gates. Extend it if required; never bypass evidence or prerequisites to hit dates.
- Strict order: ML stages 0–14, ML portfolios and final readiness gate; only then DL-0 onward, DL showcases, final DL portfolios and gate. All curriculum sections, §6.2 additions, exercises, required deliverables and retention notes remain authoritative. Each row is a target, not permission to advance. No parallel track progression.
- Hardware: Apple Silicon macOS, <=8 GB RAM, cloud budget up to INR 1,000/month; use small datasets/models, CPU/local work and free/low-cost resources, avoid expensive cloud runs. No assumption of GPU/cloud availability.
- At the start of each week/session read this plan and the authoritative current state; present the week's dated targets, concrete deliverables and mastery checks. At each weekly review/authorized update record actual hours (if supplied), evidence, completed vs carried-over items and next week's adjusted plan. Review after 2 weeks and every 4 weeks thereafter. If behind, roll unfinished work forward and revise target dates; do not mark mastery from attendance or force scope changes. Keep core teaching step-by-step, compress only demonstrated knowledge, prioritize practical evidence, avoid unnecessary internals when not prerequisite. Weekly suggested time split: 35% concepts/derivations, 45% implementation/debugging, 20% review/tests/docs (adapt per stage).

## Target weekly roadmap

| Week | Dates | Stage / gate | Target deliverable / work |
|---|---|---|---|
| 1 | 2027-01-01 to 2027-01-07 | Stage 0 | Environment lab; notebooks/scripts, IDE, pip, Git/CLI, structure, dependencies, configuration/logging/testing/debugging/clean code/reproducibility; reusable template and gate. |
| 2 | 2027-01-08 to 2027-01-14 | Stage 1 | NumPy, Pandas, visualization, SciPy, profiling, testing; Polars/DuckDB literacy and messy-data competency tasks. |
| 3 | 2027-01-15 to 2027-01-21 | Stage 2 | SQL foundations, joins, CTEs, windows, temporal features, DuckDB and point-in-time correctness; training table exercise. |
| 4 | 2027-01-22 to 2027-01-28 | Stage 3 → 4 | Notation/math bridge gate, then EDA, data contracts, label quality and leakage-safe preprocessing; data-quality report and pipeline. |
| 5 | 2027-01-29 to 2027-02-04 | Stage 4b → 5 | Evaluation bridge gate (split/baseline/metrics); linear regression, MSE, gradients, polynomial and regularized regression. |
| 6 | 2027-02-05 to 2027-02-11 | Stage 5 | Logistic regression, likelihood, GLMs/count regression, KNN, Naive Bayes and conditional probability; derivations and coding. |
| 7 | 2027-02-12 to 2027-02-18 | Stage 5 | Trees, bagging, random forests, AdaBoost, gradient boosting, XGBoost/LightGBM/CatBoost concepts, SVM; supervised gate. |
| 8 | 2027-02-19 to 2027-02-25 | Stage 6 | Validation strategies, leakage, learning curves, tuning, thresholds, regression/classification metrics, imbalance and calibration. |
| 9 | 2027-02-26 to 2027-03-04 | Stage 6 | Statistical inference, intervals, bootstrap, quantile/conformal prediction, uncertainty, power, A/B testing and causal reasoning; decision memo and gate. |
| 10 | 2027-03-05 to 2027-03-11 | Stage 7 | Feature engineering, selection, interpretation, SHAP, active/semi-supervised learning, feature consistency; diagnose and improve a model. |
| 11 | 2027-03-12 to 2027-03-18 | Stage 8 | Clustering, PCA/SVD, dimensionality reduction, anomaly detection; applied labs. |
| 12 | 2027-03-19 to 2027-03-25 | Stage 8 | Recommenders/ranking, bandits, retrieval/ANN and classical NLP; applied evaluation and labs. |
| 13 | 2027-03-26 to 2027-04-01 | Stage 8 | Time series, survival/time-to-event, remaining specialized topics including RL foundations; backtesting and stage gate. |
| 14 | 2027-04-02 to 2027-04-08 | Stage 9 | Training pipelines, packaging, validation/data contracts, tracking, registry, data/model versioning, orchestration, Feast, Docker/CI/CD; lifecycle lab. |
| 15 | 2027-04-09 to 2027-04-15 | Stage 10A → 10B | Serving/inference modes gate, then PySpark partitioning/transforms/feature pipelines and scale trade-offs. |
| 16 | 2027-04-16 to 2027-04-22 | Stage 10C | Kafka/event-driven ingestion, streaming feature pipelines, state, backpressure and failure handling; rolling feature/inference lab. |
| 17 | 2027-04-23 to 2027-04-29 | Stage 10D → 10E | Primary cloud fundamentals and deployment gate, then Kubernetes deployment/scale lab; security and cost constraints. |
| 18 | 2027-04-30 to 2027-05-06 | Stage 11 | Monitoring, drift, observability, retraining, rollback and reliability; monitoring and incident lab. |
| 19 | 2027-05-07 to 2027-05-13 | Stage 12 → 13 | ML system design exercises and gate, then responsible ML, security/privacy, governance and professional engineering. |
| 20 | 2027-05-14 to 2027-05-20 | Stage 14 | Research reproduction, benchmarking/ablations, RFC, design review, incident/leadership and stage gate. |
| 21 | 2027-05-21 to 2027-05-27 | Portfolio A | Tabular risk/fraud/churn: requirements, data/SQL, leakage-safe modeling, evaluation and production pipeline. |
| 22 | 2027-05-28 to 2027-06-03 | Portfolio A | Finish serving, CI, monitoring, deployment, documentation, tests and production-readiness review. |
| 23 | 2027-06-04 to 2027-06-10 | Portfolio B | Recommendation/ranking system: candidates, ranking, cold start, metrics, serving, experiments and production quality bar. |
| 24 | 2027-06-11 to 2027-06-17 | Portfolio C | Classical forecasting system: temporal pipeline, backtests, baseline/models, scheduled predictions, monitoring and production quality bar. |
| 25 | 2027-06-18 to 2027-06-24 | Portfolio F | Reusable ML platform: configurable training, versioning, validation, registry, packaging, deployment/monitoring and production quality bar. |
| 26 | 2027-06-25 to 2027-07-01 | Track 1 gate | Portfolio hardening, interview exercises, failed-experiment reasoning, independent evidence audit and prerequisite repairs. No DL until gate passes. |
| 27 | 2027-07-02 to 2027-07-08 | DL-0 → DL-1 | Verify Track 1 gate, neural networks, forward pass, losses, backpropagation, optimization and from-scratch exercises. |
| 28 | 2027-07-09 to 2027-07-15 | DL-1 | Initialization, regularization, gradient/debugging reasoning and foundation mastery gate. |
| 29 | 2027-07-16 to 2027-07-22 | DL-1a → DL-1b | PyTorch tensors/autograd/modules/training loops, then model strategy and tabular-vs-GBDT reasoning; classifier/error-analysis showcase and retention note. |
| 30 | 2027-07-23 to 2027-07-29 | DL-2 | CNNs, vision architectures, augmentation, transfer learning and vision classifier showcase. |
| 31 | 2027-07-30 to 2027-08-05 | DL-2b | CV interpretation, Grad-CAM/saliency, failure analysis, showcase retention note and gate. |
| 32 | 2027-08-06 to 2027-08-12 | DL-3 | NLP sequence models, embeddings, RNN/LSTM/GRU, attention/Transformer foundations, fine-tuning/PEFT and speech literacy. |
| 33 | 2027-08-13 to 2027-08-19 | DL-3 | Classical vs sequence vs Transformer NLP showcase, evaluation, trade-offs, retention note and gate. |
| 34 | 2027-08-20 to 2027-08-26 | DL-3b | Deep time-series forecasting: windowed DNN/Conv1D/LSTM, temporal evaluation, forecasting showcase and retention note. |
| 35 | 2027-08-27 to 2027-09-02 | DL-3c | Representation/self-supervised/multimodal learning, dual encoders, deep recommenders, GNN literacy, retrieval showcase and retention note. |
| 36 | 2027-09-03 to 2027-09-09 | DL-4 | Modern LLM architecture, attention variants/RoPE/GQA/MoE, LoRA math, evaluation; from-scratch component showcase and retention note. |
| 37 | 2027-09-10 to 2027-09-16 | DL-5 | Production DL, distributed training, profiling, mixed precision, memory, inference engines, monitoring and PEFT performance. |
| 38 | 2027-09-17 to 2027-09-23 | DL-5 | Quantization, ONNX, batched API and measured latency/throughput showcase; retention note and gate. |
| 39 | 2027-09-24 to 2027-09-30 | DL-6 | Generative architectures: VAE/GAN/diffusion theory, toy VAE or diffusion showcase, retention note and gate. |
| 40 | 2027-10-01 to 2027-10-07 | DL-7 | Paper reproduction, ablation, benchmarking, Staff-style RFC; retention note and gate. |
| 41 | 2027-10-08 to 2027-10-14 | Portfolio D | Production CV service beyond showcase: deployment, optimized serving, evaluation, testing and monitoring. |
| 42 | 2027-10-15 to 2027-10-21 | Portfolio E | Production NLP/information extraction system beyond showcase: baselines, fine-tuning, evaluation, deployment and monitoring. |
| 43 | 2027-10-22 to 2027-10-28 | Track 2 gate | Complete both DL portfolios and any remaining required stage work; interview/readiness review, final audit, remediation and contingency. |

## Current week — Week 1 (2027-01-01 to 2027-01-07)

- Completed before Week 1: 0.1 Python Environment Setup, including practical 0.1.11 lab and final mastery check (2026-12-31; E-0001). No need to repeat the environment lab. The project-local Conda .venv stays untracked.
- Completed Jan 1: 0.2 notebooks vs scripts and 0.3 IDE workflow (E-0002/E-0003); 3/15 Stage 0 topics mastered including pre-week 0.1. Topic count is not effort or overall mastery percentage.
- Immediate next step and remaining Week 1 targets, in curriculum order: 0.4 pip fundamentals and tooling, 0.5 Git/GitHub, 0.6 Linux, 0.7 structure, 0.8 dependency files/locking, 0.9–0.15 config/env vars/logging/debugging/testing/clean code/reproducibility. Use one reusable template. Exact ordering/depth remains subject to canonical stage and ADR-001 (pip → pyproject → uv).
- End-of-week target: reproducible project template with README, safe config, versioned dependencies, logs, tests and clean recreation evidence; stage gate only if demonstrated. If not, carry remaining work into Week 2; adjust downstream targets. No fixed hours have been committed by learner.

### Suggested daily breakdown (not mandatory; gates override dates)

| Date | Target | Status as of Jan 1 |
|---|---|---|
| Jan 1 | 0.2 notebooks/scripts; 0.3 IDE workflow | MASTERED |
| Jan 2 | 0.4 pip/package management; 0.5 Git/GitHub | Pending |
| Jan 3 | 0.6 Linux/CLI; 0.7 project structure | Pending |
| Jan 4 | 0.8 dependency files, pyproject.toml, uv/locking | Pending |
| Jan 5 | 0.9–0.11 config, environment variables, logging | Pending |
| Jan 6 | 0.12–0.14 debugging, testing, clean code | Pending |
| Jan 7 | 0.15 reproducibility; reusable template and final Stage 0 gate | Pending |

## Weekly review log (append only)

- 2026-12-30: plan established; initial diagnostic complete, environment theory through 0.1.10 conceptually checked; practical evidence pending. No weekly hours or future milestones yet verified.

- 2026-12-30: learner requested January 1, 2027 as the schedule start. Shifted all 43 weeks by two days; existing learning evidence and scope unchanged. December 30–31 are outside the formal weekly schedule.

- 2026-12-31 (pre-Week 1): 0.1 mastered with terminal screenshots and final reasoning gate; E-0001 recorded in ML milestone status. Remaining Week 1 target: 0.2–0.15 and reusable template/gate. Actual hours not provided. No week elapsed; no schedule revision or carryover needed; 43-week dates remain targets.

- 2027-01-01: 0.2 and 0.3 mastered; E-0002/E-0003 verified against learner submissions and GitHub files. Jan 1 suggested target complete; 3/15 topics mastered including pre-week 0.1. Next 0.4 then 0.5 for Jan 2, subject to gates. Actual hours not supplied; no carryover or date revision required yet. Stage 0 deliverable pending.
