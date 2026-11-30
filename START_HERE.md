# Start here | Computer Science Knowledge
Repository: Sonkhe-Shongwe/Computer-Science-Knowledge; branch main.

## Continuation protocol
1. Resolve the current branch HEAD and read the governing documents at that revision. Read [AGENTS.md](AGENTS.md), [CONTINUATION_STATE.json](CONTINUATION_STATE.json), [PROGRESS_REGISTER.json](PROGRESS_REGISTER.json) and [DECISIONS.md](DECISIONS.md) first.
2. Read [MASTER_INDEX.md](MASTER_INDEX.md), [CURRICULUM_AUDIT.md](CURRICULUM_AUDIT.md), [DOCUMENTATION_STANDARD.md](DOCUMENTATION_STANDARD.md), [PRODUCTION_WORKFLOW.md](PRODUCTION_WORKFLOW.md), [Design-System/README.md](Design-System/README.md) and [Design-System/DESIGN_STANDARD.md](Design-System/DESIGN_STANDARD.md). Retrieve relevant topic files and QA evidence as needed.
3. Reconcile state with actual files, commits, build runs and acceptance evidence. A manifest alone is not proof. Recover incomplete work and distinguish historical from current evidence. Do not assume owner approval. Verify the frozen first-year tree against the D15 baseline in CONTINUATION_STATE.json.
4. Execute the highest-priority authorised unfinished task; apply project policies and acceptance gates. Diagnose failures before retrying, avoid concurrent writes to main during publishing, preserve originals and never force push. D15 prohibits writes anywhere under 01-First-Year/ without explicit owner unlock.
5. After each coherent milestone, validate results, update all affected unfrozen continuity records and publish/read back an interruption-safe checkpoint. Report earned progress, exact evidence, limitations, blockers and next action. If blocked at an owner-only boundary, provide the precise action and stop. Do not merely plan work that can be executed now.

## Authority and source of truth
AGENTS.md and applicable owner decisions govern authority; standards and production workflow govern acceptance. CONTINUATION_STATE.json is the current operational checkpoint; PROGRESS_REGISTER.json tracks reference-level status. Actual verified artifacts and run evidence establish earned completion. Resolve contradictions explicitly and update stale summaries. Do not treat a historical record as a current instruction. Never relax approval gates or claim unverified progress.

## Reusable continuation prompt
Continue `Sonkhe-Shongwe/Computer-Science-Knowledge` on `main`. Read `START_HERE.md` and its governing references at verified live HEAD. Reconcile actual state, recover unfinished work and execute the highest-priority authorised task. Preserve established decisions, constraints and approval boundaries. Validate results, publish and verify an interruption-safe checkpoint, update continuity records, and report evidence, progress, blockers and the next action. Do not repeat completed work or invent progress.
