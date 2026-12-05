# Mailchimp AutoBuilder Agent

<!-- pm-agent-operating-guide:start -->
## How product teams compare email-building workflows

The [AutoBuilder skill](.cursor/skills/autobuilder/SKILL.md) gives a browser-capable agent a persona, a target email, and a ten-stage observation protocol. A PM chooses the target jobs and task mix. Design or research independently reviews the screenshots. The editor teams decide which defects to reproduce and whether a design change warrants a customer test.

| Problem and criticality | Design response | Decision supported |
|---|---|---|
| A draft can look complete while the path to produce it is undiscoverable. | Follow a [newsletter persona](personas/newsletter.md) or another supplied playbook from entry through save, recording which step becomes difficult. | Decide where navigation or guidance needs a focused prototype. |
| A visual editor and conversational builder can appear equivalent because they were tested on different tasks. | Pick applicable cases from the [TestJam registry](testcases/tc-registry.json), use matching target content, and keep builder, persona and step IDs on each observation. | Compare like-for-like completion and failure severity before allocating engineering work. |
| A high-impact defect can disappear inside an average pass rate. | Capture expected behavior, observed behavior, evidence, and severity in the [finding schema](schemas/finding-schema.json). The scoring script also reports a severity-weighted burden. | Prioritize a reproducible content mismatch over cosmetic polish. |
| Retesting an editor release can consume more time than the original review. | Reuse the same task inputs and record new results in a distinct JSONL run. | Measure changes since the last build and decide which scenarios need further testing. |

### Architecture and run boundary

1. A browser-capable host interprets the skill and performs the UI actions. The repo provides persona and test instructions. The three Python scripts handle logging, scoring, and report rendering.
2. After each meaningful interaction, verify the resulting UI state, capture a screenshot, and invoke [the append script](scripts/append_finding.py). It adds a timestamp when needed. Validate findings separately against the JSON schema.
3. Pass the same run file explicitly to [the comparison](scripts/compare_builders.py) and [HTML renderer](scripts/build_report.py). The comparison counts passes, failures and blocked steps per builder, then totals issue weights. An observation labeled `both` contributes to each builder.
4. Pair like tasks when interpreting scores. Small samples or different task mixes cannot establish builder superiority. A scoped test workspace is required to check draft persistence, genuine model generation, responsive delivery, or account-specific behavior.

On December 5, 2026, OpenAI Codex followed the skill’s audit protocol in headless Chromium using the [offline editor storyboard](https://github.com/deepakp1308/klaviyo-flows-competitive-analysis/blob/6df60a8869eee8c06c935c7f77b4292512f2ae0c/freddie-deepak-phase1-prototype/index.html). Two visual-editor and three AI-editor scene transitions reached their expected visible states. Five findings passed schema validation, five screenshots were captured, and both comparison and report rendering completed. The storyboard simulates image reconstruction. These outcomes verify the audit pipeline on a prototype. Production parity, model output quality, and completion by actual customers remain unmeasured.

### Measuring value

Before an editor change, record baseline time to prepare and execute the same tasks manually, including evidence review. On the candidate build, compare minutes per reviewed task, reproducible defects per attempted task, and time from discovery to a verified fix. Run matched tasks with target customers to estimate unassisted completion and content fidelity. Track how many competing concepts the team can test within one planning cycle. Assess any launch-speed or adoption gain separately using release lead time and the eligible-customer denominator.

### Verification record · December 5, 2026

**Run date** December 5, 2026. **Operator** OpenAI Codex using local Playwright Chromium at a 1440 × 950 viewport. **Skill revision** `e07d161f6b8df64343de0362efdcbe1e7b8d20f8`. **Input** The [published Phase 1 editor storyboard](https://github.com/deepakp1308/klaviyo-flows-competitive-analysis/blob/6df60a8869eee8c06c935c7f77b4292512f2ae0c/freddie-deepak-phase1-prototype/index.html) opened locally. All HTTP and HTTPS page requests were blocked.

Codex followed the stored [browser audit and finding protocol](https://github.com/deepakp1308/mailchimp-autobuilder-agent/blob/e07d161f6b8df64343de0362efdcbe1e7b8d20f8/.cursor/skills/autobuilder/SKILL.md). It selected a newsletter editing task, mapped visual and conversational surfaces to the two schema labels, chose five meaningful clicks, specified the next expected visible scene, checked the displayed result and location hash after each click, and recorded observations and screenshots. No model call was made by the storyboard. The repository's unmodified writers and scoring scripts processed the resulting evidence.

| Path | Clicks with independently checked visible end states | Outcome |
|---|---|---|
| Visual-editor prototype | Select hero image `s01-1 → s01-2`, then open image controls `s01-2 → s01-3` | Two of two transitions passed |
| AI-editor prototype | Attach prototype asset `s04-1 → s04-2`, review reconstruction `s04-2 → s04-3`, then open the editable email `s04-3 → s04-4` | Three of three transitions passed |

All five JSONL findings validated against the repo schema. All five screenshot files existed. Both `scripts/compare_builders.py` and `scripts/build_report.py` exited successfully. The run file SHA-256 was `90c50d8d11dcbd7b7301556badf12874cf3f2766381dcd0381d72c1d52b1d79c`; the HTML report SHA-256 was `af4c1cde7c5e2633d760d061dd8ffe6ad0e6c85abeaee297e13f0adc3b93b9c2`.

**Interpretation** The branch names identify prototype modes. Each task was deliberately chosen from a supported storyboard interaction. Different tasks, small denominators and scripted responses prevent a comparison of customer outcomes across the production editors. The live account workflow, generation quality, delivery, full TestJam suite and actual customer accessibility or usability remain unverified.
<!-- pm-agent-operating-guide:end -->

Automated UX audit agent for Mailchimp email builders. Uses Cursor's browser MCP to replicate real customer email patterns in both the **NUNI (standard drag-and-drop) editor** and the **AI Chat Builder**, documenting every friction, bug, barrier, and usability issue with screenshots and structured JSONL findings.

## Purpose

Mailchimp has two email builders:
- **NUNI editor** — traditional drag-and-drop block builder (15 block types, Styles panel, Sections, Preview)
- **AI Chat Builder** — conversational AI interface ("Generate emails with Mailchimp AI") that creates email content from natural language prompts

This agent systematically evaluates both builders by:
1. Replicating **data-driven email patterns** from BigQuery analysis of 4.3M real campaigns
2. Running **25 structured test cases** (TestJam) covering entry, creation, editing, preview, sending, and cross-product workflows
3. Logging every finding as structured JSONL with severity, evidence, and fix proposals
4. Generating comparative HTML reports scoring NUNI vs AI

## Architecture

```
┌──────────────────────────────────────────────────┐
│                  User invokes skill              │
│          "Run AutoBuilder" in Cursor             │
└──────────────────────┬───────────────────────────┘
                       │
                       ▼
┌──────────────────────────────────────────────────┐
│              SKILL.md loads                       │
│   .cursor/skills/autobuilder/SKILL.md            │
│   - Non-negotiables (draft only, test only)      │
│   - Pre-flight checks (env, personas)            │
│   - 10-stage email builder taxonomy              │
└──────────────────────┬───────────────────────────┘
                       │
                       ▼
┌──────────────────────────────────────────────────┐
│           Browser MCP: Login to Mailchimp        │
│   browser_navigate → login.mailchimp.com         │
│   User completes 2FA if prompted                 │
└──────────────────────┬───────────────────────────┘
                       │
              ┌────────┴────────┐
              ▼                 ▼
┌─────────────────┐  ┌──────────────────┐
│   NUNI Builder  │  │  AI Chat Builder │
│   /templates/   │  │  /chat/editor    │
│   editor        │  │                  │
│                 │  │  Prompt → Plan → │
│  Drag blocks → │  │  Generate → Edit │
│  Edit content  │  │                  │
│  Style → Save  │  │  Preview → Save  │
└────────┬────────┘  └────────┬─────────┘
         │                    │
         └────────┬───────────┘
                  ▼
┌──────────────────────────────────────────────────┐
│         Per-step: Append JSONL finding           │
│   findings/run-YYYY-MM-DD.jsonl                  │
│   + browser_take_screenshot on P0/P1             │
└──────────────────────┬───────────────────────────┘
                       │
                       ▼
┌──────────────────────────────────────────────────┐
│              Post-run synthesis                   │
│   scripts/compare_builders.py → scored summary   │
│   scripts/build_report.py → HTML report          │
└──────────────────────────────────────────────────┘
```

## Data-Driven Personas

Personas are derived from BigQuery analysis of real Mailchimp customer behavior:

| Persona | Source | Blocks | Block Types | Open Rate | Click Rate |
|---------|--------|--------|-------------|-----------|------------|
| **E-commerce Promo** | Top 1% of 920K e-commerce campaigns | 105 | 10 | 41% | 4.1% |
| **Newsletter** | Top 1% of 3.4M non-e-commerce campaigns | 98 | 9 | 43% | 8.8% |
| **ProServ Lead Gen** | Representative professional services pattern | ~15 | 6 | — | — |

Each persona has a detailed playbook in `personas/` with step-by-step actions, expected results, content stubs, and known watch-for items.

## 25 TestJam Use Cases

Organized across 6 categories:

| Category | Test Cases | Focus |
|----------|------------|-------|
| Entry & Discovery | TC-01 to TC-04 | Finding the builder, template vs AI path, SMS, draft recovery |
| Content Creation | TC-05 to TC-10 | Complex emails, prompt fidelity, brand kit, merge tags |
| Editing & Customization | TC-11 to TC-15 | Editor switching, undo/redo, mobile, images, dynamic content |
| Preview & Testing | TC-16 to TC-19 | Client preview, test send, link validation, accessibility |
| Sending & Publishing | TC-20 to TC-22 | Launch flow, A/B test, resend to non-openers |
| Cross-Product | TC-23 to TC-25 | Social post, automation integration, performance loop |

Full registry in `testcases/tc-registry.json`. Playbooks in `testcases/*.md`.

## Finding Schema

Each finding is a JSON object appended to `findings/run-<date>.jsonl`:

```json
{
  "run_id": "2026-05-27",
  "builder": "nuni",
  "persona": "ecommerce",
  "step_id": "ecom_11_product_blocks",
  "stage": 3,
  "status": "blocked",
  "title": "Product blocks require connected e-commerce store",
  "observed": "Product block added but shows 'Connect your store' instead of product picker",
  "expected": "Product picker shows products from connected store",
  "severity": "P1",
  "block_type": "product",
  "testcase_id": "TC-05",
  "evidence": {
    "url": "https://us17.admin.mailchimp.com/email/templates/editor?id=123",
    "timestamp": "2026-05-27T03:47:00Z",
    "screenshot": "screenshots/run-2026-05-27/ecom_11_product_blocks.png"
  }
}
```

Full schema: `schemas/finding-schema.json`

### Severity Guide

| Level | When to Use |
|-------|-------------|
| **P0** | Content mismatch (wrong email loaded), data loss, accidental send risk |
| **P1** | Cannot complete step without workaround; feature entirely blocked |
| **P2** | Confusing or slow; workaround exists but adds significant friction |
| **P3** | Polish, copy, minor UI inconsistency |

## Quick Start

### Prerequisites

- [Cursor IDE](https://cursor.sh) with browser MCP enabled
- A Mailchimp test/sandbox account (do NOT use production)
- Python 3.10+ (for report generation scripts)

### Setup

```bash
# Clone the repo
git clone https://github.com/deepakp1308/mailchimp-autobuilder-agent.git
cd mailchimp-autobuilder-agent

# Configure credentials
cp .env.example .env
# Edit .env with your Mailchimp test account credentials
```

### Run the Agent

1. Open the repo in Cursor
2. Say: **"Run AutoBuilder"** (or "email builder audit", "NUNI vs AI test", "TestJam")
3. The agent will ask:
   - Which builder(s)? `nuni` / `ai` / `both`
   - Which persona(s)? `ecommerce` / `newsletter` / `proserv` / `all`
4. Complete 2FA in the browser when prompted
5. The agent executes the persona playbook, logging findings and taking screenshots
6. After the run, generate the report:

```bash
# Compare builders
python3 scripts/compare_builders.py

# Generate HTML report
python3 scripts/build_report.py
```

### Run TestJam (all 25 test cases)

Say: **"Run TestJam"** — the agent will execute all 25 test cases in both builders and log results.

## 10-Stage Email Builder Taxonomy

| Stage | Name | What's Evaluated |
|-------|------|-----------------|
| 1 | Entry & Navigation | Can the user find the email creation entry point? |
| 2 | Template / Starting Point | Template selection, AI prompt, or starting from scratch |
| 3 | Block Insertion | Adding content blocks to the email canvas |
| 4 | Content Editing | Editing text, headings, buttons, links, merge tags |
| 5 | Style & Brand | Fonts, colors, brand kit, global styles |
| 6 | Image & Media | Uploading, placing, managing images and video |
| 7 | Preview & Responsive | Desktop/mobile/inbox preview, responsive checks |
| 8 | Test Send | Sending test email, verifying delivery and content |
| 9 | Campaign Setup | Configuring To, From, Subject, Send time |
| 10 | Save & Exit | Saving as draft, exiting without sending |

## Outputs

| Artifact | Path | Committed |
|----------|------|-----------|
| Raw findings | `findings/run-<date>.jsonl` | No (gitignored) |
| Screenshots | `screenshots/run-<date>/` | No (gitignored) |
| HTML reports | `reports/run-<date>.html` | Yes |
| Builder comparison | stdout from `compare_builders.py` | No |

## Adding a New Persona

1. Copy `personas/custom.md.example` to `personas/your-persona.md`
2. Fill in the archetype, objective, target layout, and playbook steps
3. Add content stubs for subject line, headlines, CTAs
4. List known watch-for items based on prior audit findings
5. Update `SKILL.md` pre-flight section to reference the new persona

## Adding a Test Case

1. Add the test case to `testcases/tc-registry.json` with a unique ID
2. Add the playbook to the appropriate `testcases/<category>.md` file
3. The agent will pick it up automatically when running TestJam

## Safety Guardrails

- **Draft only** — campaigns are NEVER sent, scheduled, or published
- **Test sends only** — test emails go ONLY to the address in `MC_TEST_EMAIL`
- **Credentials** — stored in `.env` (gitignored), never logged or committed
- **No production data** — uses test audiences only, no real customer contact lists
- **Naming convention** — all campaigns/templates prefixed with `AutoBuilder_`
- **Stop conditions** — agent stops on login failure, repeated deadlocks, or accidental activation

## Prior Audit Findings (Cross-References)

This agent was built from findings across multiple audits:

| Audit | Key Findings | Issue IDs |
|-------|-------------|-----------|
| AI Chat Editor (UB Scrawler) | Content mismatch bug, campaign duplication, no manual editor fallback | UB-001 to UB-014 |
| Standard Editor | Hidden from default flow, drag-only insertion, panel collapse | SE-001 to SE-017 |
| Data-Driven Deep Audit | 105-block emails impossible to build efficiently, <5% AI adoption | DA-001 to DA-015 |
| TestJam Execution | NUNI 8% pass rate, AI 16% pass rate on 25 test cases | TC-01 to TC-25 |

## License

MIT
