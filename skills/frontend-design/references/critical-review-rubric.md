# Frontend Design — Stage-Gate Critical Review Rubric

This document enforces an independent, anti-slop critical review loop across Pass 1 (Design Plan) and Pass 2 (Implemented UI) of `frontend-design`.
*(Note: When interacting with the user in Japanese, deliver escalation reports and final summaries in Japanese while keeping rubric checks strict.)*

---

## 1. Independent Critic Protocol

- **No Self-Grading**: The designer/implementer must never validate its own plan or UI code.
- **Fresh Independent Subagent**: At each gate, call `invoke_subagent` (`TypeName: "research"`, `Role: "frontend-design Critical Reviewer"`) in a **fresh context** per review round.
- **Evidence Required**: The reviewer must read the design plan, CSS/tokens, component files, and copy directly, citing exact file paths, line numbers, color hexes, font declarations, and DOM/CSS patterns.

---

## 2. Pass Criteria & Loop Control

| Item | Rule |
| :--- | :--- |
| **Pass Criteria (`PASS`)** | 1. Total score **>= 85 / 100**<br>2. **0 Blocker defects** (any Blocker forces `FAIL`)<br>3. **Per-criterion floor**: Every criterion scores **>= 60%** of its maximum weight |
| **On Failure (`FAIL`)** | Revise in order `Blocker → Major → Minor`, addressing generic AI-slop tells and craft defects, then launch a **new** independent reviewer subagent to re-grade and check for regressions. |
| **Iteration Cap** | **Maximum 3 refinement loops** per gate (Draft → Review 1 → Fix 1 → Review 2 → Fix 2 → Review 3 → Fix 3 → Final Review). |
| **Escalation on Cap** | If `PASS` is not achieved after 3 loops, stop and present the Section 6 Escalation Report to the user. |
| **Review Logging** | Record design tokens, score progression, and rationale in `docs/review-log.md` (or the project design log). |

---

## 3. Stage-Gate Rubrics & Blocker Conditions

### Gate 1: Pass 1 — Design Plan (Color, Type, Layout, Principles)
| Criterion | Weight | Floor (60%) | Key Deduction Triggers |
| :--- | :---: | :---: | :--- |
| Subject-Grounded Distinctiveness & Anti-AI-Slop | 35 | 21 | Falls into generic traits (warm cream `#F4F1EA` + terracotta `#D97757`, acid-green-on-black, broadsheet default, SaaS-card kit) unmotivated by subject |
| Intentional Palette & Typography Rationale | 25 | 15 | Unjustified 4–6 hex tokens, default system/cliché fonts, unclear hierarchy or voice |
| Structural Layout & Hierarchy | 25 | 15 | Generic card grid symmetry, decorative-only borders/eyebrows/numbers (`01/02/03` without sequence) |
| Brief Alignment | 15 | 9 | Fails to identify concrete subject/audience/job or violates explicit brief constraints |
| **Total** | **100** | — | — |

- **Blocker Conditions**: Plan relies on unmotivated AI-slop template patterns / Missing token system (Color/Type/Layout/Principles) / Contradicts explicit client brief direction.

### Gate 2: Pass 2 — Implemented UI & Visual Critique
| Criterion | Weight | Floor (60%) | Key Deduction Triggers |
| :--- | :---: | :---: | :--- |
| Fidelity to Distinct Visual Identity | 30 | 18 | Implementation drifts back to generic SaaS cards or ignores Gate 1 tokens |
| Elimination of Generic Default Tells | 30 | 18 | Contains ALL-CAPS tracked eyebrows, single-word headline accenting, middle-dot meta strings (`A · B · C`), `WORD — fragment`, `→` on buttons/links, staggered card fade-ins |
| Real Copy Quality, Line Length & Legibility | 20 | 12 | Placeholder/cliché copy, line lengths > 80 chars, poor serif/sans line-height or contrast |
| Responsiveness, Purposeful Motion & Code Craft | 20 | 12 | Broken mobile/desktop layout, gratuitous hover/scroll animations, messy CSS/markup |
| **Total** | **100** | — | — |

- **Blocker Conditions**: Unresolved placeholder/lorem text / Presence of prohibited template chrome when not requested by brief / Severe layout breakage or unreadable contrast.

---

## 4. Independent Reviewer Prompt Template (`invoke_subagent`)

```markdown
You are the independent Critical Reviewer for `frontend-design`.
Critique the design artifact ruthlessly for originality, subject grounding, typographic craft, and absence of AI-generated tells.

- **Target Gate**: {Gate 1 / Gate 2}
- **Iteration**: {1 / 2 / 3} of 3
- **Artifact Files**: {design plan / HTML, CSS, TSX components}
- **References**: SKILL.md, references/critical-review-rubric.md
- **Previous Findings (if Iteration >= 2)**: {list or "None"}

Mandatory Instructions:
1. Read all target files directly and cite exact file paths, line numbers, hex values, CSS rules, and copy strings.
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
| Criterion | Weight | Floor (60%) | Score | Floor Check | Concrete Evidence (File:Line / Token / Copy) |
| :--- | :---: | :---: | :---: | :---: | :--- |
| {Criterion 1} | {X} | {Y} | {Z} | OK / NG | ... |

### Blockers (Must Fix Immediately)
- [ ] **[B-1]** {File:Line}: {Defect and required fix}

### Major / Minor Improvements
- [ ] **[Major-1]** {File:Line}: {Actionable fix}
- [ ] **[Minor-1]** {File:Line}: {Actionable fix}

### Summary & Next Focus
{Verification of prior fixes, regression check, and aesthetic critique}
```

---

## 6. Escalation Template (After 3 Failed Iterations)

```markdown
### Quality Gate Escalation — {Gate Name}
After 3 refinement iterations, the design did not meet all pass criteria (>= 85, 0 Blockers, >= 60% per criterion).

- **Score Trajectory**: Iteration 1 `XX` → Iteration 2 `YY` → Iteration 3 `ZZ`
- **Resolved Items**: {items fixed}
- **Remaining Issues / Blockers**: {unresolved items and root cause}
- **Options for User**:
  1. Pivot visual direction (palette/typography/layout concept) from scratch
  2. Simplify page sections to strengthen hierarchy and copy
  3. Accept current implementation and refine details manually
```
