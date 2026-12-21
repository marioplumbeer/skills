---
name: plumbeer-skill-creator
description: >-
  Create or update an agent skill following Plumbeer's philosophy and best practices. Use when
  you need to author a new skill, change an existing one, or understand how to structure one. Walks you through a
  four-step process: foundational scaffolding, external specifications, Plumbeer's principles,
  and crafting the final content. Follow the three-pass approach for best results.
compatibility: Works in any Claude environment. No external tools required.
metadata:
  author: plumbeer
  version: "1.0"
  category: skill-creation
---

# Plumbeer Skill Creator

Create agent skills following Plumbeer's philosophy and best practices.

---

## Step 1: Start with /skill-creator (Foundation)

Invoke Anthropic's skill-creator with the Skill tool. Do not write or edit `SKILL.md` by hand first: reading these steps is not running them.

```
Skill(skill: "anthropic-skills:skill-creator", args: "<new skill: what it should do | existing skill: its path, and 'improve it, do not create a new one'>")
```

It handles:
- Skill scaffolding (directory, SKILL.md)
- YAML frontmatter validation
- Basic instruction structure
- Trigger evals and description tuning (needs a working `claude -p`; if it fails with a 401, ask the user to re-authenticate, and record the trigger test as not run)

If the skill is not in your skill list, stop and tell the user. Do not substitute hand-written scaffolding. When updating an existing skill, run this step too: the review catches description and structure drift that edits by hand miss.

---

## Step 2: Apply External Specs (Standards)

Once the skill-creator creates the skeleton, enhance it using:
- [AgentSkills Specification](https://agentskills.io/specification) — YAML fields, progressive disclosure patterns
- [Best Practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) — Claude's official guidance

Study existing skills in `.agents/skills/*/SKILL.md` for patterns.

---

## Step 3: Apply Plumbeer's Philosophy (Customization)

Layer on Plumbeer's approach. These principles shape how to write instructions:

### Principle 1: Ground in expertise, not hypotheticals

Every skill should reflect *actual* patterns you've solved repeatedly. If writing a code-review skill, you have strong opinions about code quality. If building a resume-review skill, you've screened hundreds of resumes.

**Don't write skills for one-off tasks or theoretical problems.**

### Principle 2: Be prescriptive when fragility matters

```markdown
❌ Bad:   "You can use either approach"
✅ Good:  "Always use approach X because [reason].
          Fallback to Y only if [conditions]."
```

When operations are fragile, consistency matters, or a specific sequence is essential—be explicit about *why*.

### Principle 3: Favor defaults, not menus

When multiple tools or approaches work:
- Pick one as the default
- Explain why it's the best choice
- Mention alternatives briefly

This prevents choice paralysis and overwhelm.

### Principle 4: Design coherent units

A skill solves a *class* of problems, not a one-off task:
- ✅ "Code review" (applies to any PR)
- ✅ "End-to-end feature development" (applies to any non-trivial change)
- ❌ "Review my PR from yesterday" (one-off)
- ❌ "Fix this specific bug" (one-off)

**Test**: Can you describe the skill in one sentence? If not, it may be incoherent.

### Principle 5: Validation loops protect against mistakes

For autonomous operations (PR merges, file writes, commits):

```markdown
1. Present the plan to the user:
   - [What you decided]
   - [What will change]
2. Ask: "Proceed?"
3. Only execute after explicit approval
```

This prevents accidental commits, secret leaks, or bad merges.

**Exception:** if the user has already granted a standing permission for a specific, bounded operation (for example "writing files to the output folder needs no confirmation"), write that permission into the skill and skip the prompt for that operation only. Anything outside its bounds, and anything that pays, deletes or changes state, still asks.

### Principle 6: Moderate detail is your target

Too little: "Write good code" is not actionable.
Too much: 40 sections with every edge case is overwhelming.

Target: 5–8 distinct sections. One section per major decision point.

---

## Step 4: Craft the Skill Content

Once you've applied Steps 1–3, write the skill instruction with these substeps:

1. **Use [Amazon's Working Backwards](https://www.amazon.jobs/en/landing_pages/working-backwards)** — Ask clarifying questions. Understand the real problem. Don't assume.

2. **Name the skill** — The `name` field and directory name must start with `plumbeer-` (e.g. `plumbeer-pr-pitch`, `plumbeer-skill-backwards`). Never omit the prefix.

3. **Craft the description** — Imperative phrasing, specific, under 1024 characters. Frame it as an instruction to the agent: "Use this when…"

4. **Map use cases** — Identify 3–5 real scenarios where the skill applies. Include edge cases and non-obvious contexts.

5. **Write procedures** — Favor *how to do X* over *what X produces*. Be prescriptive at fragile points (file writes, merges, deletions).

6. **Build validation gates** — For autonomous operations, always ask before executing: "Proceed?" is not optional.

7. **Document gotchas** — Edge cases, fragile operations, surprises. If an operation can break silently, call it out.

8. **Validate and iterate** — Run through with a test user. Watch for confusion.

9. **Pass the gate, then create a PR** — see below. Clear use cases in description. Link to why this skill matters.

---

## Gate: before opening the PR

Do not open the PR until every line is true or is stated in the PR body as not done, with the reason:

- [ ] Step 1 ran: `anthropic-skills:skill-creator` was invoked via the Skill tool. Say what it changed.
- [ ] `make validate file=.agents/skills/<name>/SKILL.md` and `make test` pass.
- [ ] Trigger test ran (about 10 should-trigger and 10 near-miss queries), or the PR says it did not and why.
- [ ] `name` and directory start with `plumbeer-`.
- [ ] No personal data (names, document or account numbers, amounts) in any skill file.
- [ ] The PR body lists what was verified and what was not.

An unchecked line is reported, never silently dropped.

---

## Tension Between Frameworks

The three frameworks (skill-creator → external specs → Plumbeer's philosophy) may conflict. Resolve in priority order:

1. **Plumbeer's philosophy** (top priority)
2. **External specs**
3. **Skill-creator defaults**

This friction is healthy. You're optimizing for how Plumbeer himself would perform the task.

## Why These Principles

For deeper understanding of the philosophy behind these principles, see [RATIONALE.md](references/RATIONALE.md).
