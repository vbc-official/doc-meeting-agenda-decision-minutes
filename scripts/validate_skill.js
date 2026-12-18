#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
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
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function renderFullPlaybook(payload) {
  const val = validateInput(payload || {});
  const out = [
    `# Playbook: [${SKILL_SPEC.id}] ${SKILL_SPEC.title}`,
    `Ready: ${val.ready} (${val.readinessPercent}%)`,
    "",
    "## Steps",
  ];
  SKILL_SPEC.workflowSteps.forEach((s, i) => {
    out.push(`${i + 1}. ${s.stepTitle}`);
    s.actions.forEach((a) => out.push(`   - ${a}`));
  });
  out.push("", "## Rules");
  SKILL_SPEC.rules.forEach((r) => out.push(`- ${r}`));
  return out.join("\n");
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
