# CitiTurf vs Odyssey: UI/UX analysis and chunked redesign plan

Prepared Sat Dec 12, 2026 (CT) by Kilvin. Read-only research. Nothing was edited, committed, opened as a PR or deployed.

**What I looked at**
- CitiTurf live HTML and CSS: cititurf.com home, /lawn-mowing/, /estimate/, /about/, /contact/, /promise/, /service-areas/, /review-google/, the FAQ page (it lives at /blog/), plus the mulch, fertilization, weed control, fire ant and trimming pages. Saved copies are in /workspace/cititurf-redesign-plan/ct/.
- Odyssey live site, branch live of mawx21-blip/odyssey-website, commit c660de3 (Dec 12, 11:55 AM CT). The live homepage size (107,424 bytes) matches the repo file. Scratch clone is in /workspace/cititurf-redesign-plan/od/.
- Photo assets: /workspace/brand/photos/ (website, GBP, Drive) and the repo.

**Limits.** The box has no browser, so I read markup and CSS but did not see rendered screenshots. Exact pixel layouts (for example whether the form fields sit in one column or two on desktop) are from CSS, not from sight. A quick visual pass in a real browser is worth doing before we build.

---

## 1. CitiTurf (cititurf.com): what they actually do

It is a WordPress site (Hello Elementor theme plus a custom "CitiTurf speed" plugin), so it is not a design we can copy file for file. We copy the patterns, not the code or images.

### Header
- One sticky header on a cream background. Three-column grid: logo on the left (about 280px), the menu in the middle, a big phone block on the right (about 310px). About 128px tall on desktop.
- The phone block is the standout: a small tagline line ("LAWN · TREE · PEST · SPRINKLERS"), the number in large type (about 1.7 to 2.35rem, green, with a phone icon), and a small "CALL" label. Plus a solid "Get My Estimate" button in the menu.
- Menu: Services (a mega-menu with 6 icon groups, each with sub-links), Areas (13 cities), About (About, Careers, Our Promise, Reviews, FAQs), Contact (Contact Us, Customer Login).
- On mobile the menu collapses into a hamburger. The phone block is hidden, and a fixed bottom bar appears with two buttons, "Get an Estimate" and the phone number. It slides in after you scroll, and has a yellow top border.

### Quote form
- Home hero and every service page: a card on the right of the hero. Heading "Get My Exact Estimate" (service pages: "Wondering what it costs? Fast, Easy Estimate"), one-line subhead "We measure your property by satellite. No home visit needed."
- Fields, in order: First Name, Last Name, Email (optional), Cell Number, Address, Zip, Service Details/Notes (required, free text), then one checkbox "No Spam. I agree to receive text messages about my estimate" with a Privacy Policy link, then a button "Get My Estimate". One step, no dropdowns, no service picker. Each field has a 0/100 style character counter under it.
- Also a stand-alone /estimate/ page that is just an H1 ("Get a Fast Quote"), the same form, and "Prefer to text? Message us directly at 972-516-0001". No hero image on that page.
- What makes it feel simple: one short step, plain labels, no service dropdown to decide on, an optional email, a visible promise ("no home visit"), and the form sits right beside the headline so nobody scrolls for it.

### Call and Text boxes (mowing page hero, and the home hero)
- Mowing page: inside the hero, directly under the headline and intro line, two equal side-by-side action buttons (flex row, 12px gap, wrap on small screens), each at least 56px tall, 8px corners, bold 1rem text:
  - Primary (solid yellow #ffc928, dark green text): "Call - We'll Answer! →" which is a tel: link.
  - Secondary (transparent with a white 2px border, white text): "Text Us for an Estimate →" which is an sms: link.
- Home hero: the same pair but with the number printed in the button. "972-516-0001 → We'll Answer" and "Text 972-516-0001 → We'll Respond". Right below sits a "4.8 ★★★★★ 1,480+ Google Reviews" line and an "Areas We Serve" list.
- The pair sits above the form, so a visitor can act without reading anything else. Phones show a small caption under the number line ("We'll Answer" / "We'll Respond"), which sets the expectation.

### Typography
- One family: **Manrope** (variable font, self-hosted woff2, preloaded in the head), used for headings, body, nav and buttons. A self-hosted Poppins Bold file is declared, but it appears only in a few places.
- Body 17px, line height 1.55. h1 about clamp(2.5rem, 4.2vw, 4.25rem) at weight 850 on service pages, 2.55rem on mobile. h2 clamp(2rem, 3.4vw, 3.35rem). h3 clamp(1.5rem, 2.3vw, 2rem) at weight 700. No italics or script accents in headlines.
- Palette: green #487650, dark green #173d2b, yellow #ffc928, cream #faf9eb. Cards have a 22px radius.

### Page templates and hero use
- Home and every service page: full hero with a photo banner and the quote card.
- Service banners are service specific: mowing uses banner-happy-lawn-mowing, fire ants uses banner-fire-ants, mulch uses a gloved pro with a bag of mulch, weed control uses spraying, trimming uses creatively trimmed hedges, fertilization uses fertilization-treatment. Only the Christmas lights page differs.
- Utility pages have **no hero image**: the FAQ page (/blog/) starts directly with the H1 and the questions; /estimate/ is H1 plus form; /promise/, /contact/ (H1 plus two big "Call Us" and "We'll Call You" blocks) are compact. About, Service Areas and Reviews keep a lighter banner with a call and estimate button.
- Service page order, top to bottom: hero (call/text/form), stats row, "At a glance" quick answers, a how-it-works block with a video thumbnail, alternating image and text blocks, what's included, why choose us, pair with these services, schedule, areas, FAQ accordion, blog posts, reviews, a final Call Us section.

### Imagery
- A mascot named Chester appears throughout. The mowing page uses 7 different Chester illustrations (push mower, cowboy, edging, weed eating, leaf blowing, thumbs up, phone), and the mulch and trimming pages use 7 to 8. Weed control uses 4, fertilization and fire ants use 2 each.
- Real photos: one service banner per page, plus 3 to 4 alternating split photos (team, trust, guarantee) and blog thumbnails.
- Roughly 10 to 14 content images per service page, not counting review avatars.

---

## 2. Odyssey (odysseylawncarellc.com): what the live site does today

### Page inventory (20 HTML files in the repo)
18 live pages plus the 404 page, plus one leftover: new-home/index.html is an old homepage copy that now 301-redirects on the live site (it is not in the sitemap and still loads Google Fonts). Remove it from the repo when convenient.

Every page is a self-contained HTML file with 30 to 50 KB of inline CSS, and about 13 KB of that is the same override block repeated in every file. There is no shared stylesheet and no build step. Any site-wide design change means editing about 19 files (18 live pages plus the stale new-home copy), so we need a scripted sweep, not hand edits.

| # | Page | Current hero | Recommendation |
|---|------|--------------|----------------|
| 1 | / | Full hero, truck photo, form in hero, "Text us for a quote" button | **Keep.** Add Call and Text boxes. Hero photo stays (truck) or becomes a crew action shot. |
| 2 | /lawn-mowing/ | Full hero, same truck photo, form in hero | **Keep and swap** to the crew-on-mower photo (gbp-2024-06-25-a), after a quality check. |
| 3 | /mulch-installation/ | Full hero, truck photo | **Keep and swap.** Photos exist (fresh mulch beds, GBP 2022-08-17 and 2024-06-25). |
| 4 | /flowerbed-maintenance/ | Full hero, truck photo | **Keep and swap.** Usable bed photos exist (GBP 2022-08-17-b, 2023-04-25-a). |
| 5 | /bush-trimming-removal/ | Full hero, truck photo | **Keep and swap**, but no good trimming-in-action photo exists. Needs a new shoot. Until then keep the truck photo. |
| 6 | /fertilization-weed-control/ | Full hero, truck photo | **Keep and swap.** A striped-lawn photo (GBP cover, 2026-04-01) works for now. Spraying-in-action photo is missing. |
| 7 | /fire-ant-treatment/ | Full hero, truck photo | **Keep and swap**, photo missing (mound close-up or tech treating). Needs a new shoot. |
| 8 | /grub-treatment/ | Full hero, truck photo | **Keep and swap**, photo missing. Needs a new shoot. |
| 9 | /leaf-cleanup/ | Full hero, truck photo | **Keep and swap**, photo missing (leaf blowing). Needs a new shoot in the fall. |
| 10 | /christmas-lights/ | Full hero, already has its own Christmas photo set | **Keep as is.** Already service specific, with an AVIF hero, mobile crops, 5 gallery photos and a feature photo. |
| 11 | /southaven-ms/ | Full hero, truck photo | **Keep.** Optional: swap to a Southaven job photo later. |
| 12 | /olive-branch-ms/ | Full hero, truck photo | **Keep.** Optional: swap to an Olive Branch job photo. |
| 13 | /about-us/ | Full hero, truck photo, form in hero | **Keep and swap** to the Michael-with-truck or crew photo. This is a page where the people matter. Drop the hero form and use buttons plus a form lower down. |
| 14 | /faq/ | Full hero, truck photo, and the quote form in the hero | **Trim to a compact header, no image.** Move the estimate form to the "Still have questions" block at the bottom plus the sticky mobile bar. |
| 15 | /contact-us/ | Full hero, truck photo, form in hero | **Trim to a compact header, no image.** Make it look like CitiTurf's /estimate/: H1, the form, and big Call and Text boxes. |
| 16 | /careers/ | Full hero, truck photo | **Trim to a compact header.** It is a hiring page, not a sales page. The Apply form already sits lower down. |
| 17 | /privacy/ | Already compact (no image) | **No change.** |
| 18 | /olive-branch-quote/ | Ad landing page, noindex, hero form | **Leave the layout alone.** It is a conversion page for Google Ads. It gets the font change only. |
| - | /404.html | No hero | No change. |
| - | /new-home/ | Stale copy, redirected | Delete from the repo. |

Total: 13 pages keep a hero (10 service and city pages swap or stay, plus home, about, Christmas), 3 go compact (FAQ, contact, careers), 2 are already compact or special (privacy, ad page).

Note: the hero on 15 pages also carries the quote form, so "trim the hero" on FAQ, contact and careers means moving the form, not just removing a photo. That is the part to do carefully.

### Typography today
- Headings: **Fraunces** (a serif), weight 500, tracking -0.02em, on all h1 to h4. Body and UI: **Inter**. Both are self-hosted woff2 (Fraunces 67 KB, Inter 48 KB). A script loads both fonts only after the window load event.
- Where the italic and cursive look comes from:
  - Home: `.hero h1 em` is the italic peach "made easy." in the H1. `.final-cta h2` is the whole closing headline in italic ("If you were happy with your current lawn service..."). `.about-signature` is the italic Fraunces "Michael" signature. `.promise-footer` is italic, and the promise paragraph has an italic "still".
  - Every service and city page: `.page-hero h1 em` is the second line of the H1 in terracotta italic (for example "you can set your calendar by.", "done right.", "without the ladder."). Service pages also have `.quote-left h2 em` italic in the quote section heading.
  - FAQ: `.page-hero h1 em` ("before you call.") and `.still-have h2 em`. Contact: "off your plate." About: 8 italic phrases in body headings ("you've ever worked with.", "every week.", "not a phone tree.", etc.).
  - Roughly 1 to 8 italic phrases per page. The em tag is used in 17 of the 20 HTML files (all except careers, privacy and 404).
- Fraunces also sets the trust numbers (.trust-value) and the owner caption.

### Header today
- Already sticky, cream background, logo left (84px tall), dropdown menus (Services with 9 links, Service Areas, About), a "Get Estimate" button, and a phone link ("Call our local team (662) 733-0133"). On phones there is a fixed bottom bar with "Text Us" and "Call".
- Gap versus CitiTurf: our phone number is small text, not a feature. The CTA button is the same weight as the nav links, and there is no phone icon or "Call / Text" label. CitiTurf's header reads as "call us" first, then the menu.
- The logo in the header is the older horizontal wordmark. The official new stacked lime logo (Nov 14) is not on the site yet. Any header redesign should use it.

### Quote form today (Formspree mbdqkonp)
- Endpoint https://formspree.io/f/mbdqkonp, POST, honeypot field _gotcha, a hidden "page" field.
- Fields (same on 15 pages): first_name, last_name, phone (required, US phone pattern), email (required), address (required), service (required dropdown of 11 options), notes (optional, collapsed under "Add notes (optional)"). Button "Get My Estimate" (the mowing page says "Get My Mowing Price" and shows a mowing-specific dropdown).
- Heading: "Get your free estimate. Usually within 2 business hours."
- Differences: careers has its own job application form (different fields), and the ad page /olive-branch-quote/ adds UTM and gclid fields.
- Where it appears: in the hero, right column on desktop, on 15 pages (home, the 9 service pages including Christmas lights, the 2 city pages, About, FAQ, Contact). Privacy and 404 have none; careers has its own job application form. A recent change shows the service intro before the form on mobile.
- Reality check: our form is already close to CitiTurf's in length (6 inputs versus their 6 plus a required notes box). What differs is feel: they have no dropdown, optional email, a consent line, and a one-line promise under the heading. The easy wins are making email optional, dropping the required dropdown on non-mowing pages (or defaulting it from the page), and adding the text-message consent line.

### Photos on hand
- **In the repo (live):** hero-image (truck, sizes 768, 1200, 1600, WebP and AVIF), michael-image (Michael with truck, 480, 800, 1200), og-share.jpg, header-logo, and the christmas-lights folder (hero set, 5 gallery photos, a feature photo, share image).
- **Not on the site yet, from GBP (14 saved):** crew member on a Scag zero-turn mower (2024-06-25-a), fresh mulch beds (2022-08-17-a, 2024-06-25-b), planted brick-front bed (2022-08-17-b), striped lawns and yard shots (2023-03-20, 2026-04-01, cover), Michael with truck and child (2026-04-01-b; the same kind of photo is already live as michael-image on the home page). A 2023-05 square image looks like stock boxwoods; do not use it.
- **Google Drive (/workspace/brand/photos/drive, 44 job photos):** mostly before and after yard conditions (edges, sidewalks, weeds in cracks, fence lines, lawn shots) and two truck photos (IMG_7009, IMG_7034). Good for proof and gallery use, not for hero banners. No clean photo of a tech working.
- **No mascot exists** for Odyssey today. The only characters in the brand notes are competitors' (Augusta uses a dog mascot).
- Coverage: real photos exist for mowing (1), mulch, flowerbeds, lawn results, Christmas lights and the truck. **Missing entirely:** bush trimming, fertilization or spraying, fire ant treatment, grub treatment, leaf cleanup, edging, blowing.

---

## 3. Side by side

| Area | CitiTurf | Odyssey today | Gap and move |
|------|----------|---------------|--------------|
| Header | Sticky; huge phone number with icon and "CALL" label; icon mega-menu; yellow-bordered mobile bottom bar | Sticky; small phone link; plain dropdowns; Text/Call mobile bar already exists | Make the phone and "Get estimate" the focus; keep our dropdowns. Add Call/Text labeling. |
| Quote form | One step, no dropdown, optional email, consent checkbox, promise line | One step, 6 required inputs including a service dropdown, email required, notes collapsed | Make email optional, default the service from the page, add consent line and a one-line promise. Keep field names. |
| Call/Text boxes | Two equal buttons under the headline, number printed in the button, "We'll answer / We'll respond" caption | One "Text us for a quote" button plus "See mowing details"; call link only in the header and mobile bar | Add the pair to the home hero (and later every service hero). |
| Typography | Manrope everywhere, weight 700 to 850, no italics | Fraunces serif headlines plus italic terracotta accent words; Inter body | Move headings to a plain sans. Remove italic accents. |
| Page templates | Hero on home and services; compact for FAQ, estimate, promise, contact | Same hero on all 15 form pages including FAQ, contact and careers | Three templates: full hero, compact header, special (ad page). |
| Hero images | Service-specific banner per page | One truck photo reused on 15 pages | Swap per page as photos arrive; use the crew, mulch and lawn photos we already have first. |
| Imagery | 10 to 14 images per service page, 7 to 8 mascot poses | 1 to 2 images on most service pages, none inline | Add 3 to 5 real photos per service page over time. Mascot is a Michael decision. |

---

## 4. Chunked build plan

Constraints held in every chunk: static HTML on Bluehost (live branch), every existing URL unchanged (no renames, no redirects needed), Southaven and Olive Branch only, "starting at $50 per cut" and flat per-visit prices only (never an hourly figure), self-hosted fonts and responsive WebP or AVIF images with explicit width and height, Formspree endpoint and field names kept so the form emails and downstream automations don't break. Each chunk is its own PR, previewed for Michael before merge. Merging to live deploys in about 5 minutes, and that always needs Michael's separate yes.

Suggested approach for all chunks: a small repo script that applies the change to all pages the same way, so the files stay consistent.

### Chunk 1: Simple type (no new assets)
- Switch h1 to h4 from Fraunces to Inter (weights 700 and 800, tighter sizes), drop the Fraunces font file and its preload and loader code, and remove the italic styling from every em accent (keep the words, lose the slant and the terracotta color). Also un-italicize the final CTA, the owner signature and the promise footer.
- Pages: all 18 live pages, with /olive-branch-quote/ getting only the font change. No copy changes.
- Gain: simpler, easier to read, one less 67 KB font, faster first paint. Risk: low (CSS only). Option if Michael wants a bit of personality: Poppins Bold for headlines, which matches the logo wordmark, at the cost of one more font file.
- Verify: Lighthouse before and after on home and mowing; check the 3 mobile widths.

### Chunk 2: Home hero Call and Text boxes, plus header phone
- Replace the home hero buttons with two equal boxes: "Call (662) 733-0133 - we'll answer" (tel:) and "Text (662) 733-0133 - we'll reply" (sms: with the existing prefilled message). Keep "Mowing from $50 per cut" and the reviews line. Stack on phones. 
- Make the header phone number larger with a phone icon and a "Call or text" label, and give "Get Estimate" a stronger button style. Keep our dropdown menu. Mobile bottom bar stays.
- Pages: home first; header change applies to all pages through the same script.
- Risk: low. The page has a script that handles the call and text links; I will keep that behavior and check click tracking before shipping.

### Chunk 3: Simpler form (all pages)
- Email optional. Service dropdown pre-set from the page (mowing page keeps its mowing choices; other pages default to their service; home and contact keep the full list). Add the line "I agree to receive text messages about my estimate" with a privacy link (our privacy page already has a Text messages section). Add a one-line promise under the heading such as "Firm price, usually within 2 business hours."
- Keep notes collapsed (or visible, Michael's call). Keep Formspree mbdqkonp and every field name. Test with a real submission to Formspree before merge.
- Risk: medium. Anything that reads the email field (Homeworks lead import, replies) must be checked. If email is optional, whoever processes the lead must not require it.

### Chunk 4: Page templates (compact vs hero)
- Create a compact header (title and short line, no photo) and use it on FAQ, contact and careers. FAQ gets its estimate form moved to a "Still have questions?" block at the bottom. Contact becomes H1, the form, and the Call and Text boxes. Careers keeps its Apply form.
- Remove the hero form from About (use the Call and Text buttons plus a form lower down). Delete /new-home/ from the repo.
- Gain: FAQ and contact load faster and feel like utility pages. The hero image stops repeating on every page.
- Risk: medium. SEO: no URL changes, headings and copy stay. Mobile form ordering (service before form) needs a retest.

### Chunk 5: Service-specific heroes from photos we already have
- Optimize and add responsive WebP and AVIF versions of: crew on mower (mowing), mulch beds (mulch), flowerbeds (flowerbed), striped lawn (fertilization and weed control), Michael with truck (about). Add distinct alt text. Keep the truck photo as the fallback for pages with no photo yet.
- Each new hero is about 80 to 140 KB for desktop and under 60 KB on mobile (same targets as today's 768 and 1200 versions). LCP preload for each page's own image.
- Michael approves each photo before it ships (customer homes and faces, and the photo with his child, need his call).

### Chunk 6: More photos per page (photo-dependent, runs over several weeks)
- Per service page: add 3 to 5 real photos (a tech at work, a close-up, a result, a before and after). Needs a shot list for the crew: edging, blowing, hedge trimming, spraying, fire ant mounds, grub damage, leaf pickup, mulching, one per service. Aim for a photo day in spring.
- Optional: a mascot or illustration set if Michael wants one (design decision plus cost, see questions).
- Optional follow-on: a "How our mowing works" block with alternating photo and text rows like CitiTurf's, once photos exist.

**Suggested order:** 1 (type, quick win), 2 (call and text), 3 (form), 4 (templates), 5 (heroes with existing photos), 6 (new photos, ongoing). Chunks 1 and 2 can ship in the same week. Chunk 6 starts with the shot list now, so photos are ready when we get to it.

---

## 5. Questions for Michael
1. **Mascot or real photos?** CitiTurf's look comes from a mascot, Chester. We have none. Do you want a custom Odyssey mascot (an outside cost, and a few weeks), or real photos of your crew only? I'd go with real photos.
2. **Which number goes on the Call and Text boxes?** The site uses (662) 733-0133 for both call and text today. OK to keep that for both?
3. **What did you like most about their header?** The big phone number, the yellow estimate button, or the icon menu? That tells me how far to take Chunk 2.
4. **Form: OK to make email optional** and add the "agree to receive texts" line? Anything else you want cut (last name, the service dropdown)? Does anything downstream need an email on every lead?
5. **Photos:** Can you or the crew shoot a few service photos (hedge trimming, spraying or fertilizing, fire ant mounds, edging, leaf blowing)? Any customer homes or faces you don't want shown? And are you OK with photos that include your child (one is already on the home page)?
6. **Which chunk first?** I'd start with Chunks 1 and 2 together.

---

## 6. Other things I noticed
- /new-home/ is a leftover file in the repo; the live site redirects it. Safe to delete.
- Fonts load only after the page load event, which can cause a visible font swap. Chunk 1 removes the second font, which reduces that.
- Do not copy CitiTurf's images, mascot or text. We copy layout ideas only.
- No hourly rates show anywhere in the plan.
