#!/usr/bin/env bash
# sync_opencode.sh — Regenerate .opencode/agents/ from .claude/agents/
#
# Run this after modifying agents in .claude/agents/ to keep .opencode/ in sync.
# The .opencode/commands/ directory is managed manually (not auto-generated).
#
# Usage: bash scripts/sync_opencode.sh [--dry-run]

set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SRC="$REPO_ROOT/.claude/agents"
DST="$REPO_ROOT/.opencode/agents"
DRY_RUN=false

[[ "${1:-}" == "--dry-run" ]] && DRY_RUN=true

# Workers: can read, write, edit, and run bash
WORKERS=(
  orchestrator librarian explorer strategist
  coder data-engineer writer storyteller verifier
)

# Critics: read-only (no edit, no bash)
CRITICS=(
  librarian-critic explorer-critic strategist-critic
  coder-critic writer-critic storyteller-critic
  domain-referee methods-referee editor
)

mkdir -p "$DST"

convert_agent() {
  local name="$1"
  local is_critic="$2"
  local src_file="$SRC/${name}.md"
  local dst_file="$DST/${name}.md"

  if [[ ! -f "$src_file" ]]; then
    echo "  SKIP: $name (source not found: $src_file)"
    return
  fi

  # Extract description from YAML frontmatter
  local description
  description=$(awk '/^---/{p++; next} p==1 && /^description:/{sub(/^description: */, ""); print; exit}' "$src_file")

  # Extract body (everything after the closing ---)
  local body
  body=$(awk '/^---/{p++; next} p>=2{print}' "$src_file")

  # Build opencode frontmatter
  local permission_block=""
  if [[ "$is_critic" == "true" ]]; then
    permission_block=$'permission:\n  edit: deny\n  bash: deny\n'
  fi

  # Note: agents intentionally do NOT specify a model. The project opencode.json
  # also sets no `model`, so opencode falls back to the user's global config
  # (~/.config/opencode/opencode.json). This keeps the framework provider-agnostic:
  # each user runs it with whatever provider they configured (Anthropic / OpenAI /
  # OpenRouter / Ollama / etc) without editing the repo. To pin a model for this
  # project only, add a `model` field to opencode.json.
  local output="---
name: ${name}
description: ${description}
mode: subagent
${permission_block}---
${body}"

  if [[ "$DRY_RUN" == "true" ]]; then
    echo "  DRY-RUN: would write $dst_file"
  else
    printf '%s\n' "$output" > "$dst_file"
    echo "  OK: $dst_file"
  fi
}

echo "=== Syncing .claude/agents/ → .opencode/agents/ ==="
echo ""

echo "Workers:"
for name in "${WORKERS[@]}"; do
  convert_agent "$name" "false"
done

echo ""
echo "Critics:"
for name in "${CRITICS[@]}"; do
  convert_agent "$name" "true"
done

echo ""
echo "=== Done ==="
echo ""
echo "Note: .opencode/commands/ is managed manually."
echo "Note: opencode.json is managed manually."
if [[ "$DRY_RUN" == "true" ]]; then
  echo "DRY RUN — no files were written."
fi
