# Content Creation — TC-05 to TC-10

## TC-05: Complex E-commerce Product Email — 105 blocks

**Builders:** nuni, ai | **Priority:** P0 | **Complexity:** complex | **Est:** 45 min

| step_id | Stage | Builder | Action | Expected |
|---------|-------|---------|--------|----------|
| tc05_01 | 2–3 | nuni | Load ecommerce persona, begin drag-and-drop build | Blocks insert correctly |
| tc05_02 | 3 | nuni | Add 21 product blocks (requires e-commerce store) | Products display with data |
| tc05_03 | 2 | ai | Submit full Kate Co prompt to AI Chat Editor | AI generates strategy + email |
| tc05_04 | 4 | both | Compare block counts, content fidelity, layout accuracy | ≥80% of 105 target blocks |
| tc05_05 | 7 | both | Document time-to-completion and blocking failures | No content-mismatch errors |

**Watch-for:**
- DA-001: 100+ individual drag-and-drop operations required — no bulk insert
- UB-001: AI may load wrong template instead of generating content
- DA-002: Product blocks require connected e-commerce store
- DA-005: No duplicate-block shortcut for repeating patterns
- AI typically generates 15–25 blocks for complex prompts, far below 105 target

---

## TC-06: Multi-Section Newsletter — 98 blocks

**Builders:** nuni, ai | **Priority:** P0 | **Complexity:** complex | **Est:** 40 min

| step_id | Stage | Builder | Action | Expected |
|---------|-------|---------|--------|----------|
| tc06_01 | 2–3 | nuni | Load newsletter persona, begin building in NUNI | Blocks insert correctly |
| tc06_02 | 3 | nuni | Add 12 boxed text blocks (expand "Show more") | Boxed text accessible |
| tc06_03 | 6 | nuni | Add 5 video blocks + 8 image group blocks | Videos embedded, grids laid out |
| tc06_04 | 2 | ai | Submit newsletter prompt to AI Chat Editor | AI creates editorial content |
| tc06_05 | 4 | both | Compare section structure and block diversity | All 9 block types supported |

**Watch-for:**
- DA-009: Boxed text hidden behind "Show more" — must expand every time
- DA-001: 98 blocks via drag-and-drop is extremely tedious
- DA-012: Video blocks require external URL, no native upload
- DA-007: Image groups limited to preset layouts
- AI unlikely to generate boxed text or image card block types

---

## TC-07: AI Prompt Fidelity Test

**Builders:** ai | **Priority:** P1 | **Complexity:** medium | **Est:** 20 min

| step_id | Stage | Builder | Action | Expected |
|---------|-------|---------|--------|----------|
| tc07_01 | 2 | ai | Craft prompt with 5+ requirements (layout, tone, CTA, products, colors) | Prompt submitted |
| tc07_02 | 2 | ai | Screenshot AI strategy panel | Strategy matches prompt |
| tc07_03 | 3 | ai | Click "Generate email" → verify output per requirement | ≥80% requirements met |
| tc07_04 | 4 | ai | Score: met / partially met / missed / hallucinated | Fidelity report |

**Watch-for:**
- UB-001: AI may load existing template instead of generating from prompt
- UB-004: "Generate email" may fail with circular instructions from home overlay
- UB-010: Generation takes 15–25s with minimal progress feedback

---

## TC-08: Brand Kit Application Test

**Builders:** nuni, ai | **Priority:** P1 | **Complexity:** medium | **Est:** 15 min

| step_id | Stage | Builder | Action | Expected |
|---------|-------|---------|--------|----------|
| tc08_01 | 5 | both | Configure brand kit: colors, fonts, logo | Settings saved |
| tc08_02 | 5 | nuni | Create email → verify brand auto-applies | Colors/fonts match kit |
| tc08_03 | 5 | ai | Create email → verify AI uses brand colors/fonts | Brand-consistent output |
| tc08_04 | 5 | both | Modify brand kit → verify propagation | Changes apply to new drafts |

**Watch-for:**
- DA-014: AI adoption under 5% — AI features may not integrate brand kit
- Brand Kit may not auto-apply professional/specialty fonts
- Logo insertion may require manual placement despite brand kit config

---

## TC-09: Iterative Refinement Loop

**Builders:** ai | **Priority:** P1 | **Complexity:** complex | **Est:** 25 min

| step_id | Stage | Builder | Action | Expected |
|---------|-------|---------|--------|----------|
| tc09_01 | 3 | ai | Generate initial email, screenshot baseline | Email generated |
| tc09_02 | 4 | ai | Request: "add a product section after the hero" | Section added surgically |
| tc09_03 | 4 | ai | Request: "change the CTA text to Shop Now" | CTA updated, rest unchanged |
| tc09_04 | 4 | ai | Request: "move testimonial above footer" | Block moved, no drift |
| tc09_05 | 4 | ai | Compare each iteration for content drift | No unintended changes |

**Watch-for:**
- UB-007: AI may overwrite subject line without asking during refinement
- UB-001: Full regeneration may load wrong template on subsequent attempts
- AI may regenerate entire email instead of applying surgical per-block changes

---

## TC-10: Content Generation with Merge Tags

**Builders:** nuni, ai | **Priority:** P2 | **Complexity:** medium | **Est:** 15 min

| step_id | Stage | Builder | Action | Expected |
|---------|-------|---------|--------|----------|
| tc10_01 | 4 | nuni | Insert *|FNAME|*, *|COMPANY|* merge tags + fallback values | Tags inserted in text |
| tc10_02 | 4 | ai | Request: "personalize greeting with first name" | AI uses merge tag syntax |
| tc10_03 | 7 | both | Preview — verify tags render as placeholders | No raw tag display |
| tc10_04 | 8 | both | Send test email → verify tags resolve | Personalized or fallback shown |

**Watch-for:**
- UB-012: No product catalog integration in AI editor — merge tags for products may fail
- AI may generate literal text instead of merge tag syntax
- Fallback values may not render in preview mode
