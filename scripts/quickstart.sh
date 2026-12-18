#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="413"
SKILL_SLUG="doc-meeting-agenda-decision-minutes"
REPO_URL="https://github.com/vbc-official/doc-meeting-agenda-decision-minutes.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Meeting Type & Goal" "Meeting title, date, duration, attendees, and the primary decision or outcome required."
  printf '  - %s: %s\n' "Topics or Raw Notes" "Proposed agenda topics with owners, or raw notes/transcript to synthesize into minutes."
  printf '  - %s: %s\n' "Pre-Read Links" "Documents, dashboards, or PRs attendees should review before joining."
  printf '  - %s: %s\n' "Distribution Channel" "Where minutes will be posted (Confluence, Notion, Slack, email)."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Time-boxed Agenda with Goal, Pre-Reads, and `[Decide/Discuss/Inform]` tags (when preparing) OR Decision-Oriented Minutes (when summarizing)."
  printf '%s\n' "2. [ ] Decisions section placed at the top of minutes."
  printf '%s\n' "3. [ ] Every Action Item has 1 named Owner, 1 concrete Deliverable, and 1 Due Date."
  printf '%s\n' "4. [ ] Open Questions / Parking Lot logged for follow-up."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
