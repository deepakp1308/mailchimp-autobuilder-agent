# Cross-Product Integration — TC-23 to TC-25

## TC-23: Email + Social Post Unified Creation

**Builders:** nuni, ai | **Priority:** P2 | **Complexity:** medium | **Est:** 15 min

| step_id | Stage | Builder | Action | Expected |
|---------|-------|---------|--------|----------|
| tc23_01 | 3–4 | both | Create email campaign with promo message + hero image | Email content ready |
| tc23_02 | 1 | both | Locate option to create matching social post from workflow | Social creation accessible |
| tc23_03 | 4 | both | Create social post → verify content/image consistency | Content reusable |
| tc23_04 | 9 | both | Check whether social + email schedulable together | Unified or separate |

**Watch-for:**
- DA-004: No template marketplace — social post may need to be built entirely from scratch
- Social post creation may be a completely separate workflow with no content carry-over
- Image dimensions and copy length constraints differ between email and social
- AI Chat Editor may not support multi-channel content generation in one session

---

## TC-24: AI Builder + Automation Integration

**Builders:** nuni, ai | **Priority:** P1 | **Complexity:** complex | **Est:** 25 min

| step_id | Stage | Builder | Action | Expected |
|---------|-------|---------|--------|----------|
| tc24_01 | 2–4 | ai | Create welcome email via AI Chat Editor | Email generated |
| tc24_02 | 1 | both | Navigate to Automations → create/select welcome series | Automation accessible |
| tc24_03 | 9 | both | Attach AI-generated email to automation trigger step | Email attached |
| tc24_04 | 7 | both | Preview email within automation context | Content matches |
| tc24_05 | 9 | both | Verify automation activatable with attached email | Activation possible |

**Watch-for:**
- UB-003: AI may create duplicate campaign — automation may reference wrong campaign ID
- UB-001: Content mismatch — automation preview may show wrong template content
- Email created via AI Chat Editor may not be compatible with automation email slots
- Automation email editing may open a different editor than the one used to create it

---

## TC-25: Campaign Performance to Next Campaign Loop

**Builders:** nuni, ai | **Priority:** P2 | **Complexity:** medium | **Est:** 15 min

| step_id | Stage | Builder | Action | Expected |
|---------|-------|---------|--------|----------|
| tc25_01 | 1 | both | Open sent campaign performance report | Report loads with metrics |
| tc25_02 | 1 | both | Look for "Create similar" or "Improve next" action | Next-step action visible |
| tc25_03 | 2 | ai | Start new campaign → check if AI references past data | Insights carry forward |
| tc25_04 | 4 | both | Document whether best subject/top links inform next | Recommendations available |

**Watch-for:**
- DA-014: AI adoption under 5% — AI likely doesn't leverage past campaign performance
- DA-015: Top 1% users build manually with zero AI — performance loop not AI-connected
- "Create similar" may simply duplicate campaign without any intelligence applied
- Performance data (open rate, clicks, revenue) may not be accessible to the AI context
