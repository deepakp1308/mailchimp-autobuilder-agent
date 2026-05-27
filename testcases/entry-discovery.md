# Entry & Discovery — TC-01 to TC-04

## TC-01: First-Time Email Creation Path

**Builders:** nuni, ai | **Priority:** P0 | **Complexity:** medium | **Est:** 15 min

| step_id | Stage | Builder | Action | Expected |
|---------|-------|---------|--------|----------|
| tc01_01 | 1 | both | Navigate to home dashboard → click "Create email" | Builder selection or default builder loads |
| tc01_02 | 1 | ai | Document which builder loads by default | AI Chat Editor loads from "Design email" |
| tc01_03 | 1 | nuni | Navigate Content → Email templates → Create from scratch | NUNI template editor loads |
| tc01_04 | 1 | both | Attempt cross-navigation between builders | Clear path or toggle visible |
| tc01_05 | 1 | both | Score each path on step count, clarity, time-to-editor | Both reachable in ≤3 clicks |

**Watch-for:**
- SE-001: NUNI editor hidden from primary "Create email" path — user must know to go via Templates
- UB-002: "Design email" routes exclusively to AI Chat Editor — no template builder option visible
- SE-002: "Create from scratch" button may disable after first click

---

## TC-02: Template-First vs AI-First Path Comparison

**Builders:** nuni, ai | **Priority:** P1 | **Complexity:** medium | **Est:** 15 min

| step_id | Stage | Builder | Action | Expected |
|---------|-------|---------|--------|----------|
| tc02_01 | 2 | nuni | Templates page → select pre-built template → customize | Template loads in NUNI editor |
| tc02_02 | 1 | ai | Create email → campaign checklist → "Design email" | AI Chat Editor loads |
| tc02_03 | 2 | both | Compare step count and time to first editable content | Similar step counts |
| tc02_04 | 1 | both | Document confusion where paths diverge | No dead-end navigation |

**Watch-for:**
- UB-002: No path to template builder from campaign checklist
- DA-013: Standard editor accessible only via Templates, not from "Create email" or "Design email"
- Template-first path requires extra steps to connect template to campaign

---

## TC-03: SMS Creation Entry Point

**Builders:** nuni, ai | **Priority:** P1 | **Complexity:** simple | **Est:** 10 min

| step_id | Stage | Builder | Action | Expected |
|---------|-------|---------|--------|----------|
| tc03_01 | 1 | both | Navigate to Mailchimp home → locate SMS creation | SMS entry point visible |
| tc03_02 | 1 | nuni | Attempt to create an SMS campaign via standard flow | SMS builder loads |
| tc03_03 | 1 | ai | Prompt AI Chat Editor to create SMS content | AI creates or explains limitation |
| tc03_04 | 1 | both | Document friction, missing features, or channel confusion | Clear channel labeling |

**Watch-for:**
- UB-009: "Create email" overlay has reduced functionality vs campaign context
- SMS may require separate entry point not co-located with email creation
- AI may not distinguish SMS vs email content generation

---

## TC-04: Returning User with Draft Recovery

**Builders:** nuni, ai | **Priority:** P1 | **Complexity:** medium | **Est:** 15 min

| step_id | Stage | Builder | Action | Expected |
|---------|-------|---------|--------|----------|
| tc04_01 | 3–4 | both | Create email with 3–5 blocks, save as draft | Draft saved confirmation |
| tc04_02 | 10 | both | Navigate away to dashboard or another section | Editor exits cleanly |
| tc04_03 | 1 | both | Return to drafts list → locate saved draft by name | Draft listed and identifiable |
| tc04_04 | 4 | both | Open draft → verify content, styling, config preserved | All content intact |
| tc04_05 | 4 | ai | Verify AI conversation thread is intact and labeled | Thread distinguishable |

**Watch-for:**
- UB-008: AI conversation thread names truncated and indistinguishable in sidebar
- SE-002: "Create from scratch" becomes disabled — may affect re-entry
- Unsaved changes may be lost if user navigates away without explicit save
