# Editing & Customization — TC-11 to TC-15

## TC-11: Switch Between AI and Standard Editor

**Builders:** nuni, ai | **Priority:** P0 | **Complexity:** medium | **Est:** 15 min

| step_id | Stage | Builder | Action | Expected |
|---------|-------|---------|--------|----------|
| tc11_01 | 3–4 | ai | Create email with 5+ blocks in AI Chat Editor | Email generated |
| tc11_02 | 4 | both | Attempt switch to NUNI (toggle, menu, or URL) | Content transfers or clear warning |
| tc11_03 | 4 | both | Document: content preserved, lost, or switch blocked | No silent data loss |
| tc11_04 | 4 | nuni | Reverse: start in NUNI, attempt switch to AI editor | Transition available |

**Watch-for:**
- UB-005: No toggle between AI and block editor modes exists
- UB-002: No path to template builder from campaign setup context
- Content may be silently lost when switching between builders
- Users who start in one builder may be locked in with no escape hatch

---

## TC-12: Undo/Redo Deep Test

**Builders:** nuni, ai | **Priority:** P2 | **Complexity:** medium | **Est:** 15 min

| step_id | Stage | Builder | Action | Expected |
|---------|-------|---------|--------|----------|
| tc12_01 | 3–4 | nuni | Make 5 edits: add block, edit text, change color, move, delete | Edits applied |
| tc12_02 | 4 | nuni | Undo all 5 → verify canvas returns to original | State restored |
| tc12_03 | 4 | nuni | Redo 3 → verify intermediate state correct | Partial redo accurate |
| tc12_04 | 4 | ai | Undo after AI-generated changes → document behavior | Undo scope clear |

**Watch-for:**
- SE-003: Drag-only insertion may complicate undo of block additions
- Undo may not work across block-type boundaries (text undo vs layout undo)
- AI editor may not support undo of AI-generated changes at all

---

## TC-13: Mobile Responsiveness Editing

**Builders:** nuni, ai | **Priority:** P1 | **Complexity:** medium | **Est:** 15 min

| step_id | Stage | Builder | Action | Expected |
|---------|-------|---------|--------|----------|
| tc13_01 | 3 | both | Create email with hero, 2-column, products, footer | Multi-section email built |
| tc13_02 | 7 | both | Switch to mobile preview → screenshot | Responsive rendering |
| tc13_03 | 4 | nuni | Attempt to hide a section on mobile only | Conditional visibility works |
| tc13_04 | 5 | both | Adjust font sizes for mobile, verify desktop unaffected | Independent mobile styles |

**Watch-for:**
- DA-006: No product grid layout — all products full-width, affects mobile rendering
- 2-column layouts may stack poorly on mobile without explicit responsive controls
- AI editor may not support mobile-specific editing at all

---

## TC-14: Image Management Stress Test

**Builders:** nuni, ai | **Priority:** P2 | **Complexity:** complex | **Est:** 25 min

| step_id | Stage | Builder | Action | Expected |
|---------|-------|---------|--------|----------|
| tc14_01 | 6 | nuni | Upload 10 images (100KB–5MB) via Content Studio | All uploads succeed |
| tc14_02 | 6 | nuni | Place in image, image group, and image caption blocks | Images render in blocks |
| tc14_03 | 3 | nuni | Reorder image blocks → verify associations | No image-block mismatch |
| tc14_04 | 6 | ai | Request: "add 5 product images" → evaluate sourcing | AI handles or explains |
| tc14_05 | 7 | both | Check editor performance with 10+ images loaded | No scroll lag or render delay |

**Watch-for:**
- DA-007: Image groups limited to preset layouts — can't create custom grids
- DA-001: Each image block must be dragged individually
- Content Studio navigation may pull user out of editor context
- Large images may cause editor performance degradation

---

## TC-15: Dynamic Content / Conditional Blocks

**Builders:** nuni, ai | **Priority:** P1 | **Complexity:** complex | **Est:** 20 min

| step_id | Stage | Builder | Action | Expected |
|---------|-------|---------|--------|----------|
| tc15_01 | 9 | both | Create or select two audience segments (VIP, new) | Segments available |
| tc15_02 | 3 | nuni | Add dynamic content block → configure conditions | Conditions set |
| tc15_03 | 7 | nuni | Preview per segment → verify correct content | Segment-specific render |
| tc15_04 | 4 | ai | Request: "show different CTA for VIP vs new" | AI understands or fails |

**Watch-for:**
- DA-002: Product blocks require connected store — conditional product blocks doubly constrained
- Dynamic content configuration may be hidden or unintuitive in NUNI
- AI may not understand conditional content concept — may generate two separate emails
