---
name: doc-meeting-agenda-decision-minutes
description: >-
  Use when: Preparing an agenda for a cross-functional sync, architecture review, or executive steering committee. Designs time-boxed meeting agendas with pre-reads and produces crisp, decision-oriented meeting minutes that capture Decisions, Action Items (Who/What/When), and Open Questions. Produces: Time-boxed Agenda with Goal, Pre-Reads, and `[Decide/Discuss/Inform]` tags (when preparing) OR Decision-Oriented Minutes (when summarizing). | Kích hoạt khi cần: Thiết kế lịch trình họp tập trung và biên bản chốt quyết định - Xây dựng agenda họp giới hạn thời gian kèm tài liệu đọc trước và lập biên bản súc tích ghi rõ Quyết định, Hành động (Ai/Việc gì/Khi nào) và Câu hỏi mở..
---

# Running Focused Meeting Agendas and Decision-Oriented Minutes (Thiết kế lịch trình họp tập trung và biên bản chốt quyết định)

> **Language Rule / Quy tắc ngôn ngữ:** Respond in the user's language (English or Vietnamese) or bilingually when requested.
> **Category / Danh mục:** Technical & Business Writing | **Repository:** `vbc-official/doc-meeting-agenda-decision-minutes`
> **VI Summary:** Xây dựng agenda họp giới hạn thời gian kèm tài liệu đọc trước và lập biên bản súc tích ghi rõ Quyết định, Hành động (Ai/Việc gì/Khi nào) và Câu hỏi mở.

## 1. When to Use / Khi nào kích hoạt
- Preparing an agenda for a cross-functional sync, architecture review, or executive steering committee.
- Turning raw meeting notes or a transcript into clean, actionable minutes for attendees and absentees.
- Reforming recurring meetings that lack clear outcomes or follow-through.

## 2. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn
- No agenda, no meeting: every agenda item must declare a purpose (Inform, Discuss, or Decide) and a time box.
- Outcomes over transcripts: minutes record what was decided and who owns what, not a blow-by-blow play-by-play of who said what.
- Every action item needs three fields: Owner (single person), Deliverable (concrete verb), and Due Date.

## 3. Required Inputs / Dữ liệu đầu vào
| Input Field | Requirement & Format |
| :--- | :--- |
| **Meeting Type & Goal** | Meeting title, date, duration, attendees, and the primary decision or outcome required. |
| **Topics or Raw Notes** | Proposed agenda topics with owners, or raw notes/transcript to synthesize into minutes. |
| **Pre-Read Links** | Documents, dashboards, or PRs attendees should review before joining. |
| **Distribution Channel** | Where minutes will be posted (Confluence, Notion, Slack, email). |

## 4. Step-by-Step Workflow / Quy trình thực hiện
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

## 5. Rules, Formulas & Guardrails / Quy tắc kiểm soát
- Agenda Item Format: `[10m] [Decide] Approve Q3 API deprecation timeline - Owner: @Maya`.
- Single-Owner Rule: Never assign an action item to 'Team' or two people; pick one directly responsible individual (DRI).
- Time-Box Buffer: Leave 10% of meeting time unallocated for wrap-up and confirming action items aloud.

## 6. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu
### Common Pitfalls to Avoid
- [!] Writing chronological 'Person A said X, Person B replied Y' transcripts that nobody reads.
- [!] Leaving action items without due dates or assigning them to 'we'.
- [!] Scheduling a 60-minute meeting when 30 minutes of async pre-read plus 20 minutes of decision-making would suffice.

### Verification Checklist
- [ ] Time-boxed Agenda with Goal, Pre-Reads, and `[Decide/Discuss/Inform]` tags (when preparing) OR Decision-Oriented Minutes (when summarizing).
- [ ] Decisions section placed at the top of minutes.
- [ ] Every Action Item has 1 named Owner, 1 concrete Deliverable, and 1 Due Date.
- [ ] Open Questions / Parking Lot logged for follow-up.
