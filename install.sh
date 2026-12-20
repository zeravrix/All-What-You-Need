#!/usr/bin/env bash
set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TARGET_CONFIG="${HOME}/.gemini/config"
TARGET_SKILLS="${TARGET_CONFIG}/skills"
TARGET_PLUGINS="${TARGET_CONFIG}/plugins"
TARGET_CATALOG="${TARGET_CONFIG}/skills_repo/agentic-awesome-skills"

mkdir -p "${TARGET_SKILLS}" "${TARGET_PLUGINS}" "${TARGET_CATALOG}"

echo "Installing 1,944 deduplicated core & /all-* skills to ${TARGET_SKILLS}..."
cp -r "${REPO_DIR}/skills/." "${TARGET_SKILLS}/"

echo "Installing offline catalog to ${TARGET_CATALOG}..."
cp -r "${REPO_DIR}/catalog/." "${TARGET_CATALOG}/"

echo "Installing agy-fast plugin..."
if [ -d "${REPO_DIR}/plugins/agy-fast" ]; then
  mkdir -p "${TARGET_PLUGINS}/agy-fast"
  cp -r "${REPO_DIR}/plugins/agy-fast/." "${TARGET_PLUGINS}/agy-fast/"
fi

echo "Installing always-on rules (i-have-adhd, ponytail)..."
for rule in i-have-adhd ponytail; do
  if [ -f "${REPO_DIR}/rules/${rule}.md" ]; then
    mkdir -p "${TARGET_PLUGINS}/${rule}/rules"
    cp "${REPO_DIR}/rules/${rule}.md" "${TARGET_PLUGINS}/${rule}/rules/AGENTS.md"
  fi
done

echo "Done. Restart or open a new agent session to activate all skills and rules."
