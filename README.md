<p align="center">
  <img src="assets/banner.svg" alt="ATS Resume Tailor — Claude Code Skill" width="900"/>
</p>

<p align="center">
  <strong>A Claude Code skill that tailors your resume to any job description.</strong>
</p>

<p align="center">
  7 specialized AI agents. One pipeline. No API keys. Just Claude Code.
</p>

---

## Why This Matters

| Stat | Source |
|------|--------|
| 75% of resumes are rejected by ATS before a human sees them | Jobscan, 2024 |
| Recruiters spend an average of 7.4 seconds scanning a resume | Eye-tracking study, Ladders Inc. |
| Resumes with exact keyword matches are 3x more likely to get interviews | TopResume analysis |
| 63% of recruiters want resumes tailored to the open position | NACE Job Outlook Survey |

ATS Resume Tailor closes the gap between your experience and the job description — rewriting bullets, injecting keywords, scoring compatibility, and generating cover letters — all without fabricating a single line of experience.

---

## Quick Start

### One-command install

```bash
bash <(curl -fsSL https://raw.githubusercontent.com/nishilbhave/ats-resume-tailor/main/install.sh)
```

### Or clone and install

```bash
git clone https://github.com/nishilbhave/ats-resume-tailor.git
cd ats-resume-tailor
./install.sh
```

### Requirements

- [Claude Code CLI](https://docs.anthropic.com/en/docs/claude-code) installed and authenticated

### Use

Open Claude Code in any directory and run:

```
/resume tailor
```

Claude will ask for your resume and the job description, then run the full pipeline.

---

## Commands

| Command | What It Does |
|---------|-------------|
| `/resume tailor` | Full pipeline: gap analysis, bullet rewriting, diff, ATS scoring, synthesis |
| `/resume gap` | Gap analysis only — identifies what's missing, undersold, or mismatched |
| `/resume ats` | ATS compatibility score with keyword audit and formatting check |
| `/resume cover` | Cover letter in 3 variants: standard (300 words), short (150 words), talking points |
| `/resume interview` | Interview prep: technical questions, gap defense scripts, questions to ask |
| `/resume compare` | Compare your resume against 2-5 JDs with a fit matrix and application strategy |

---

## How It Works

The skill runs a **sequential pipeline** of specialized agents. Each agent's output feeds the next.

```
Resume + Job Description
        |
        v
  1. Structured Analysis ---- Extract skills, requirements, keyword overlap
        |
        v
  2. Gap Analyzer ----------- Profile candidate, classify gaps by severity
        |
        v
  3. Bullet Rewriter -------- Rewrite bullets using XYZ formula, inject keywords
        |
        v
  4. Diff Generator --------- Track every change with before/after and reasoning
        |
        v
  5. ATS Scorer ------------- Score keyword match, formatting, completeness
        |
        v
  6. Synthesis --------------- Merge all outputs into final deliverable
```

**Why sequential?** The bullet rewriter needs the gap report. The ATS scorer needs the tailored resume. The diff generator needs both versions. Parallel execution would mean each agent works blind. Sequential costs a bit more time but produces dramatically better results.

---

## The Agents

### Gap Analyzer

Profiles the candidate (junior/mid/senior, lateral/step-up/career-change) and classifies every JD requirement by category and severity:

- **DEAL-BREAKER** — Core skill with zero adjacent experience
- **SIGNIFICANT** — Important but adjacent experience exists
- **MINOR** — Nice-to-have or clearly flexible requirement

Distinguishes between true gaps (you don't have the skill) and terminology gaps (you have it but used different words).

### Bullet Rewriter

Rewrites every bullet using the **XYZ Formula**: Accomplished **[X]** as measured by **[Y]** by doing **[Z]**. Follows a priority framework: soft-gap bullets first, then recent roles, then keyword injection opportunities. Tags estimated numbers with `[verify]` so you can confirm before submitting. Never fabricates experience.

### ATS Scorer

Scores based on how real ATS systems (Workday, Greenhouse, Lever) actually work:

- **Keyword Match (40%)** — Exact string matching, frequency, location weighting
- **Formatting (30%)** — Tables, columns, headers, file format issues
- **Completeness (20%)** — Required sections present
- **Title Alignment (10%)** — Resume title matches JD role

Includes a complete keyword audit table and file format recommendations.

### Cover Writer

Detects company culture from JD signals and produces three variants: standard (250-350 words), short (120-150 words), and talking points (5-7 bullets).

### Diff Generator

Shows exactly what changed between your original and tailored resume, with change type, reason tied to JD requirements, confidence level, and verification flags.

### Interview Prep

Generates technical questions per JD requirement with STAR outlines, gap defense scripts, behavioral questions, questions to ask the interviewer, and red flag preparation.

### JD Comparator

Compares your resume against 2-5 JDs with a fit matrix, shared requirements, skill investment recommendations, and recommended application order.

---

## Example Output

Running `/resume tailor` produces a structured output:

### 1. Executive Summary

> **72% match | STRONG_WITH_GAPS**
> Top strength: Deep payment integration experience directly matches JD's fintech focus.
> Critical gap: No Kubernetes experience (SIGNIFICANT but likely flexible for this application-layer role).
> Recommendation: Tailor and apply with a cover letter addressing the K8s gap.

### 2. ATS Score Dashboard

```
ATS COMPATIBILITY
=================
                    Original    Tailored    Change
Keyword Match       ######----  ########--  52% -> 85%  (+33)
Formatting          ########--  ########--  80% -> 80%  (+0)
Completeness        #######---  ########--  70% -> 80%  (+10)
Title Alignment     ####------  #########-  40% -> 90%  (+50)
-----------------------------------------------------------
TOTAL               ######----  ########--  58% -> 82%  (+24)
```

### 3-7. Gap Report, Tailored Resume, Change Log, Verification Checklist, Action Items

Each section provides full detail — gaps ordered by severity, the complete tailored resume text (ready to copy-paste), a table of every modification with reasoning, items you need to verify, and step-by-step next actions.

---

## Use Cases

- **Job seekers** — Tailor your resume for each application in minutes instead of hours
- **Career changers** — Identify transferable skills and reframe experience for a new field
- **Bootcamp grads** — Bridge the gap between project experience and job requirements
- **Senior engineers** — Optimize keyword density without dumbing down your resume
- **Multiple applications** — Use `/resume compare` to prioritize which roles to apply for first

---

## Input Formats

| Input | How to Provide |
|-------|---------------|
| Resume as text | Paste directly into the chat |
| Resume as file | Provide the file path: `~/Documents/resume.pdf` |
| JD as text | Paste the full job description |
| JD as file | Provide the file path: `~/Documents/jd.txt` |

For `/resume compare`, provide 2-5 job descriptions (any mix of text and file paths).

---

## Project Structure

```
ats-resume-tailor/
  SKILL.md                       Main skill definition (orchestrator)
  install.sh                     One-command installer
  uninstall.sh                   One-command uninstaller
  README.md                      This file
  LICENSE                        MIT
  assets/
    banner.svg                   Repo banner
  agents/
    gap-analyzer.md              Gap analysis with severity framework
    bullet-rewriter.md           XYZ formula bullet rewriting
    ats-scorer.md                ATS scoring with keyword audit
    cover-writer.md              Cover letter with tone calibration
    diff-generator.md            Change tracking and verification
    interview-prep.md            Interview preparation generator
    jd-comparator.md             Multi-JD comparison engine
  references/
    agent-flow.md                Data contracts and pipeline docs
```

---

## Design Principles

- **No fabrication** — Only reframes existing experience. Never invents skills or inflates numbers. Estimated numbers are tagged `[verify]`.
- **Transparency** — Every change comes with a reason tied to a specific JD requirement.
- **Real ATS knowledge** — Scoring is based on how Workday, Greenhouse, and Lever actually parse resumes, not generic advice.
- **Candidate has final say** — The verification checklist ensures you review and approve every change.

---

## Uninstall

```bash
# From the cloned repo
./uninstall.sh

# Or manually
rm -rf ~/.claude/skills/resume-tailor
rm -f ~/.claude/agents/resume-*.md
```

---

## Contributing

Issues and PRs welcome. Areas for improvement:

- Additional agent specializations (LinkedIn profile optimizer, portfolio reviewer)
- Industry-specific gap analysis templates (healthcare, finance, government)
- Resume format templates for different ATS systems
- More few-shot examples in agent prompts
- Integration tests for the full pipeline

---

## License

MIT
