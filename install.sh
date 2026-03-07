#!/bin/bash
# install.sh — Install resume-tailor skill to Claude Code

set -e

SKILL_DIR="$HOME/.claude/skills/resume-tailor"
AGENT_DIR="$HOME/.claude/agents"

echo "Installing resume-tailor skill..."

# Create dirs
mkdir -p "$SKILL_DIR/agents"
mkdir -p "$SKILL_DIR/references"
mkdir -p "$AGENT_DIR"

# Copy skill files
cp SKILL.md "$SKILL_DIR/SKILL.md"
cp references/agent-flow.md "$SKILL_DIR/references/agent-flow.md"

# Copy agent files
cp agents/gap-analyzer.md "$AGENT_DIR/resume-gap-analyzer.md"
cp agents/bullet-rewriter.md "$AGENT_DIR/resume-bullet-rewriter.md"
cp agents/ats-scorer.md "$AGENT_DIR/resume-ats-scorer.md"
cp agents/cover-writer.md "$AGENT_DIR/resume-cover-writer.md"
cp agents/diff-generator.md "$AGENT_DIR/resume-diff-generator.md"
cp agents/interview-prep.md "$AGENT_DIR/resume-interview-prep.md"
cp agents/jd-comparator.md "$AGENT_DIR/resume-jd-comparator.md"

# Also copy agents into skill dir for reference
cp agents/*.md "$SKILL_DIR/agents/"

echo ""
echo "Installed to: $SKILL_DIR"
echo "Agents installed to: $AGENT_DIR"
echo ""
echo "Usage in Claude Code:"
echo "  /resume tailor     — Full analysis + tailored resume"
echo "  /resume gap        — Gap analysis only"
echo "  /resume ats        — ATS score only"
echo "  /resume cover      — Generate cover letter (3 variants)"
echo "  /resume interview  — Interview prep from analysis"
echo "  /resume compare    — Compare resume against multiple JDs"
