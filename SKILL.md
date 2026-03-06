---
name: resume-tailor
description: Tailor a resume to a specific job description. Spawns parallel agents to analyze gaps, rewrite bullets, and score ATS compatibility. Trigger when user says "tailor my resume", "match my resume to this JD", "help me apply for this job", "update my resume for this role", or provides a job description alongside their resume.
---

# Resume Tailor Skill

Orchestrates parallel analysis of a resume against a job description, then produces a tailored resume with gap analysis and ATS score.

## Commands

- `/resume tailor` — Full parallel analysis + tailored resume output
- `/resume gap` — Gap analysis only (no rewrite)
- `/resume ats` — ATS compatibility score only
- `/resume cover` — Generate cover letter from existing analysis

---

## Input Requirements

Before starting, collect:
1. **Resume** — paste as text, or provide a `.pdf`/`.docx` file path
2. **Job Description** — paste full JD text or provide URL
3. **Target role title** (if not clear from JD)
4. **Optional:** Company name, any specific concerns ("I lack X skill")

If any are missing, ask for them before proceeding.

---

## Full Tailor Flow (`/resume tailor`)

### Step 1: Parse Inputs

Run scripts to extract structured data:

```bash
python3 ~/.claude/skills/resume-tailor/scripts/parse_inputs.py \
  --resume "<resume_text>" \
  --jd "<jd_text>"
```

This outputs `parsed.json` with:
- Resume sections (experience, skills, education)
- JD requirements (must-have, nice-to-have, keywords, ATS terms)

### Step 2: Spawn 3 Parallel Agents

Read the agent files and run them simultaneously with the parsed data:

**Agent 1** (`agents/gap-analyzer.md`):
- Identifies hard gaps (missing required skills/experience)
- Identifies soft gaps (present but undersold)
- Flags ATS keyword mismatches

**Agent 2** (`agents/bullet-rewriter.md`):
- Rewrites experience bullets to mirror JD language
- Quantifies vague bullets where possible
- Prioritizes most relevant experience

**Agent 3** (`agents/ats-scorer.md`):
- Scores keyword density (target: 70%+ match)
- Checks formatting issues (tables, columns, headers)
- Flags missing sections

### Step 3: Synthesize

After all agents complete:
1. Read each agent's output JSON
2. Merge into unified analysis
3. Apply rewrites to resume
4. Generate final output

### Step 4: Output

Produce:
1. **Tailored resume** — full text, ready to copy/paste
2. **Gap report** — what's missing, what to address in cover letter
3. **ATS score** — before/after comparison
4. **Recommended additions** — skills/certifications worth adding

---

## Gap Only Flow (`/resume gap`)

Skip agents 2 and 3. Run only `agents/gap-analyzer.md`. Output gap report in markdown.

---

## ATS Only Flow (`/resume ats`)

Skip agents 1 and 2. Run only `agents/ats-scorer.md`. Output score report.

---

## Cover Letter Flow (`/resume cover`)

Requires prior `/resume tailor` run in same session (uses existing parsed.json).
If no prior run, run Step 1 first, then use `agents/cover-writer.md`.

---

## Output Format

Always output:

```
## ATS Match Score
Before: XX% → After: XX%

## ⚠️ Hard Gaps
- [Missing requirement]: Suggested mitigation

## Tailored Resume
[Full resume text]

## Cover Letter Talking Points
- [Point addressing a gap or selling a strength]
```

---

## Notes

- Never fabricate experience or skills — reframe what exists
- Preserve the candidate's voice — don't over-sanitize
- If a hard gap exists that can't be addressed, flag it honestly
- Prioritize recency — most relevant/recent experience goes first
