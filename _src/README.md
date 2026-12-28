# Site source

`build.py` holds the mowing, weed control, city and price pages, and the shared pieces. `more.py` holds every other page: trimming, mulch, beds, leaves, fire ants, grubs, lights, about, contact, careers, privacy and the draft terms. **This repository is public.** Business notes, margins and anything from Homeworks stay out of it. `price.js` holds the prices. One flat price per lawn size, no slider; over 12,000 sq ft is a custom quote.

- `python3 _src/build.py` rebuilds the pages in the site folders. They are in preview mode: `noindex`, and the quote form sends nothing.
- `python3 _src/build.py --one DIR` builds the whole preview as one clickable page.

**Do not deploy yet.** Before it goes live:

1. Connect `submit()` in `site.js`. Every form ends there with one `lead` object: which form, which page, what they typed, and where they first came from (campaign, click ids, landing page, referrer, ported from PR 15). Today it only keeps the last one in `window.OdysseyLastLead`.
2. Approve the terms, then take out the yellow draft bar. Approve the two lines marked New on the privacy page, set its date, and take out the marks.
3. Remove the `noindex` line and the yellow preview bar, and put the Google Analytics tag back (G-1PZ1QWVX6S).
4. `olive-branch-quote/` is untouched and still says $50 a cut. Redirect it to `/olive-branch-ms/`.

PR 15 also has a Microsoft Clarity script with a placeholder ID. It was left out because it needs a new account.

Rules built in: weed control, fire ant and grub services never appear on the Germantown or Collierville pages, or in a quote for a Tennessee address. The build also stops on wording the owner has ruled out (see `BAN` in `build.py`), or if a Tennessee town shows up on the lights, fire ant or grub page.
