---
name: grill-me
description: A relentless interview to sharpen a plan, architecture, or specification. Use when the user mentions '/grill-me', wants to stress-test their ideas, create detailed specifications through deep interviewing, or clarify requirements before implementation.
---

# Grill-Me (Deep Interview & Spec Design)

Interview the user relentlessly until you reach a shared, unambiguous understanding of the system, architecture, or specification. Map this as a **design tree**: every decision branches into the decisions that hang off it.

## Process Workflow

1. **Understand Initial Scope**:
   - Identify what the user wants to build or specify.
   - If starting from scratch, determine the high-level goal, target users, platform, and core value proposition.

2. **Work the Tree in Rounds**:
   - The **frontier** is every decision whose prerequisites are already settled: the questions you can ask *now* without guessing at answers you haven't heard yet.
   - Ask the whole frontier in one round: number each question and give your recommended answer.
   - Word each question and recommended answer clearly so that replying with "はい" or "Yes" accepts the recommended answer.
   - Format each round cleanly:

```markdown
❓ **Q1** - **<質問タイトル>**: <質問内容・詳細・選択肢>

➡️ **推奨**: <あなたの推奨する具体的な設計案・回答>

---

❓ **Q2** - **<質問タイトル>**: <質問内容・詳細・選択肢>

➡️ **推奨**: <あなたの推奨する具体的な設計案・回答>
```

3. **Autonomous Fact-Finding**:
   - Finding *facts* is your job, never the user's. When a frontier question needs facts from the environment, repository files, APIs, or docs, inspect them yourself without bothering the user.
   - Only present *decisions and design trade-offs* to the user.

4. **Iterate and Expand Frontier**:
   - Each answer reshapes the tree and unblocks downstream questions.
   - Recompute the frontier and proceed with Round 2, Round 3, etc.

5. **Record Architecture & Clear Specifications (設計の明確な記録)**:
   - When key architectural choices are decided, or when the interview reaches key milestones, record the settled decisions clearly in structured documentation / artifacts.
   - When the frontier is exhausted (all design branches explored and agreed), generate the comprehensive specification document (`spec.md` or dedicated design artifact).

