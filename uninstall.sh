#!/bin/bash
# uninstall.sh — Remove resume-tailor skill from Claude Code

set -e

SKILL_DIR="$HOME/.claude/skills/resume-tailor"
AGENT_DIR="$HOME/.claude/agents"

echo "Uninstalling resume-tailor skill..."

# Remove skill directory
if [ -d "$SKILL_DIR" ]; then
  rm -rf "$SKILL_DIR"
  echo "  Removed $SKILL_DIR"
else
  echo "  Skill directory not found (already removed)"
fi

# Remove agent files
AGENTS=(
  "resume-gap-analyzer.md"
  "resume-bullet-rewriter.md"
  "resume-ats-scorer.md"
  "resume-cover-writer.md"
  "resume-diff-generator.md"
  "resume-interview-prep.md"
  "resume-jd-comparator.md"
)

for agent in "${AGENTS[@]}"; do
  if [ -f "$AGENT_DIR/$agent" ]; then
    rm -f "$AGENT_DIR/$agent"
    echo "  Removed $AGENT_DIR/$agent"
  fi
done

echo ""
echo "resume-tailor has been uninstalled."
echo "Your Claude Code agents directory is unchanged except for resume-* files."
