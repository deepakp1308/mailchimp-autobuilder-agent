---
name: autobuilder
description: >-
  Automated Mailchimp email builder UX audit agent. Replicates real customer
  email patterns in both the NUNI (standard drag-and-drop) editor and AI Chat
  Builder, logs usability issues as JSONL findings with screenshots, and
  generates comparative HTML reports. Use when the user says run autobuilder,
  email builder audit, NUNI vs AI test, builder UX scrawl, or TestJam.
---

# Mailchimp AutoBuilder Agent

Automated UX audit agent for Mailchimp email builders. Replicates data-driven
email patterns (BigQuery top 1%) across NUNI and AI Chat builders on a real
account, captures friction at every step, and produces scored comparison reports.

## Non-negotiables

1. **Draft only** — never click Send, Schedule, or Publish. Save as draft and exit.
2. **Test sends only** — send test emails ONLY to the address in `MC_TEST_EMAIL` env var.
3. **Test audience only** — use the existing account audience; do not import contacts.
4. **Naming** — prefix `AutoBuilder_` on all campaigns and templates.
5. **Credentials** — `MC_EMAIL` / `MC_PASSWORD` from env only; never commit or log.
6. **2FA** — pause and ask the user to complete in the browser; resume with `browser_snapshot`.
7. **Stop conditions** — login fails twice; same step deadlocks three times; campaign accidentally activated.

## Pre-flight

1. Read persona playbook: [personas/ecommerce-promo.md](personas/ecommerce-promo.md), [newsletter.md](personas/newsletter.md), or [proserv-leadgen.md](personas/proserv-leadgen.md).
2. Read stage taxonomy below.
3. Confirm env: `MC_EMAIL`, `MC_PASSWORD`, `MC_TEST_EMAIL`.
4. Open browser → `https://login.mailchimp.com/` → login.
5. Initialize run log: `findings/run-<ISO-date>.jsonl`.
6. Ask user: which builder(s)? `nuni` | `ai` | `both`
7. Ask user: which persona(s)? `ecommerce` | `newsletter` | `proserv` | `all`

## Stage taxonomy (10-stage email builder workflow)

| Stage | Name | Description |
|-------|------|-------------|
| 1 | Entry & Navigation | Finding the email creation entry point |
| 2 | Template / Starting Point | Selecting template, starting from scratch, or AI prompt |
| 3 | Block Insertion | Adding content blocks to the email canvas |
| 4 | Content Editing | Editing text, headings, buttons, links |
| 5 | Style & Brand | Applying fonts, colors, brand kit, global styles |
| 6 | Image & Media | Uploading, placing, and managing images/video |
| 7 | Preview & Responsive | Desktop/mobile preview, responsive checks |
| 8 | Test Send | Sending test email, verifying delivery |
| 9 | Campaign Setup | Configuring To, From, Subject, Send time |
| 10 | Save & Exit | Saving as draft, exiting without sending |

## NUNI builder workflow (cursor-ide-browser)

1. Navigate: Home → Campaigns → Email templates → Create from scratch
2. Editor loads at `/email/templates/editor?id=<id>`
3. For each persona playbook step:
   - Attempt the action (drag block, edit text, configure button, etc.)
   - `browser_take_screenshot` after every meaningful interaction
   - Append JSONL finding with `builder: "nuni"`, step result, and evidence
4. After all steps: Preview (Desktop/Mobile/Inbox), Send test, Save and exit
5. Note: blocks are drag-and-drop ONLY — document if click-to-insert fails

## AI Chat builder workflow (cursor-ide-browser)

1. Navigate: Home → Create email → campaign checklist → Design email
2. AI Chat Editor loads at `/chat/editor?id=<id>`
3. Enter persona-specific prompt describing the target email
4. Document AI response: tasks completed, strategy panel, content accuracy
5. Click "Generate email" — screenshot the result
6. Compare generated email to persona target: block count, content fidelity, layout
7. Attempt iterative refinement via chat ("add a product section", "change the CTA")
8. Preview, test send, save and exit
9. Note: AI may create a NEW campaign instead of populating existing — document if so

## Finding record (append JSONL)

Each line must validate against [schemas/finding-schema.json](schemas/finding-schema.json).

Required fields:
- `run_id` — ISO date
- `builder` — `nuni` | `ai` | `both`
- `persona` — `ecommerce` | `newsletter` | `proserv` | `setup`
- `step_id` — from persona playbook
- `stage` — 1–10 (see taxonomy)
- `status` — `pass` | `fail` | `blocked`
- `title` — one-line description
- `observed` — what actually happened
- `expected` — what should have happened
- `severity` — `P0` | `P1` | `P2` | `P3`
- `evidence` — `{ "url", "timestamp", "screenshot" }`

Optional enrichment:
- `testcase_id` — TC-01 through TC-25 if running TestJam
- `block_type` — which content block was being tested
- `fix_proposal` — structured fix suggestion

**Severity guide:**

| Level | When |
|-------|------|
| P0 | Content mismatch (wrong email loaded), data loss, accidental send |
| P1 | Cannot complete step without workaround; feature entirely blocked |
| P2 | Confusing/slow; workaround exists but adds significant friction |
| P3 | Polish, copy, minor UI inconsistency |

## TestJam mode (optional)

If user requests TestJam, load [testcases/tc-registry.json](testcases/tc-registry.json) and execute each applicable test case. Log findings with `testcase_id` field set.

25 test cases across 6 categories:
- TC-01 to TC-04: Entry & Discovery
- TC-05 to TC-10: Content Creation
- TC-11 to TC-15: Editing & Customization
- TC-16 to TC-19: Preview & Testing
- TC-20 to TC-22: Sending & Publishing
- TC-23 to TC-25: Cross-Product Integration

## Post-run synthesis

1. Run: `python3 scripts/append_finding.py` (already done during run)
2. Run: `python3 scripts/compare_builders.py` — score NUNI vs AI
3. Run: `python3 scripts/build_report.py` — generate HTML report
4. Report lands in `reports/run-<date>.html`

## Outputs

| Artifact | Path |
|----------|------|
| Raw findings | `findings/run-<date>.jsonl` |
| Screenshots | `screenshots/run-<date>/` |
| HTML report | `reports/run-<date>.html` |
| Builder comparison | stdout from `compare_builders.py` |

Do not commit `.env`, `findings/*.jsonl`, or `screenshots/`.
