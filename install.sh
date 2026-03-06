#!/bin/bash
# install.sh — Install resume-tailor skill to Claude Code

set -e

SKILL_DIR="$HOME/.claude/skills/resume-tailor"
AGENT_DIR="$HOME/.claude/agents"

echo "Installing resume-tailor skill..."

# Create dirs
mkdir -p "$SKILL_DIR/scripts"
mkdir -p "$AGENT_DIR"

# Copy skill files
cp SKILL.md "$SKILL_DIR/SKILL.md"
cp scripts/parse_inputs.py "$SKILL_DIR/scripts/parse_inputs.py"
chmod +x "$SKILL_DIR/scripts/parse_inputs.py"

# Copy agent files
cp agents/gap-analyzer.md "$AGENT_DIR/resume-gap-analyzer.md"
cp agents/bullet-rewriter.md "$AGENT_DIR/resume-bullet-rewriter.md"
cp agents/ats-scorer.md "$AGENT_DIR/resume-ats-scorer.md"
cp agents/cover-writer.md "$AGENT_DIR/resume-cover-writer.md"

echo ""
echo "✓ Skill installed to: $SKILL_DIR"
echo "✓ Agents installed to: $AGENT_DIR"
echo ""
echo "Usage in Claude Code:"
echo "  /resume tailor   — Full analysis + tailored resume"
echo "  /resume gap      — Gap analysis only"
echo "  /resume ats      — ATS score only"
echo "  /resume cover    — Generate cover letter"
