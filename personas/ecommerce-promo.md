# Persona: E-commerce Product Promotion

**Template name:** `AutoBuilder_Ecomm_ProductPromo`
**Archetype:** Home furnishings / decor online store (based on BigQuery top 1% — Kate Co Home & Design Studio)
**Objective:** Weekly product showcase email with hero image, product blocks, promo sections, and multiple CTAs

## BigQuery evidence

- Source: top 1% e-commerce campaigns by block complexity (920K campaigns analyzed)
- Reference: 105 total blocks, 41% open rate, 4.1% click rate, $21K+ attributed revenue
- Block composition: 25 text, 22 button, 21 product, 24 divider, 6 image caption, 6 image group, 4 image, 2 social follow, 1 footer, 1 code

## Target layout

1. Social icons header (YouTube, Facebook, WhatsApp, Instagram)
2. Logo image
3. Tagline text ("Supporting Canadian Made")
4. Hero image (lifestyle/product photography)
5. Product list (5 items with names, descriptions, prices)
6. CTA button ("This Week's Bedscape")
7. Personal message from owner (text block)
8. Store hours and info
9. Customer survey CTA button
10. Newsletter promo section (10% off towels)
11. Two CTA buttons ("Shop Our Towels Now", "Newsletter Sign-Up")
12. Promotional banner (50% off area rugs)
13. Product image + CTA ("Shop Our Cosmos Area Rug Collection")
14. 6 product blocks (furniture with images, names, prices, "Shop Now" buttons)
15. Gift certificates section
16. Blog links (4 buttons: Picking Furniture, Selecting Towels, etc.)
17. Fabric customization section (image caption block)
18. Catalogue links (5 buttons)
19. Customer survey CTA
20. Design services section
21. Loyalty/Referral program
22. Final CTA ("Visit Our Website")
23. Social icons footer
24. Copyright + unsubscribe

## Playbook steps

| step_id | Stage | Builder | Action | Expected |
|---------|-------|---------|--------|----------|
| ecom_00_entry | 1 | both | Navigate to email creation entry point | Clear path to builder |
| ecom_01_template | 2 | nuni | Select "Create from scratch" or e-commerce template | New blank template or relevant starting point |
| ecom_01_prompt | 2 | ai | Enter detailed prompt describing the Kate Co email | AI creates relevant strategy |
| ecom_02_social | 3 | nuni | Drag Social block to header area | Social icons added |
| ecom_02_social_ai | 3 | ai | Ask AI to include social icons | Social section in draft |
| ecom_03_logo | 3 | nuni | Drag Image block, upload/select logo | Logo placed in header |
| ecom_04_heading | 3 | nuni | Drag Heading block, type tagline | Heading inserted |
| ecom_05_hero | 6 | nuni | Drag Image block for hero, upload image | Hero image placed |
| ecom_06_products_list | 4 | nuni | Add text block with bulleted product list and prices | Product list visible |
| ecom_07_cta1 | 3 | nuni | Drag Button block, configure "This Week's Bedscape" | Button with link |
| ecom_08_personal_msg | 4 | nuni | Add Paragraph block with personal message from owner | Text editable |
| ecom_09_survey_cta | 3 | nuni | Add Button "Customer Survey" | Button configured |
| ecom_10_promo | 4 | nuni | Add text blocks for 10% off promo | Promo copy visible |
| ecom_11_product_blocks | 3 | nuni | Drag 6 Product blocks with images/prices/Shop Now | Products display with data |
| ecom_11_product_ai | 3 | ai | Ask AI to add 6 product blocks | Products generated or error |
| ecom_12_blog_links | 3 | nuni | Add 4 Button blocks for blog posts | Buttons configured |
| ecom_13_catalogue | 3 | nuni | Add buttons for catalogues | Links configured |
| ecom_14_loyalty | 4 | nuni | Add loyalty program text + CTA | Section complete |
| ecom_15_footer | 3 | nuni | Add Social block + Footer block | Footer with unsubscribe |
| ecom_16_styles | 5 | both | Apply brand colors, fonts | Consistent styling |
| ecom_17_preview | 7 | both | Preview desktop and mobile | Renders correctly |
| ecom_18_test_send | 8 | both | Send test email to MC_TEST_EMAIL | Email delivered |
| ecom_19_save | 10 | both | Save as draft, do NOT send | Draft saved |

## Content stubs

- **Subject:** Counter Intelligence! Fresh Ideas For The Heart Of The Home
- **Preview text:** Spring Refresh continues — new arrivals, area rug sale, and this week's bedscape
- **Hero heading:** Welcome To The Weekly
- **Personal message:** "Thank you for being part of our community. We have loved sharing beautiful home design inspiration with you each week."
- **Promo:** "As a thank you, enjoy 10% OFF regular-priced towels this month."
- **Product names:** Round Coffee Table ($399), Madam Counter Stool ($550), Oakley Swivel Stool ($725), Jace Counter Stools ($359), Egyptian Cotton Towels ($15)

## Watch-for

- Product blocks require connected e-commerce store
- No product grid layout (each product is full-width)
- 105 blocks requires extensive drag-and-drop in NUNI
- AI may generate far fewer blocks than requested
- AI may load wrong template content (UB-001 regression)
- Image upload may require Content Studio navigation
- No bulk block insertion or duplication shortcut
