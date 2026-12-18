#!/usr/bin/env python3
"""Python runner and input validator for doc-meeting-agenda-decision-minutes."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "413",
  "slug": "doc-meeting-agenda-decision-minutes",
  "title": "Running Focused Meeting Agendas and Decision-Oriented Minutes",
  "description": "Designs time-boxed meeting agendas with pre-reads and produces crisp, decision-oriented meeting minutes that capture Decisions, Action Items (Who/What/When), and Open Questions.",
  "category": "Technical & Business Writing",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Meeting Type & Goal",
      "detail": "Meeting title, date, duration, attendees, and the primary decision or outcome required."
    },
    {
      "field": "Topics or Raw Notes",
      "detail": "Proposed agenda topics with owners, or raw notes/transcript to synthesize into minutes."
    },
    {
      "field": "Pre-Read Links",
      "detail": "Documents, dashboards, or PRs attendees should review before joining."
    },
    {
      "field": "Distribution Channel",
      "detail": "Where minutes will be posted (Confluence, Notion, Slack, email)."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Structure the Time-Boxed Agenda",
      "actions": [
        "Add a header with Meeting Goal, Attendees, Date/Time, and Pre-Reads (marked 'Read before meeting').",
        "List each topic with `[Owner]`, `[Tag: Decide | Discuss | Inform]`, and `[Minutes]` summing to 90% of the slot."
      ]
    },
    {
      "stepTitle": "Extract Decisions Made (For Minutes)",
      "actions": [
        "Group all finalized choices into a prominent 'Decisions' section at the top of the minutes.",
        "Include 1 line of key rationale and any dissenting constraint or condition."
      ]
    },
    {
      "stepTitle": "Capture Action Items with Single Owners",
      "actions": [
        "Create an Action Items table with columns: `Action Item`, `Owner` (one name only), `Due Date`, and `Status`.",
        "Convert vague intentions ('We should look into...') into concrete deliverables ('@Alex: Benchmark Redis cluster memory by Fri 2026-05-08')."
      ]
    },
    {
      "stepTitle": "Log Parking-Lot Items and Open Questions",
      "actions": [
        "Record unresolved questions, blockers, and out-of-scope topics in an 'Open Questions / Next Meeting' section with an assigned follow-up owner.",
        "Discard small talk and tangential discussion from the final record."
      ]
    },
    {
      "stepTitle": "Format for 60-Second Async Consumption",
      "actions": [
        "Place Decisions and Action Items above discussion summaries so absent stakeholders get the full outcome in 60 seconds.",
        "Ensure names, dates, and linked tickets are accurate."
      ]
    }
  ],
  "rules": [
    "Agenda Item Format: `[10m] [Decide] Approve Q3 API deprecation timeline - Owner: @Maya`.",
    "Single-Owner Rule: Never assign an action item to 'Team' or two people; pick one directly responsible individual (DRI).",
    "Time-Box Buffer: Leave 10% of meeting time unallocated for wrap-up and confirming action items aloud."
  ],
  "pitfalls": [
    "Writing chronological 'Person A said X, Person B replied Y' transcripts that nobody reads.",
    "Leaving action items without due dates or assigning them to 'we'.",
    "Scheduling a 60-minute meeting when 30 minutes of async pre-read plus 20 minutes of decision-making would suffice."
  ],
  "checklist": [
    "Time-boxed Agenda with Goal, Pre-Reads, and `[Decide/Discuss/Inform]` tags (when preparing) OR Decision-Oriented Minutes (when summarizing).",
    "Decisions section placed at the top of minutes.",
    "Every Action Item has 1 named Owner, 1 concrete Deliverable, and 1 Due Date.",
    "Open Questions / Parking Lot logged for follow-up."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
