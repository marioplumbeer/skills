---
name: plumbeer-pump-to-obsidian
description: >-
  Capture context from a source — the current Claude session (Claude Code,
  cowork, or chat), a YouTube video transcribed via yt-dlp, or a web
  article/newsletter post — and push it as a new note into Plumbeer's Obsidian
  vault on GitHub (marioplumbeer/obsidian). Use when the user says "pump to
  obsidian", "save this to my vault/obsidian", "send this session to my
  notes", "pump this video/article to obsidian", or pastes a YouTube or
  article URL wanting it captured as a note. Researches citations before
  drafting. Always shows a plan for approval before opening a PR, then
  auto-merges once approved.
compatibility: >-
  Requires git and an authenticated GitHub CLI (gh). Targets the
  marioplumbeer/obsidian repository; not suitable for other vaults. YouTube
  sources additionally require yt-dlp installed and on PATH. Article sources
  require WebFetch (or the web-fetch agent) and WebSearch.
metadata:
  author: plumbeer
  version: "2.2"
  category: knowledge-management
---

# Pump to Obsidian

Distill a source into a clean Obsidian note and land it in the vault via a
pull request. Plan first, get approval, open the PR, auto-merge.

**Default target repo:** `marioplumbeer/obsidian`

Work through the phases in order. Do not skip a phase or pass a gate without
meeting its condition.

```
- [ ] Phase 1: Identify source + gather context
- [ ] Phase 2: Draft note + present plan (GATE: approval)
- [ ] Phase 3: Open PR
- [ ] Phase 4: Auto-merge + report
```

## Phase 1 — Identify source & gather context

Each source type is a self-contained reference file with its own gather
steps, destination rule, note template, and gotchas. Pick the matching row,
read that file in full, and follow it exactly — this file (SKILL.md) does not
duplicate that content.

| Source | When | Reference |
|---|---|---|
| Claude session (default) | No other source is named | [references/session-source.md](references/session-source.md) |
| YouTube video | User gives a YouTube URL, or asks to "pump this video" | [references/youtube-source.md](references/youtube-source.md) |
| Web article / newsletter | User gives an article or newsletter URL (any non-YouTube web page), or asks to "pump this article/post" | [references/article-source.md](references/article-source.md) |

Adding a new source type later (a PDF, a podcast feed) means
adding one row here and one new `references/<source>-source.md` file — never
grow this file inline with another source's steps.

## Phase 2 — Draft note + present plan

Using the destination rule and template from the source's reference file,
build the note in memory, then show the user a **plan** before touching the
repo. The plan must state:

1. **Target**: repo (`marioplumbeer/obsidian`), branch name, and file path.
2. **Filename**: per the source reference file's Destination section.
3. **Preview**: the full note content (frontmatter + body) so the user sees
   exactly what lands in the vault, with citations already inline.
4. **Citations**: each link marked *from the source* or *found independently*,
   plus anything left unlinked because no credible source was found.

Before drafting, skim the vault's `README.md` and existing folder structure
(`people/`, `leadership/`, `startups/`, etc.) so filenames, folders, and tags
match its actual conventions rather than assumptions.

**GATE:** Present the plan and wait for explicit approval. If the user requests
changes, revise and re-present. Do not proceed to Phase 3 until they approve.

## Phase 3 — Open PR

Operate on `marioplumbeer/obsidian` with the GitHub CLI (`gh`). Pass
`--repo marioplumbeer/obsidian` (or the `repos/marioplumbeer/obsidian/...` API
path) on **every** call, so nothing can land in the repo of the current
session. Check `gh auth status` first; if `gh` is not authenticated, tell the
user and stop.

Write the approved note to a scratch file outside the vault checkout, then:

1. Determine the default branch and its head commit:
   ```
   gh api repos/marioplumbeer/obsidian --jq .default_branch
   SHA=$(gh api repos/marioplumbeer/obsidian/git/ref/heads/<default> --jq .object.sha)
   ```
2. Create the branch `pump/YYYY-MM-DD-<slug>`:
   ```
   gh api repos/marioplumbeer/obsidian/git/refs \
     -f ref="refs/heads/pump/YYYY-MM-DD-<slug>" -f sha="$SHA"
   ```
3. Commit the note to that branch (single file), path and content from the
   approved plan. Message: `Add note: <title>`. Single-quote the message so a
   `$` in the title is not expanded:
   ```
   gh api -X PUT repos/marioplumbeer/obsidian/contents/<path> \
     -f message='Add note: <title>' \
     -f content="$(base64 < <scratch-file> | tr -d '\n')" \
     -f branch="pump/YYYY-MM-DD-<slug>"
   ```
   When extending an existing note, add `-f sha=<current blob sha>` (from
   `gh api repos/marioplumbeer/obsidian/contents/<path> --jq .sha`), or the
   call fails.
4. Open the PR (not a draft: Phase 4 merges it):
   ```
   gh pr create --repo marioplumbeer/obsidian --base <default> \
     --head pump/YYYY-MM-DD-<slug> \
     --title 'Pump to Obsidian: <title>' --body-file - <<'EOF'
   <short summary of what the note captures>

   Generated via the plumbeer-pump-to-obsidian skill.
   EOF
   ```

Report the PR number and URL.

## Phase 4 — Auto-merge + report

Once the PR is open (approval was already granted in Phase 2):

1. Squash merge and delete the branch:
   ```
   gh pr merge <number> --repo marioplumbeer/obsidian --squash --delete-branch
   ```
2. If the merge is blocked (branch protection, required checks, conflicts),
   do **not** force it — report the blocker and the PR URL so the user can
   resolve or merge manually.
3. Confirm the result instead of assuming it:
   ```
   gh pr view <number> --repo marioplumbeer/obsidian --json state,mergeCommit
   ```
   On success, report: note path in the vault, PR URL, and merge commit.

## Gotchas

These apply regardless of source. Source-specific gotchas (transcript
handling, citation rules, etc.) live in that source's reference file.

- **Vault, not code repo.** The target is the Obsidian vault
  (`marioplumbeer/obsidian`), never the repo of the current coding session.
  Every `gh` call names `--repo marioplumbeer/obsidian` explicitly.
- **Citation research is default, never a follow-up.** For any source with
  named people, companies, products, or figures, research and inline-link
  citations *before* presenting the plan, as the source's reference file
  describes. Do not wait for the user to ask, and do not present a plan whose
  names and numbers are unlinked "pending research".
- **No secrets.** Strip API keys, tokens, passwords, and private credentials
  from code/command snippets before they go into the note.
- **Faithful capture.** Record what the source actually produced. If a
  decision was tentative or a claim was uncertain, say so — don't polish it
  into a conclusion that wasn't reached.
- **One note per run** by default. If the user wants the content split or
  appended to an existing note, confirm the approach in Phase 2.
- **Approval is for the content.** The Phase 2 gate approves what gets written
  and where; that approval is what authorizes the auto-merge in Phase 4. Any
  change to scope or destination after approval needs re-confirmation.
