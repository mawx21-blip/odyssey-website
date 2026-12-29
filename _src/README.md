# Site source

`build.py` holds the mowing, weed control, city and price pages, and the shared pieces. `more.py` holds every other page: trimming, mulch, beds, leaves, fire ants, grubs, lights, about, contact, careers, privacy and the draft terms. **This repository is public.** Business notes, margins and customer details stay out of it. `price.js` holds the prices. One flat price per lawn size, no slider; over 12,000 sq ft is a custom quote.

- `python3 _src/build.py` rebuilds the pages in the site folders. With nothing else set they are in preview mode: `noindex`, and the forms send nothing.
- `ODYSSEY_API=https://address-of-the-bookings-program python3 _src/build.py` builds the same pages with the forms connected.
- `python3 _src/build.py --one DIR` builds the whole preview as one clickable page. It never sends anything, whatever is set.
- `python3 _src/build.py --test FILE` writes the real quote form on one page, for the bookings program to serve in test mode.

The address box lists real addresses as people type (`GET /houses/N` on the bookings program, public records only) and locks the one they pick. Anything outside the four cities is turned away. The program then sizes the lawn (`POST /lawn`), and the price shows at once with both services picked. There is no size to choose: a lawn it cannot size, or one over 12,000 sq ft, becomes a custom quote. The preview shows an example size.

How the forms send: every form ends in `submit()` in `site.js`. The lead goes to the bookings program. Anything a person has to answer also goes out by email through Formspree, like the old site, and so does any lead the program could not take. Booking shows Stripe's card box on the page, so the card number never touches the site. If the box cannot open, the button goes to Stripe's own card page, which comes back to `/get-price/?booked=...` (so do a few banks that ask for approval); `site.js` takes that out of the address before anything else reads it, so keep the analytics tag after it.

If a price changes, change it here and in the bookings program together. If they differ, it refuses the booking and the visitor is asked to call.

**Do not deploy yet.** Before it goes live:

1. Turn the bookings program on, do one test booking, and build with `ODYSSEY_API` set.
2. Approve the terms, take out the yellow draft bar, and set `TERMS` in `build.py` to the approved date. Approve the three lines marked New on the privacy page, set its date, and take out the marks.
3. Remove the `noindex` line and the yellow preview bar, and put the Google Analytics tag back (G-1PZ1QWVX6S).
4. `olive-branch-quote/` is untouched and still says $50 a cut. Redirect it to `/olive-branch-ms/`.

PR 15 also has a Microsoft Clarity script with a placeholder ID. It was left out because it needs a new account.

Rules built in: weed control, fire ant and grub services never appear on the Germantown or Collierville pages, or in a quote for a Tennessee address. The build also stops on wording the owner has ruled out (see `BAN` in `build.py`), or if a Tennessee town shows up on the lights, fire ant or grub page.
