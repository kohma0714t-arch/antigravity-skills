# RevealJS Presenter — Stage-Gate Critical Review Rubric

This document defines the mandatory independent critical-review and iterative refinement protocol for `revealjs-presenter` across every production stage.
*(Note: If the user is communicating in Japanese, write the escalation report and user-facing summaries in Japanese while keeping rubric criteria exact.)*

---

## 1. Independent Critic Protocol

- **No Self-Grading**: The agent that plans the storyboard or authors the Reveal.js HTML must never grade or approve its own output.
- **Fresh Independent Subagent**: At every gate, invoke `invoke_subagent` with `TypeName: "research"` and `Role: "revealjs-presenter Critical Reviewer"` in a **fresh context** per evaluation iteration.
- **Evidence Required**: The reviewer must inspect the actual outline, generated HTML, CSS rules, speaker notes, and Part 9 Pre-Flight Checklist directly via `read_file` (never from memory), citing specific slide numbers, line numbers, and CSS/HTML snippets.

---

## 2. Pass Criteria & Loop Control

| Item | Rule |
| :--- | :--- |
| **Pass Criteria (`PASS`)** | 1. Total score **>= 85 / 100**<br>2. **0 Blocker defects** (any single Blocker forces `FAIL`)<br>3. **Per-criterion floor**: Every criterion scores **>= 60%** of its maximum weight |
| **On Failure (`FAIL`)** | Refine in strict priority order: `Blocker → Major → Minor`. Re-run any browser/structural verification if applicable, then spawn a **new** independent reviewer subagent to verify fixes and check for regressions. |
| **Iteration Cap** | **Maximum 3 refinement loops** per gate (Draft → Review 1 → Fix 1 → Review 2 → Fix 2 → Review 3 → Fix 3 → Final Review). |
| **Escalation on Cap** | If `PASS` is not reached after 3 iterations, stop looping and present the Section 6 Escalation Report to the user. |
| **Review Logging** | Record iteration scores, key defects resolved, and design decisions in `docs/review-log.md` (or a dedicated review log alongside the deliverable). |

---

## 3. Stage-Gate Rubrics & Blocker Conditions

### Gate 1: Structure & Storyboard Plan (Before HTML Authoring)
| Criterion | Weight | Floor (60%) | Key Deduction Triggers |
| :--- | :---: | :---: | :--- |
| One Concept Per Slide & Assertion-Evidence | 30 | 18 | Multi-topic slides, generic topic titles instead of assertions, bullet-dump walls |
| Opening Clarity & Flow Rhythm | 25 | 15 | Main message unclear in first 2 slides, missing section breaks, weak closing CTA |
| Word Limits & Anti-Pattern Avoidance | 25 | 15 | Exceeding Part 6 word limits, orphan single-slide sections, Part 7 anti-patterns |
| Audience & Duration Alignment | 20 | 12 | Slide count or depth mismatched to audience and target talk length |
| **Total** | **100** | — | — |

- **Blocker Conditions**: Main message missing from first 2 slides / Bullet-list slide plan violating Assertion-Evidence across core slides / Unresolved audience or goal mismatch.

### Gate 2: Final HTML & Pre-Flight Verification (After Authoring & Before Delivery)
| Criterion | Weight | Floor (60%) | Key Deduction Triggers |
| :--- | :---: | :---: | :--- |
| Part 9 Pre-Flight Checklist Full Compliance | 35 | 21 | Any unchecked/failing item in Structure, Content, Visual, Speaker Notes, Technical, Accessibility |
| Visual Hierarchy, Theme Consistency & WCAG AA Contrast | 25 | 15 | Text below `--size-small`, inconsistent accents, contrast < 4.5:1, text baked into images |
| RevealJS Technical Integrity | 20 | 12 | Broken RevealJS 4.6.1 init/CDN links, missing Google Fonts, overflow or broken fragments |
| Speaker Notes Quality & Timing Accuracy | 20 | 12 | Slides missing `<aside class="notes">`, missing transitions, word count mismatched to duration/TTS rules |
| **Total** | **100** | — | — |

- **Blocker Conditions**: RevealJS initialization failure or broken CDN/script tags / Text overflow clipping content / WCAG AA contrast failure on primary text / Missing speaker notes when required by workflow.

---

## 4. Independent Reviewer Prompt Template (`invoke_subagent`)

```markdown
You are the independent Critical Reviewer for `revealjs-presenter`.
Evaluate the stage artifact strictly against the rubric. Do not inflate scores or overlook checklist failures.

- **Target Gate**: {Gate 1 / Gate 2}
- **Iteration**: {1 / 2 / 3} of 3
- **Artifact Files**: {storyboard path / presentation.html}
- **References**: SKILL.md (especially Parts 6, 7, 8, 9), references/critical-review-rubric.md
- **Previous Findings (if Iteration >= 2)**: {list or "None"}

Mandatory Instructions:
1. Directly read the artifact files and cite slide numbers, line numbers, and exact HTML/CSS snippets as evidence.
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
| Criterion | Weight | Floor (60%) | Score | Floor Check | Concrete Evidence (Slide # / Line # / Snippet) |
| :--- | :---: | :---: | :---: | :---: | :--- |
| {Criterion 1} | {X} | {Y} | {Z} | OK / NG | ... |

### Blockers (Must Fix Immediately)
- [ ] **[B-1]** {Slide # / Line #}: {Defect and required fix}

### Major / Minor Improvements
- [ ] **[Major-1]** {Slide #}: {Actionable fix}
- [ ] **[Minor-1]** {Slide #}: {Actionable fix}

### Summary & Next Focus
{Verification of prior fixes, regression check, and next priority}
```

---

## 6. Escalation Template (After 3 Failed Iterations)

```markdown
### Quality Gate Escalation — {Gate Name}
After 3 refinement iterations, the deliverable did not meet all pass criteria (>= 85, 0 Blockers, >= 60% per criterion).

- **Score Trajectory**: Iteration 1 `XX` → Iteration 2 `YY` → Iteration 3 `ZZ`
- **Resolved Items**: {items fixed}
- **Remaining Issues / Blockers**: {unresolved items and root cause}
- **Options for User**:
  1. Split dense slides or trim scope to meet word/layout limits
  2. Switch to a cleaner theme or simpler visual diagram layout
  3. Accept current draft for manual fine-tuning
```
