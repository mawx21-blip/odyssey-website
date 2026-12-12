# Odyssey Lawn Care Website Redesign — Chunks 1 & 2 Brief (for Gemini)

**Repository:** `mawx21-blip/odyssey-website`
**Base branch:** `live` (IMPORTANT: do NOT merge directly into `live` — merging to `live` auto-deploys to Bluehost within 5 minutes. Work on a feature branch such as `redesign-chunks-1-2` and open a PR targeting `live` for review.)

Full UI/UX comparison and 6-chunk roadmap are in `docs/redesign-plan/analysis-and-plan.md`.

---

## Owner Decisions (Dec 12, 2026)
- **Phone number:** `(662) 733-0133` for both Call (`tel:+16627330133`) and Text (`sms:+16627330133`).
- **Header:** Adopt the overall layout of CitiTurf's sticky header using Odyssey's brand colors, logo, and links.
- **Typography:** Drop the serif/cursive/italicized Fraunces headings; switch to clean, easy-to-read Inter everywhere with zero italics.
- **Photos:** On hold for now (do NOT swap hero photos in this PR).
- **Quote form:** Keep existing Formspree form fields unchanged in this PR (form simplification is Chunk 3, next PR).
- **Page templates (FAQ/Contact/Careers hero removal):** Separate PR (Chunk 4).

---

## Scope for This PR: Chunks 1 & 2

### Chunk 1: Clean, Simple Typography (All 18 Live Pages)
1. **Replace Fraunces with Inter:**
   - Switch all headings (`h1`–`h4`), trust numbers (`.trust-value`), and display text from `Fraunces` to self-hosted `Inter` (bold/extrabold weights `700`–`800`, clean sizing and tight tracking).
   - Remove `fonts/fraunces-latin.woff2` (and all `@font-face`, fallback, `<link rel="preload">`, and JS `FontFace` loader references to Fraunces) so pages load faster with Inter only.
2. **Remove all italic/cursive accent styling:**
   - Un-italicize every `<em>` accent phrase inside H1, H2, and quote headings across all pages (keep the wording, drop `font-style: italic` and the terracotta italic accent style).
   - Un-italicize the homepage closing headline, the "Michael" owner signature, `.promise-footer`, and the italic phrases on `/about-us/`.
3. **Ad landing page (`/olive-branch-quote/`):**
   - Apply the font/italic cleanup ONLY — do not change its layout or conversion structure.

### Chunk 2: CitiTurf-Style Header Layout + Homepage Call & Text Boxes
1. **Sticky Header Redesign (all live pages except `/olive-branch-quote/`):**
   - Adopt the overall 3-column desktop layout of CitiTurf's sticky header using Odyssey's brand palette and existing links:
     - **Left:** Odyssey logo.
     - **Center:** Clean horizontal navigation with existing dropdowns (`Services`, `Service Areas`, `About`).
     - **Right:** Prominent phone & CTA block:
       - Short service tagline above the number (e.g., `LAWN CARE · LANDSCAPING · LIGHTS`).
       - Large, high-contrast phone number `(662) 733-0133` with a phone icon and a small `CALL OR TEXT` label (`tel:+16627330133`).
       - Strong, solid `Get Estimate` button (`#quote` or quote link, matching each page's existing target).
   - **Mobile:** Keep the hamburger menu and the fixed mobile bottom bar (`Text Us` and `Call`) clean, accessible, and functional.
   - Preserve all existing click-tracking scripts and `tel:` / `sms:` event handlers.
2. **Homepage Hero Call & Text Boxes (`index.html`):**
   - Right under the homepage hero headline/intro (above or beside the hero form so visitors can act immediately without scrolling), add two equal side-by-side action boxes (stacking cleanly on mobile):
     - **Box 1 (Primary solid high-contrast):** `Call (662) 733-0133` with sub-caption `We'll Answer` (`tel:+16627330133`).
     - **Box 2 (Secondary outlined/contrasting):** `Text (662) 733-0133` with sub-caption `We'll Respond` (`sms:+16627330133`, preserving the existing prefilled SMS body behavior).
   - Keep `"Mowing from $50 per cut"` (flat per-visit starting rate) and the existing reviews / Southaven & Olive Branch trust details.

---

## Hard Constraints
- Static HTML on Bluehost (`live` branch); each page currently has inline CSS — apply changes consistently across all live pages (a small Python/Node script is great to ensure zero drift).
- **Never** rename, move, or break any existing URLs (preserve local SEO).
- **Service area:** Southaven and Olive Branch, MS only (do not add Hernando, Horn Lake, Byhalia, or Memphis/TN).
- **Pricing:** Always flat per-visit pricing (`starting at $50 per cut`); **never** display hourly rates.
- **No copying:** Do not copy any CitiTurf images, mascot, or copy — layout inspiration only.
- **Do not touch:** Formspree form fields (`mbdqkonp`), hero photos, or FAQ/Contact/Careers hero removal (those are Chunks 3 & 4).

---

## Upcoming Chunks (Reference Only — Do NOT Implement Yet)
- **Chunk 3:** CitiTurf-style simplified Formspree quote form (one step, optional email, pre-selected service per page / no dropdown friction, SMS consent checkbox + privacy link, short promise line, keeping `mbdqkonp` and existing field names).
- **Chunk 4:** Compact headers (no hero image) for `/faq/`, `/contact-us/`, and `/careers/`, move forms appropriately, and remove stale `/new-home/`.
