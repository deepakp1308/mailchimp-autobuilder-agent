# Preview & Testing — TC-16 to TC-19

## TC-16: Preview Accuracy Across Clients

**Builders:** nuni, ai | **Priority:** P1 | **Complexity:** medium | **Est:** 15 min

| step_id | Stage | Builder | Action | Expected |
|---------|-------|---------|--------|----------|
| tc16_01 | 3–4 | both | Build email with heading, image, text, button, footer | Standard email complete |
| tc16_02 | 7 | both | Preview desktop mode → screenshot | Desktop rendering accurate |
| tc16_03 | 7 | both | Preview mobile mode → screenshot | Mobile rendering accurate |
| tc16_04 | 8 | both | Send test email → compare to in-editor previews | Rendering matches preview |

**Watch-for:**
- DA-006: No product grid layout — preview may show different layout than expected
- Button styling (border-radius, padding) may differ between preview and actual email clients
- Image sizing may not match across preview modes and actual email renders
- Outlook-specific rendering issues not visible in preview

---

## TC-17: Test Email Send and Verification

**Builders:** nuni, ai | **Priority:** P0 | **Complexity:** simple | **Est:** 10 min

| step_id | Stage | Builder | Action | Expected |
|---------|-------|---------|--------|----------|
| tc17_01 | 3–4 | both | Build simple email: heading, paragraph, image, button, footer | Email ready |
| tc17_02 | 8 | both | Click "Send test email" → enter MC_TEST_EMAIL | Test send initiated |
| tc17_03 | 8 | both | Verify email arrives in inbox within 2 minutes | Email delivered |
| tc17_04 | 8 | both | Open test email → verify content and links | All content correct |

**Watch-for:**
- UB-003: AI may create duplicate campaign — test send may go from wrong campaign
- Test email may land in spam/junk depending on domain configuration
- Links in test email should be trackable but not count as real engagement
- Footer must include unsubscribe link even in test sends

---

## TC-18: Link Validation Before Send

**Builders:** nuni, ai | **Priority:** P1 | **Complexity:** medium | **Est:** 15 min

| step_id | Stage | Builder | Action | Expected |
|---------|-------|---------|--------|----------|
| tc18_01 | 4 | both | Add 5 links: 2 valid, 1 broken, 1 mailto, 1 placeholder '#' | Links configured |
| tc18_02 | 9 | both | Navigate to pre-send checklist → check for link warnings | Broken link flagged |
| tc18_03 | 9 | both | Attempt to proceed with broken link → document warning | Warning blocks or warns |
| tc18_04 | 4 | both | Fix broken link → verify warning clears | Validation passes |

**Watch-for:**
- UB-007: AI may overwrite user-configured links during regeneration
- Placeholder '#' links may not be flagged as invalid
- mailto links may be incorrectly flagged as broken
- Link validation may not run automatically — user must trigger manually

---

## TC-19: Accessibility Compliance Check

**Builders:** nuni, ai | **Priority:** P2 | **Complexity:** medium | **Est:** 15 min

| step_id | Stage | Builder | Action | Expected |
|---------|-------|---------|--------|----------|
| tc19_01 | 6 | both | Add 3 images without alt text → check for prompts | Builder prompts for alt text |
| tc19_02 | 4 | both | Verify heading hierarchy H1 → H2 → H3 enforceable | Hierarchy maintained |
| tc19_03 | 5 | both | Check button/link color contrast vs WCAG AA | Sufficient contrast |
| tc19_04 | 7 | both | Inspect editor UI ARIA roles (progress, dialogs) | ARIA attributes present |

**Watch-for:**
- UB-013: Campaign progress indicator has no ARIA progressbar role
- SE-004: No keyboard alternative for block insertion — accessibility barrier
- Alt text may not be prompted — images can be sent without descriptive text
- Color contrast checker may not be built into the editor
