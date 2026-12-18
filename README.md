# Running Focused Meeting Agendas and Decision-Oriented Minutes (Thiết kế lịch trình họp tập trung và biên bản chốt quyết định)

> **Category / Danh mục:** Technical & Business Writing | **Repository:** `vbc-official/doc-meeting-agenda-decision-minutes` | **License:** MIT

- **EN:** Designs time-boxed meeting agendas with pre-reads and produces crisp, decision-oriented meeting minutes that capture Decisions, Action Items (Who/What/When), and Open Questions.
- **VI:** **Thiết kế lịch trình họp tập trung và biên bản chốt quyết định** - Xây dựng agenda họp giới hạn thời gian kèm tài liệu đọc trước và lập biên bản súc tích ghi rõ Quyết định, Hành động (Ai/Việc gì/Khi nào) và Câu hỏi mở.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **Running Focused Meeting Agendas and Decision-Oriented Minutes** (**Thiết kế lịch trình họp tập trung và biên bản chốt quyết định**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- Preparing an agenda for a cross-functional sync, architecture review, or executive steering committee.
- Turning raw meeting notes or a transcript into clean, actionable minutes for attendees and absentees.
- Reforming recurring meetings that lack clear outcomes or follow-through.

**Sample Prompts (EN / VI):**
- *"Use `doc-meeting-agenda-decision-minutes` to execute Running Focused Meeting Agendas and Decision-Oriented Minutes for my current project."*
- *"Áp dụng skill `doc-meeting-agenda-decision-minutes` (Thiết kế lịch trình họp tập trung và biên bản chốt quyết định) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for Running Focused Meeting Agendas and Decision-Oriented Minutes."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- No agenda, no meeting: every agenda item must declare a purpose (Inform, Discuss, or Decide) and a time box.
- Outcomes over transcripts: minutes record what was decided and who owns what, not a blow-by-blow play-by-play of who said what.
- Every action item needs three fields: Owner (single person), Deliverable (concrete verb), and Due Date.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Meeting Type & Goal** | Meeting title, date, duration, attendees, and the primary decision or outcome required. |
| **Topics or Raw Notes** | Proposed agenda topics with owners, or raw notes/transcript to synthesize into minutes. |
| **Pre-Read Links** | Documents, dashboards, or PRs attendees should review before joining. |
| **Distribution Channel** | Where minutes will be posted (Confluence, Notion, Slack, email). |

**Sample JSON Payload (`input.json`):**
```json
{
  "Meeting Type & Goal": "<Meeting title, date, duration, attendees, and th>",
  "Topics or Raw Notes": "<Proposed agenda topics with owners, or raw notes>",
  "Pre-Read Links": "<Documents, dashboards, or PRs attendees should r>",
  "Distribution Channel": "<Where minutes will be posted (Confluence, Notion>"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

### Step 1: Structure the Time-Boxed Agenda
  - Add a header with Meeting Goal, Attendees, Date/Time, and Pre-Reads (marked 'Read before meeting').
  - List each topic with `[Owner]`, `[Tag: Decide | Discuss | Inform]`, and `[Minutes]` summing to 90% of the slot.

### Step 2: Extract Decisions Made (For Minutes)
  - Group all finalized choices into a prominent 'Decisions' section at the top of the minutes.
  - Include 1 line of key rationale and any dissenting constraint or condition.

### Step 3: Capture Action Items with Single Owners
  - Create an Action Items table with columns: `Action Item`, `Owner` (one name only), `Due Date`, and `Status`.
  - Convert vague intentions ('We should look into...') into concrete deliverables ('@Alex: Benchmark Redis cluster memory by Fri 2026-05-08').

### Step 4: Log Parking-Lot Items and Open Questions
  - Record unresolved questions, blockers, and out-of-scope topics in an 'Open Questions / Next Meeting' section with an assigned follow-up owner.
  - Discard small talk and tangential discussion from the final record.

### Step 5: Format for 60-Second Async Consumption
  - Place Decisions and Action Items above discussion summaries so absent stakeholders get the full outcome in 60 seconds.
  - Ensure names, dates, and linked tickets are accurate.

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- Agenda Item Format: `[10m] [Decide] Approve Q3 API deprecation timeline - Owner: @Maya`.
- Single-Owner Rule: Never assign an action item to 'Team' or two people; pick one directly responsible individual (DRI).
- Time-Box Buffer: Leave 10% of meeting time unallocated for wrap-up and confirming action items aloud.

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Writing chronological 'Person A said X, Person B replied Y' transcripts that nobody reads.
- [!] Leaving action items without due dates or assigning them to 'we'.
- [!] Scheduling a 60-minute meeting when 30 minutes of async pre-read plus 20 minutes of decision-making would suffice.

### Verification Checklist
- [ ] Time-boxed Agenda with Goal, Pre-Reads, and `[Decide/Discuss/Inform]` tags (when preparing) OR Decision-Oriented Minutes (when summarizing).
- [ ] Decisions section placed at the top of minutes.
- [ ] Every Action Item has 1 named Owner, 1 concrete Deliverable, and 1 Due Date.
- [ ] Open Questions / Parking Lot logged for follow-up.

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/doc-meeting-agenda-decision-minutes.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\doc-meeting-agenda-decision-minutes` (Windows) or `~/.gemini/config/plugins/doc-meeting-agenda-decision-minutes` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/doc-meeting-agenda-decision-minutes/` into `.agents/skills/doc-meeting-agenda-decision-minutes` or `.claude/skills/doc-meeting-agenda-decision-minutes`.

### Repository Layout / Cấu trúc tệp
```text
doc-meeting-agenda-decision-minutes/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/doc-meeting-agenda-decision-minutes/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
