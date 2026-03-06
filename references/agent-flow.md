# Agent Flow & Data Contracts

Documents how data flows between the orchestrator (`SKILL.md`), the parser script, and the four sub-agents.

---

## Overview

```
User Input (resume + JD)
        │
        ▼
scripts/parse_inputs.py  ──►  parsed.json
        │
        ├──────────────────────────────────────┐
        ▼                                      ▼
[Agent 1]                               [Agent 2]
gap-analyzer.md                   bullet-rewriter.md
        │                                      │
        ▼                                      ▼
gap_analysis.json                    rewrites.json
        │                                      │
        └──────────────┬───────────────────────┘
                       ▼
               [Agent 3]
              ats-scorer.md
                       │
                       ▼
                 scores.json
                       │
                       ▼
              [Orchestrator: SKILL.md]
              Synthesizes all outputs
                       │
                       ▼
              Final Output to User
```

---

## Data Contracts

### Input: `parsed.json`

Produced by `scripts/parse_inputs.py`. Consumed by all three analysis agents.

```json
{
  "resume": {
    "summary": "string | null",
    "experience": "string",
    "skills": "string",
    "education": "string",
    "projects": "string | null",
    "_meta": {
      "total_years_approx": "int",
      "keywords_found": ["string"]
    }
  },
  "jd": {
    "keywords": ["string"],
    "years_required": "int",
    "raw_bullets": ["string"],
    "raw_text": "string"
  },
  "overlap": {
    "matched_keywords": ["string"],
    "missing_keywords": ["string"],
    "initial_match_pct": "float"
  }
}
```

---

### Agent 1 Output: `gap_analysis.json`

Produced by `agents/gap-analyzer.md`. Consumed by `agents/bullet-rewriter.md`, `agents/cover-writer.md`, and the orchestrator.

```json
{
  "hard_gaps": [
    {
      "requirement": "string",
      "status": "missing | partial",
      "mitigation": "string"
    }
  ],
  "soft_gaps": [
    {
      "requirement": "string",
      "resume_evidence": "string",
      "suggestion": "string"
    }
  ],
  "keyword_gaps": ["string"],
  "strengths": [
    {
      "jd_requirement": "string",
      "resume_match": "string",
      "priority": "high | medium | low"
    }
  ],
  "overall_match_percent": "int (0–100)"
}
```

---

### Agent 2 Output: `rewrites.json`

Produced by `agents/bullet-rewriter.md`. Consumed by `agents/ats-scorer.md` and the orchestrator.

```json
{
  "summary": "string | null",
  "experience": [
    {
      "company": "string",
      "role": "string",
      "original_bullets": ["string"],
      "rewritten_bullets": ["string"]
    }
  ],
  "skills_section": {
    "original": "string",
    "rewritten": "string"
  },
  "keywords_added": ["string"]
}
```

---

### Agent 3 Output: `scores.json`

Produced by `agents/ats-scorer.md`. Consumed by the orchestrator.

```json
{
  "original_score": {
    "total": "int",
    "keyword_match": "int",
    "formatting": "int",
    "completeness": "int",
    "title_alignment": "int"
  },
  "tailored_score": {
    "total": "int",
    "keyword_match": "int",
    "formatting": "int",
    "completeness": "int",
    "title_alignment": "int"
  },
  "formatting_issues": ["string"],
  "missing_keywords": ["string"],
  "matched_keywords": ["string"],
  "recommendations": ["string"]
}
```

---

### Optional Agent Output: `cover_letter.json`

Produced by `agents/cover-writer.md` when `/resume cover` is run.

```json
{
  "subject_line": "string",
  "body": "string",
  "word_count": "int",
  "gaps_addressed": ["string"],
  "strengths_highlighted": ["string"]
}
```

---

## Agent Dependencies

| Agent               | Reads                              | Writes              |
|---------------------|------------------------------------|---------------------|
| `gap-analyzer.md`   | `parsed.json`, raw resume, raw JD  | `gap_analysis.json` |
| `bullet-rewriter.md`| `parsed.json`, `gap_analysis.json` | `rewrites.json`     |
| `ats-scorer.md`     | raw resume, `rewrites.json`, JD keywords | `scores.json` |
| `cover-writer.md`   | tailored resume, JD, `gap_analysis.json` | `cover_letter.json` |

---

## Execution Order

### `/resume tailor` (parallel where possible)

1. `parse_inputs.py` → `parsed.json`
2. **Parallel**: `gap-analyzer.md` + `bullet-rewriter.md` *(Note: bullet-rewriter uses gap output; run gap-analyzer first or pass raw data only)*
3. After both complete: `ats-scorer.md`
4. Orchestrator synthesizes → final output

### `/resume gap`

1. `parse_inputs.py` → `parsed.json`
2. `gap-analyzer.md` → `gap_analysis.json`
3. Orchestrator outputs gap report

### `/resume ats`

1. `parse_inputs.py` → `parsed.json`
2. `ats-scorer.md` → `scores.json`
3. Orchestrator outputs score report

### `/resume cover`

Requires existing session with `parsed.json` and `gap_analysis.json`.
If missing, runs Step 1 and `gap-analyzer.md` first.

1. `cover-writer.md` → `cover_letter.json`
2. Orchestrator outputs cover letter
