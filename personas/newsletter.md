# Persona: Multi-Section Newsletter

**Template name:** `AutoBuilder_Newsletter_Monthly`
**Archetype:** Estate / heritage organization (based on BigQuery top 1% — Revesby Estate)
**Objective:** Monthly newsletter with editorial content, event listings, video embeds, and community news

## BigQuery evidence

- Source: top 1% non-e-commerce campaigns by block diversity (3.4M campaigns analyzed)
- Reference: 98 total blocks, 9 different block types (highest diversity), 42.7% open rate, 8.8% click rate
- Block composition: 18 text, 18 button, 10 image, 23 divider, 12 boxed text, 5 video, 4 image caption, 2 image card, 8 image group, 1 social follow, 1 footer

## Target layout

1. Branded header with organization crest/logo
2. Hero landscape photograph
3. Date bar ("May 2026")
4. Editorial letter from manager/director (long-form text)
5. Section navigation (4 boxed text sections: Natural Environment, Community Events, Heritage News, Enterprise News)
6. Nature/seasonal feature article with images
7. Community events listing with buttons
8. Heritage news with event booking CTA
9. Enterprise/farming updates with video embeds (5 videos)
10. Holiday cottage announcement with video
11. Commercial activities — image card grid (2 image cards)
12. Google review CTA
13. Footer with social links and unsubscribe

## Playbook steps

| step_id | Stage | Builder | Action | Expected |
|---------|-------|---------|--------|----------|
| news_00_entry | 1 | both | Navigate to email creation | Builder accessible |
| news_01_template | 2 | nuni | Create from scratch | Blank template |
| news_01_prompt | 2 | ai | Describe newsletter with editorial sections, videos, events | AI strategy created |
| news_02_header | 3 | nuni | Add Image for logo/crest + Image for hero landscape | Header section |
| news_03_date_bar | 3 | nuni | Add Heading with month/year | Date visible |
| news_04_editorial | 4 | nuni | Add Paragraph block with multi-paragraph editorial letter | Long text editable |
| news_05_boxed_nav | 3 | nuni | Add 4 Boxed Text blocks for section navigation | Section cards visible |
| news_06_nature | 3 | nuni | Add Image + Paragraph for nature article | Article section |
| news_07_events | 3 | nuni | Add text + buttons for community events | Event listings |
| news_08_heritage | 3 | nuni | Add text + button for heritage news + booking | CTA configured |
| news_09_video | 6 | nuni | Add 5 Video blocks with external URLs | Videos embedded |
| news_09_video_ai | 6 | ai | Ask AI to add video sections | Videos in draft or error |
| news_10_cottage | 3 | nuni | Add Image Caption block for cottage | Caption with image |
| news_11_image_cards | 3 | nuni | Add 2 Image Card blocks for commercial activities | Cards display |
| news_12_image_groups | 3 | nuni | Add 8 Image Group blocks | Grid layouts |
| news_13_review_cta | 3 | nuni | Add Button for Google review | CTA configured |
| news_14_footer | 3 | nuni | Add Social + Footer blocks | Footer complete |
| news_15_styles | 5 | both | Apply brand styles | Consistent look |
| news_16_preview | 7 | both | Preview desktop/mobile | Renders correctly |
| news_17_save | 10 | both | Save as draft | Draft saved |

## Content stubs

- **Subject:** Revesby Estate Newsletter May 2026
- **Preview text:** Farming updates, holiday cottage launch, community events, and wild garlic season
- **Editorial opening:** "Dear friends of Revesby, May has brought with it a great deal of activity and excitement here at the Estate."
- **Sections:** Natural Environment News, Community Events, Heritage News, Enterprise News
- **CTA:** "For more information please visit our website."

## Watch-for

- Boxed Text blocks hidden behind "Show more" in NUNI
- Video blocks require external URL (no native upload)
- Image Card blocks may be limited in layout options
- 8 image groups require understanding of preset layouts
- 98 blocks is extremely tedious via drag-and-drop
- AI unlikely to generate boxed text or image card blocks
- Newsletter editorial tone may confuse AI into generating marketing copy
