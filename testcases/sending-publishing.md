# Sending & Publishing — TC-20 to TC-22

## TC-20: Full Campaign Launch Flow

**Builders:** nuni, ai | **Priority:** P0 | **Complexity:** complex | **Est:** 30 min

| step_id | Stage | Builder | Action | Expected |
|---------|-------|---------|--------|----------|
| tc20_01 | 9 | both | Create campaign → configure To (audience/segment) | Recipients set |
| tc20_02 | 9 | both | Configure From (name + email address) | Sender configured |
| tc20_03 | 9 | both | Set Subject line and preview text | Subject saved |
| tc20_04 | 3–4 | nuni | Design email content in NUNI editor | Content complete |
| tc20_05 | 3–4 | ai | Design email content in AI Chat Editor | Content generated |
| tc20_06 | 9 | both | Select send time (immediate vs scheduled) + timezone | Schedule confirmed |
| tc20_07 | 9 | both | Complete pre-send checklist — all 5 items green | Ready-to-send state |
| tc20_08 | 10 | both | Save as draft — do NOT send | Draft saved safely |

**Watch-for:**
- UB-003: AI creates duplicate campaign instead of populating existing one — all config lost
- UB-007: AI may overwrite user-configured subject line without asking
- UB-006: From domain rewrite warning may confuse users
- Checklist may show green even when content has issues
- Always save as draft — never click Send or Schedule

---

## TC-21: A/B Test Setup for Subject Line

**Builders:** nuni, ai | **Priority:** P1 | **Complexity:** medium | **Est:** 15 min

| step_id | Stage | Builder | Action | Expected |
|---------|-------|---------|--------|----------|
| tc21_01 | 9 | both | Create campaign → navigate to A/B test config | A/B option visible |
| tc21_02 | 9 | both | Add two subject line variants | Variants saved |
| tc21_03 | 9 | both | Configure split % and winner metric (open rate) | Split configured |
| tc21_04 | 7 | both | Preview both variants → verify correct subject | Variants render correctly |

**Watch-for:**
- UB-007: AI may overwrite both subject line variants on regeneration
- A/B test option may be buried in advanced settings
- Winner criteria options may be limited (open rate only vs click rate)
- Split percentage UI may not clearly show the winner-remainder segment

---

## TC-22: Resend to Non-Openers Flow

**Builders:** nuni, ai | **Priority:** P2 | **Complexity:** medium | **Est:** 15 min

| step_id | Stage | Builder | Action | Expected |
|---------|-------|---------|--------|----------|
| tc22_01 | 1 | both | Navigate to previously sent campaign in campaign list | Campaign found |
| tc22_02 | 1 | both | Locate "Resend to non-openers" or replicate option | Action discoverable |
| tc22_03 | 9 | both | Modify subject line for resend | Subject editable |
| tc22_04 | 9 | both | Verify audience filtered to non-openers only | Targeting correct |

**Watch-for:**
- UB-008: Campaign thread names truncated — finding the right sent campaign may be difficult
- Resend option may be nested under campaign report rather than campaign list
- Original email content must be preserved — only subject and timing should change
- Non-opener targeting may require minimum time window after original send
