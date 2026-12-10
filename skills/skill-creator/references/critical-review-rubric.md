# Skill Creator — Stage-Gate Critical Review Rubric

This document establishes the independent critical review and iterative refinement loop for skills created or updated via `skill-creator`.
*(Note: When collaborating with a Japanese-speaking user, keep user-facing escalation reports and final summaries in Japanese while grading rigorously against these criteria.)*

---

## 1. Independent Critic Protocol

- **No Self-Grading**: The agent drafting `SKILL.md` or iterating on skill resources must never grade or approve its own draft.
- **Fresh Independent Subagent**: At each gate, invoke `invoke_subagent` (`TypeName: "research"`, `Role: "skill-creator Critical Reviewer"`) in a **fresh context** per review round.
- **Evidence Required**: The reviewer must read the drafted `SKILL.md`, bundled `references/` / `scripts/` / `agents/`, `references/schemas.md`, and eval outputs/benchmarks directly, citing exact file paths, line numbers, frontmatter fields, and eval metrics.

---

## 2. Pass Criteria & Loop Control

| Item | Rule |
| :--- | :--- |
| **Pass Criteria (`PASS`)** | 1. Total score **>= 85 / 100**<br>2. **0 Blocker defects** (any Blocker forces `FAIL`)<br>3. **Per-criterion floor**: Every criterion scores **>= 60%** of its maximum weight |
| **On Failure (`FAIL`)** | Improve in order `Blocker → Major → Minor`, re-run relevant evals or structural checks, then spawn a **new** independent reviewer subagent to re-grade and verify no regressions. |
| **Iteration Cap** | **Maximum 3 refinement loops** per gate (Draft → Review 1 → Fix 1 → Review 2 → Fix 2 → Review 3 → Fix 3 → Final Review). |
| **Escalation on Cap** | If `PASS` is not reached after 3 loops, stop and present the Section 6 Escalation Report to the user. |
| **Review Logging** | Record score progression, trigger accuracy/eval deltas, and structural decisions in `docs/review-log.md` (or the skill workspace evaluation log). |

---

## 3. Stage-Gate Rubrics & Blocker Conditions

### Gate 1: Drafting — New/Updated `SKILL.md` & Bundled Resources
| Criterion | Weight | Floor (60%) | Key Deduction Triggers |
| :--- | :---: | :---: | :--- |
| Intent & Trigger Description Precision | 30 | 18 | Weak or vague `description` frontmatter prone to undertriggering/false triggering, missing "when to use" contexts |
| Instruction Clarity, Reproducibility & Progressive Disclosure | 30 | 18 | Bloated `SKILL.md` (>500 lines without hierarchy), unclear imperatives, unreferenced bundled files |
| Edge Cases, Failure Modes & Safety | 20 | 12 | Missing error handling, environment assumptions, or Principle of Lack of Surprise violations |
| Embedded Quality Gate / Verification Rigor | 20 | 12 | Lacks objective verification or stage-gate self-check guidance where outputs are verifiable |
| **Total** | **100** | — | — |

- **Blocker Conditions**: Invalid or missing YAML frontmatter (`name`, `description`) / Broken references to non-existent bundled files / Unsafe or deceptive instructions / Preserving original `name` violated when updating an existing skill.

### Gate 2: Evaluation & Finalization — Eval Results, Trigger Optimization & Packaging
| Criterion | Weight | Floor (60%) | Key Deduction Triggers |
| :--- | :---: | :---: | :--- |
| Substantive Improvement Backed by Quantitative/Qualitative Evals | 35 | 21 | Claims improvement without real eval/feedback evidence, unaddressed failure assertions |
| Generalization Without Overfitting | 25 | 15 | Narrow rule patches tailored only to test prompts rather than general underlying principles |
| Frontmatter, Schema & Bundled File Integrity | 25 | 15 | `evals.json` / `grading.json` schema mismatches (`references/schemas.md`), stale paths, packaging errors |
| Clear User Presentation & Packaging Readiness | 15 | 9 | Unclear report of before/after scores, missing `.skill` path or review viewer summary when applicable |
| **Total** | **100** | — | — |

- **Blocker Conditions**: Fabricated eval scores or unverified claims / Broken JSON schema or packaging failure / Severe overfitting that degrades core skill behavior.

---

## 4. Independent Reviewer Prompt Template (`invoke_subagent`)

```markdown
You are the independent Critical Reviewer for `skill-creator`.
Audit the drafted or finalized skill rigorously for trigger precision, clarity, generalization, and verifiable evidence.

- **Target Gate**: {Gate 1 / Gate 2}
- **Iteration**: {1 / 2 / 3} of 3
- **Artifact Files**: {target SKILL.md, references/*, scripts/*, evals.json, benchmark/grading logs}
- **References**: SKILL.md, references/schemas.md, references/critical-review-rubric.md
- **Previous Findings (if Iteration >= 2)**: {list or "None"}

Mandatory Instructions:
1. Read all target files directly and cite exact line numbers, frontmatter fields, and eval metrics.
2. Score strictly per references/critical-review-rubric.md (85+ total, 0 Blockers, >= 60% per criterion).
3. Follow the exact output schema in Section 5 of references/critical-review-rubric.md.
```

---

## 5. Mandatory Output Format (Critical Review Report Schema)

```markdown
## Critical Review Report — {Gate Name} (Iteration {N}/3)
- **Verdict**: `PASS` / `FAIL`
- **Total Score**: `XX / 100` (Pass threshold: >= 85)
- **Blocker Count**: `X` (Pass threshold: 0)

### Criterion Breakdown
| Criterion | Weight | Floor (60%) | Score | Floor Check | Concrete Evidence (File:Line / Metric) |
| :--- | :---: | :---: | :---: | :---: | :--- |
| {Criterion 1} | {X} | {Y} | {Z} | OK / NG | ... |

### Blockers (Must Fix Immediately)
- [ ] **[B-1]** {File:Line}: {Defect and required fix}

### Major / Minor Improvements
- [ ] **[Major-1]** {File:Line}: {Actionable fix}
- [ ] **[Minor-1]** {File:Line}: {Actionable fix}

### Summary & Next Focus
{Verification of prior fixes, regression check, and generalization assessment}
```

---

## 6. Escalation Template (After 3 Failed Iterations)

```markdown
### Quality Gate Escalation — {Gate Name}
After 3 refinement iterations, the skill did not meet all pass criteria (>= 85, 0 Blockers, >= 60% per criterion).

- **Score Trajectory**: Iteration 1 `XX` → Iteration 2 `YY` → Iteration 3 `ZZ`
- **Resolved Items**: {items fixed}
- **Remaining Issues / Blockers**: {unresolved items and root cause}
- **Options for User**:
  1. Refine target scope or split large instructions into `references/`
  2. Expand or adjust eval test cases to clarify expected behavior
  3. Accept the current skill build and iterate further with direct user feedback
```
