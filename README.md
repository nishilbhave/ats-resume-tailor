# ATS Resume Tailor

A [Claude Code](https://docs.anthropic.com/en/docs/claude-code) skill that tailors your resume to any job description. It runs a pipeline of 7 specialized AI agents to analyze gaps, rewrite bullets, score ATS compatibility, generate diffs, write cover letters, prep you for interviews, and compare multiple job opportunities.

No external dependencies. No API keys. Just Claude Code.

---

## What It Does

You give it your resume and a job description. It gives you back:

- **Gap analysis** with severity ratings (deal-breaker vs minor)
- **Tailored resume** with every bullet rewritten to match the JD
- **ATS score** before and after, with a full keyword audit
- **Change log** showing exactly what changed and why
- **Verification checklist** for items you need to confirm
- **Action items** for your next steps

Plus optional: cover letters (3 variants), interview prep, and multi-JD comparison.

---

## Quick Start

### Prerequisites

- [Claude Code CLI](https://docs.anthropic.com/en/docs/claude-code) installed and authenticated

### Install

```bash
git clone https://github.com/YOUR_USERNAME/ats-resume-tailor.git
cd ats-resume-tailor
chmod +x install.sh
./install.sh
```

This copies the skill and agent files to `~/.claude/skills/resume-tailor/` and `~/.claude/agents/`.

### Use

Open Claude Code in any directory and run:

```
/resume tailor
```

Claude will ask you to provide your resume and the job description, then run the full pipeline.

---

## Commands

| Command | What It Does |
|---------|-------------|
| `/resume tailor` | Full pipeline: gap analysis, bullet rewriting, diff, ATS scoring, synthesis |
| `/resume gap` | Gap analysis only -- identifies what's missing, undersold, or mismatched |
| `/resume ats` | ATS compatibility score with keyword audit and formatting check |
| `/resume cover` | Cover letter in 3 variants: standard (300 words), short (150 words), talking points |
| `/resume interview` | Interview prep: technical questions, gap defense scripts, questions to ask |
| `/resume compare` | Compare your resume against 2-5 JDs with a fit matrix and application strategy |

---

## How It Works

The skill runs a **sequential pipeline** of specialized agents. Each agent's output feeds the next.

```
Your Resume + Job Description
         |
         v
  1. Structured Analysis     -- Extract skills, requirements, keyword overlap
         |
         v
  2. Gap Analyzer             -- Profile candidate, classify gaps by severity
         |
         v
  3. Bullet Rewriter          -- Rewrite bullets using XYZ formula, inject keywords
         |
         v
  4. Diff Generator           -- Track every change with before/after and reasoning
         |
         v
  5. ATS Scorer               -- Score keyword match, formatting, completeness
         |
         v
  6. Synthesis                 -- Merge all outputs into final deliverable
```

### Why Sequential (Not Parallel)

The bullet rewriter needs to know which gaps exist before it can fix them. The ATS scorer needs the tailored resume to score it. The diff generator needs both versions. Running agents in parallel would mean each works blind. Sequential costs a bit more time but produces dramatically better results.

---

## The Agents

### Gap Analyzer (`agents/gap-analyzer.md`)

Profiles the candidate (junior/mid/senior, lateral/step-up/career-change) and adjusts analysis accordingly. Classifies every JD requirement into categories (Core Technical, Supporting Technical, Process, Soft Skills, Nice-to-Have, Boilerplate) and rates each gap:

- **DEAL-BREAKER** -- Core skill with zero adjacent experience
- **SIGNIFICANT** -- Important but adjacent experience exists
- **MINOR** -- Nice-to-have or clearly flexible requirement

Distinguishes between true gaps (you don't have the skill) and terminology gaps (you have it but used different words).

### Bullet Rewriter (`agents/bullet-rewriter.md`)

Rewrites every bullet using the **XYZ Formula**:

> Accomplished **[X]** as measured by **[Y]** by doing **[Z]**

Follows a priority framework: soft-gap bullets first, then recent roles, then keyword injection opportunities. Tags estimated numbers with `[verify]` so you can confirm before submitting. Never fabricates experience -- only reframes what exists.

### ATS Scorer (`agents/ats-scorer.md`)

Scores based on how real ATS systems (Workday, Greenhouse, Lever) actually work:

- **Keyword Match (40%)** -- Exact string matching, frequency, location weighting
- **Formatting (30%)** -- Tables, columns, headers, file format issues
- **Completeness (20%)** -- Required sections present
- **Title Alignment (10%)** -- Resume title matches JD role

Includes a complete keyword audit table (every JD keyword: found/missing, location, variant used, frequency) and file format recommendations.

### Cover Writer (`agents/cover-writer.md`)

Detects company culture from JD signals (startup/enterprise/big-tech/agency) and calibrates tone. Produces three variants:

1. **Standard** (250-350 words) -- Full cover letter with hook, evidence, gap mitigation, close
2. **Short** (120-150 words) -- For email intros and referrals
3. **Talking points** (5-7 bullets) -- For ATS text fields and recruiter calls

### Diff Generator (`agents/diff-generator.md`)

Shows exactly what changed between your original and tailored resume. For each change:

- Section, original text, new text
- Change type (rewrite / reorder / add / remove / terminology)
- Reason tied to specific JD requirement
- Confidence level (high / medium / low)
- Verification flags for items you need to confirm

### Interview Prep (`agents/interview-prep.md`)

Generates preparation materials mapped to the specific JD and your gaps:

- Technical questions per JD requirement with STAR answer outlines using your actual experience
- Gap defense scripts ("I see you don't have X..." -- how to respond)
- Behavioral questions with STAR outlines
- Questions to ask the interviewer (including red flag detectors)
- Common rejection reasons and how to address them

### JD Comparator (`agents/jd-comparator.md`)

For when you're applying to multiple roles. Compares your resume against 2-5 JDs and produces:

- Fit matrix (match %, gaps, keyword match, seniority fit per role)
- Best fit / best growth opportunity / highest callback likelihood
- Shared requirements across all JDs (highest-ROI skills to invest in)
- Recommended application order and time allocation per role

---

## Example Output

Running `/resume tailor` produces a structured output with these sections:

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

### 3. Gap Report

Gaps ordered by severity with specific mitigation strategies.

### 4. Tailored Resume

Complete resume text, ready to copy-paste.

### 5. Change Log

Table showing every modification with before/after text and reasoning.

### 6. Verification Checklist

Items you need to confirm before submitting (estimated numbers, reframed experience).

### 7. Action Items

Step-by-step checklist for what to do next.

---

## Input Formats

The skill accepts resumes and job descriptions in multiple formats:

| Input | How to Provide |
|-------|---------------|
| Resume as text | Paste directly into the chat |
| Resume as file | Provide the file path: `~/Documents/resume.pdf` |
| JD as text | Paste the full job description |
| JD as file | Provide the file path: `~/Documents/jd.txt` |

For `/resume compare`, provide 2-5 job descriptions (any mix of pasted text and file paths).

---

## Project Structure

```
ats-resume-tailor/
|-- SKILL.md                      # Main skill definition (orchestrator)
|-- install.sh                    # One-command installer
|-- README.md                     # This file
|-- agents/
|   |-- gap-analyzer.md           # Gap analysis with severity framework
|   |-- bullet-rewriter.md        # XYZ formula bullet rewriting
|   |-- ats-scorer.md             # ATS scoring with keyword audit
|   |-- cover-writer.md           # Cover letter with tone calibration
|   |-- diff-generator.md         # Change tracking and verification
|   |-- interview-prep.md         # Interview preparation generator
|   |-- jd-comparator.md          # Multi-JD comparison engine
|-- references/
    |-- agent-flow.md             # Data contracts and pipeline documentation
```

---

## Design Principles

- **No fabrication** -- The skill only reframes existing experience. It never invents skills, inflates numbers, or adds technologies you haven't used. Estimated numbers are tagged with `[verify]` for your review.

- **Transparency** -- Every change comes with a reason tied to a specific JD requirement. The diff generator and change log exist so you can see and approve everything before submitting.

- **Real ATS knowledge** -- Scoring is based on how Workday, Greenhouse, and Lever actually parse resumes (exact string matching, section header recognition, multi-column interleaving), not generic advice.

- **Candidate has final say** -- The verification checklist ensures you review all estimated numbers and reframed experience before submitting. This is your resume -- the skill helps you optimize it, not replace your judgment.

---

## Uninstall

```bash
rm -rf ~/.claude/skills/resume-tailor
rm -f ~/.claude/agents/resume-gap-analyzer.md
rm -f ~/.claude/agents/resume-bullet-rewriter.md
rm -f ~/.claude/agents/resume-ats-scorer.md
rm -f ~/.claude/agents/resume-cover-writer.md
rm -f ~/.claude/agents/resume-diff-generator.md
rm -f ~/.claude/agents/resume-interview-prep.md
rm -f ~/.claude/agents/resume-jd-comparator.md
```

---

## Contributing

Issues and PRs welcome. The main areas for improvement:

- Additional agent specializations (e.g., LinkedIn profile optimizer, portfolio reviewer)
- Industry-specific gap analysis templates (healthcare, finance, government)
- Resume format templates for different ATS systems
- More few-shot examples in agent prompts

---

## License

MIT
