#!/usr/bin/env python3
"""Builds the redesigned Odyssey pages from one place.

  python3 _src/build.py            writes the pages into the site folders (preview mode: noindex, form sends nothing)
  python3 _src/build.py --one DIR  writes the whole preview as one clickable page into DIR

Prices come from _src/price.js, so the quote tool and the printed tables can never disagree.
This repository is public: business notes and numbers never go in here. The owner's preview notes load from ODYSSEY_PRIVATE.
"""
import html, json, os, re, shutil, subprocess, sys
SRC = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(SRC)
rd = lambda f: open(os.path.join(SRC, f), encoding='utf-8').read()
CSS, JS, PRICE = rd('site.css'), rd('site.js'), rd('price.js')
# The address of the bookings program. Unset means preview: the forms send nothing. TERMS changes whenever the booking terms do.
API, TERMS = os.environ.get('ODYSSEY_API', '').rstrip('/'), 'draft 2026-12-28'
assert not API or re.fullmatch(r'https://[a-z0-9.-]+', API), API
JS = JS.replace('__TERMS__', TERMS)
LIVE = 'https://odysseylawncarellc.com'
TEL, SMS, PHONE = 'tel:+16627330133', 'sms:+16627330133', '(662) 733-0133'

# One flat price per lawn size, every 4,000 sq ft, priced at the top of the size. Over 12,000 is a custom quote.
_S = json.loads(subprocess.check_output(['node', '-e', f"console.log(JSON.stringify(require({json.dumps(os.path.join(SRC,'price.js'))}).SIZES))"]))
SMALL, MED, LARGE = 'small', 'medium', 'large'
M = {k: (v['weekly'], v['biweekly'], v['fwc']) for k, v in _S.items()}
SML = [(v['name'], v['range'] + (' of grass' if k == SMALL else ''), k) for k, v in _S.items()]
def usd(c): return ('$%.2f' % (c/100)).replace('.00', '')
def off(c): return (c*9+5)//10

# ---------- shared pieces ----------
def pvbar(tn):
    return f'<div class="pv"><div class="wrap"><span><b>Private preview.</b> Nothing you type is sent, saved or charged.</span><a href="/notes/">Notes for Mike</a></div></div>'

def header(tn):
    more = '' if tn else f'''
<a href="/fertilization-weed-control/">Weed control and fertilizer<small>Southaven and Olive Branch, MS</small></a>
<a href="/bush-trimming-removal/">Bush and hedge trimming</a><a href="/mulch-installation/">Mulch installation</a>
<a href="/flowerbed-maintenance/">Flower beds</a><a href="/leaf-cleanup/">Leaf and yard cleanup</a><a href="/fire-ant-treatment/">Fire ants<small>Mississippi only</small></a><a href="/grub-treatment/">Grubs<small>Mississippi only</small></a><a href="/christmas-lights/">Christmas lights</a>'''
    serv = '<a href="/lawn-mowing/">Lawn mowing</a>' if tn else f'<details name="nav"><summary>Services</summary><div class="drop"><a href="/lawn-mowing/">Lawn mowing<small>All four cities</small></a>{more}</div></details>'
    return f'''<header class="top"><div class="wrap">
<a class="logo" href="/"><img src="/header-logo-528.webp" width="528" height="176" alt="Odyssey Lawn Care"></a>
<button class="burger" aria-label="Menu" aria-expanded="false"></button>
<nav class="menu" aria-label="Main">{serv}
<details name="nav"><summary>Areas</summary><div class="drop"><a href="/southaven-ms/">Southaven, MS</a><a href="/olive-branch-ms/">Olive Branch, MS</a><a href="/germantown-tn/">Germantown, TN</a><a href="/collierville-tn/">Collierville, TN</a></div></details>
<a href="/faq/">FAQ</a><a href="/about-us/">About</a><a href="/contact-us/">Contact</a></nav>
<a class="tel" href="{TEL}">{PHONE}</a><a class="btn go" href="/get-price/" data-price>Get my price</a></div></header>'''

def footer(tn):
    svc = '<li><a href="/lawn-mowing/">Lawn mowing</a></li>' if tn else f'''<li><a href="/lawn-mowing/">Lawn mowing</a></li><li><a href="/fertilization-weed-control/">Weed control (MS only)</a></li><li><a href="/fire-ant-treatment/">Fire ants (MS only)</a></li><li><a href="/grub-treatment/">Grubs (MS only)</a></li><li><a href="/bush-trimming-removal/">Bush trimming</a></li><li><a href="/mulch-installation/">Mulch</a></li><li><a href="/flowerbed-maintenance/">Flower beds</a></li><li><a href="/leaf-cleanup/">Leaf cleanup</a></li><li><a href="/christmas-lights/">Christmas lights</a></li>'''
    return f'''<footer><div class="wrap"><div><span class="lg"><img src="/header-logo-528.webp" width="150" height="50" alt="Odyssey Lawn Care" loading="lazy"></span><p>Southaven-based and owner-operated since 2021. Lawn mowing in Southaven, Olive Branch, Germantown and Collierville.</p></div>
<div><h3>Services</h3><ul>{svc}</ul></div>
<div><h3>Areas</h3><ul><li><a href="/southaven-ms/">Southaven, MS</a></li><li><a href="/olive-branch-ms/">Olive Branch, MS</a></li><li><a href="/germantown-tn/">Germantown, TN</a></li><li><a href="/collierville-tn/">Collierville, TN</a></li></ul></div>
<div><h3>Talk to a real person</h3><ul><li><a href="{TEL}">{PHONE}</a></li><li><a href="{SMS}">Text us</a></li><li><a href="/contact-us/">Contact</a></li><li><a href="/faq/">FAQ</a></li><li><a href="/careers/">Careers</a></li><li><a href="/privacy/">Privacy policy</a></li><li><a href="/terms/">Booking terms</a></li></ul></div>
<p class="legal">© 2026 Odyssey Lawn Care LLC. Insured.</p></div></footer>
<div class="dock"><a class="btn go" href="/get-price/" data-price>Get my price</a><a class="btn line" href="{SMS}">Text us</a></div>'''

CHIPS = '<div class="chips"><a href="/southaven-ms/">Southaven, MS</a><a href="/olive-branch-ms/">Olive Branch, MS</a><a href="/germantown-tn/">Germantown, TN</a><a href="/collierville-tn/">Collierville, TN</a></div>'
def quote(city='', service=''):
    return f'<div class="quote" data-city="{city}" data-service="{service}"><noscript><div class="q"><h2>Get your price</h2><p>Call or text {PHONE} with your address.</p></div></noscript></div>'
def hero(h1, lead, extra='', city='', service='', photo='hero-image-1200.webp', panel='', size=(1200, 900)):
    return f'''<section class="hero"><img src="/{photo}" alt="" width="{size[0]}" height="{size[1]}" fetchpriority="high"><div class="wrap"><div class="say"><h1>{h1}</h1><p>{lead}</p>{extra}</div>{panel or quote(city, service)}</div></section>'''
FROM = '<div class="from">$49 <span>per cut and up, weekly</span></div>'
def ticks(items, c=''): return f'<ul class="ticks {c}">' + ''.join(f'<li><span>{i}</span></li>' for i in items) + '</ul>'

R = {  # real Google reviews, word for word (some shortened to whole sentences), with the city on the customer's record
 'sherry': ('Sherry K.', 'Olive Branch', 'Consistent with communication - always get a text in the morning on the day of service that they will be arriving soon which prompts me to have the gates open for the backyard. Reliably shows up every week and on time.'),
 'brendan': ('Brendan S.', 'Olive Branch', 'Mike is very attentive and pays attention to detail. He’s my guy! He’s helping have the best looking yard in the neighborhood!'),
 'jeff': ('Jeff B.', 'Olive Branch', 'I have used them for both biweekly mowings and for general yard services (including tree trimmings and flower bed clean ups). They are great at communicating and do the work in a timely and professional manner.'),
 'john': ('John O.', 'Olive Branch', 'We just started with Odyssey this year. They have been very dependable.'),
 'tandrea': ('Tandrea W.', 'Olive Branch', 'To set up getting service was quick and easy. They keep me updated in a timely manner and my yard looks wonderful'),
 'erica': ('Erica M.', 'Southaven', 'I am so grateful to have a company that gives such attention to detail - AND on a weekly basis - consistently for 3 years running.'),
 'cornelia': ('Cornelia M.', 'Southaven', 'From the first customer service interaction to the crew that came out, everything was smooth and professional. The team had my yard looking absolutely perfect in just 25 minutes!'),
 'danny': ('Danny Y.', 'Southaven', 'Odyssey did a great job on my flower bed. It was a mess, they came within a few days of the estimate, and I was very happy with the work.'),
}
def reviews(keys, title, lead='4.9 stars from 116 Google reviews.'):
    f = ''.join(f'<figure><div class="stars" role="img" aria-label="5 out of 5 stars">★★★★★</div><blockquote>{R[k][2]}</blockquote><figcaption>{R[k][0]} <span>{R[k][1]}</span></figcaption></figure>' for k in keys)
    return f'<section class="band sand"><div class="wrap"><div class="head"><h2>{title}</h2><p>{lead}</p></div><div class="rev">{f}</div></div></section>'

def table(rows, bundle):
    b = '<th scope="col">Weekly, with weed control</th>' if bundle else ''
    out = ''
    for name, ex, s in rows:
        w, bi, _ = M[s]
        out += f'<tr><th scope="row">{name}<span>{ex}</span></th><td class="w">{usd(w)}</td><td>{usd(bi)}</td>' + (f'<td>{usd(off(w))}</td>' if bundle else '') + '</tr>'
    out += f'<tr><th scope="row">Bigger<span>over 12,000 sq ft</span></th><td colspan="{3 if bundle else 2}">Custom quote</td></tr>'
    return f'<div class="tbl"><table><thead><tr><th scope="col">Your lawn</th><th scope="col">Weekly</th><th scope="col">Every other week</th>{b}</tr></thead><tbody>{out}</tbody></table></div>'
def pricing(title, bundle=True, rows=SML, lead='One flat price per cut for each size. Mowing, edging, trimming and blowing off are in every one.'):
    note = 'Weed control is only offered in Southaven and Olive Branch, Mississippi. ' if bundle else ''
    return f'''<section class="band white" data-at="prices"><div class="wrap"><div class="head"><h2>{title}</h2><p>{lead}</p></div>{table(rows, bundle)}
<div class="btns" style="margin-top:22px;align-items:center"><a class="btn dark" href="/get-price/" data-price>Get my price</a><p class="fine">Count the grass only, not the house or driveway. {note}</p></div></div></section>'''

def fwctable():
    out = ''.join(f'<tr><th scope="row">{n}<span>{ex}</span></th><td class="w">{usd(M[s][2])}</td><td>{usd(off(M[s][2]))}</td></tr>' for n, ex, s in SML) + '<tr><th scope="row">Bigger<span>over 12,000 sq ft</span></th><td colspan="2">Custom quote</td></tr>'
    return f'''<section class="band white" data-at="prices"><div class="wrap"><div class="head"><h2>What weed control costs.</h2><p>Per treatment, eight a year. You pay after each one.</p></div><div class="tbl"><table><thead><tr><th scope="col">Your lawn</th><th scope="col">Per treatment</th><th scope="col">With mowing</th></tr></thead><tbody>{out}</tbody></table></div>
<div class="btns" style="margin-top:22px;align-items:center"><a class="btn dark" href="/get-price/" data-price>Get my price</a><p class="fine">Count the grass only, not the house or driveway.</p></div></div></section>'''

def faqs(items): return '<div class="faqs">' + ''.join(f'<details><summary>{q}</summary><div class="ans">{a}</div></details>' for q, a in items) + '</div>'
def faqband(title, items): return f'<section class="band"><div class="wrap"><div class="head"><h2>{title}</h2></div>{faqs(items)}<p style="margin-top:22px"><a href="/faq/">See every question</a></p></div></section>'
def end(h='Take the lawn off your list.', p='Mowing starts back up in mid-March. Get your price now and pick your spot before the routes fill.', service=''):
    return f'<section class="band end"><div class="wrap"><h2>{h}</h2><p>{p}</p><div class="btns" style="justify-content:center"><a class="btn dark" href="/get-price/" data-price="{service}">Get my price</a><a class="btn line" href="{TEL}">Call {PHONE}</a></div></div></section>'

BUNDLE = f'''<section class="band forest"><div class="wrap split"><div class="stack"><h2>Mowing plus weed control, for less.</h2>
<p class="soft">Put mowing and weed control together and take 10% off both.</p>
{ticks(['Weekly or every other week mowing, mid-March through October','Eight fertilizer and weed control treatments, timed to the season','No contract. Cancel either one, or both, anytime'])}
<div class="btns"><a class="btn go" href="/get-price/" data-price="both">Price my bundle</a></div><p class="fine soft">For homes in Southaven and Olive Branch, Mississippi.</p></div>
<div class="deal"><h3>What a medium lawn pays</h3>
<div class="r"><span>Weekly mowing</span><span><s>{usd(M[MED][0])}</s><b>{usd(off(M[MED][0]))}</b> per cut</span></div>
<div class="r"><span>Weed control, eight a year</span><span><s>{usd(M[MED][2])}</s><b>{usd(off(M[MED][2]))}</b> each</span></div>
<p class="fine">Weed control starts at $65 per treatment before the discount and goes up by lawn size.</p></div></div></section>'''

PROMISE = f'''<section class="band"><div class="wrap"><div class="head"><h2>The Odyssey Promise</h2><p>You should not have to argue with anyone about your own yard.</p></div>
<div class="prom"><div class="a"><h3>We fix it free. If it is still wrong, we pay another lawn company to do it.</h3><p>Not happy with a mow? Tell us and we are back within 24 hours to make it right at no charge. If you are still not happy after that, we pay another local company to finish the job.</p></div>
<div class="b"><h3>No contract. No minimum.</h3><p>A card on file holds your spot and is charged after each visit. Stop anytime, even after one cut. No cancellation fee.</p><h3>Need to skip a week?</h3><p>Text us at least 24 hours before your mow day.</p></div></div></div></section>'''

STEPS = '''<section class="band white"><div class="wrap"><div class="head"><h2>Three steps, then you are done with it.</h2></div><ol class="steps">
<li><h3>Get your price</h3><p>Put in your address. We size up the lawn and your price comes right up on the screen.</p></li>
<li><h3>Save a card and book</h3><p>Nothing is charged until we have mowed. We text you your mow day.</p></li>
<li><h3>Come home to a mowed lawn</h3><p>We mow, edge, trim, blow off the hard surfaces and close the gate. If rain moves your day, we text you.</p></li></ol></div></section>'''

STATS = '<div class="stats"><div><b>190+</b><span>homes served</span></div><div><b>3,200+</b><span>visits finished in 2026</span></div><div><b>4.9</b><span>stars from 116 Google reviews</span></div><div><b>5+</b><span>years in business</span></div></div>'

INCL = '''<section class="band"><div class="wrap split"><div class="stack"><h2>What you get every single cut.</h2><p>The same list on a small lawn and a big one, weekly or every other week.</p><a class="btn dark" href="/get-price/" data-price>Get my price</a></div>''' + ticks(['<b>Mowing</b> at the right height for your grass and the time of year','<b>Edging</b> along the driveway, sidewalks and walkways','<b>Trimming</b> around fences, beds and trees','<b>Blowing off</b> the driveway, walks, porch and patio','<b>The gate closed</b> behind us, every time','<b>A text</b> if rain or a delay moves your day'], 'g') + '</div></section>'

# ---------- questions ----------
Q = {
 'cost': ('How much does mowing cost?', f'<p>Weekly mowing starts at $49 per cut. It is one flat price for each size of lawn, counting only the grass:</p><ul><li><b>Small, up to 4,000 sq ft:</b> {usd(M[SMALL][0])} weekly or {usd(M[SMALL][1])} every other week</li><li><b>Medium, 4,000 to 8,000:</b> {usd(M[MED][0])} or {usd(M[MED][1])}</li><li><b>Large, 8,000 to 12,000:</b> {usd(M[LARGE][0])} or {usd(M[LARGE][1])}</li><li><b>Over 12,000:</b> a custom quote</li></ul>'),
 'bi': ('Why does every other week cost more per cut?', '<p>Two weeks of growth is slower to mow and leaves more clippings, so each cut costs about half again as much as a weekly one. Weekly is the better price per cut, and it is better for the grass.</p>'),
 'size': ('How do I know my lawn size?', '<p>You don’t have to. In Southaven and Olive Branch we work it out from public lot records: your lot, minus the buildings and a bit for the driveway. If that looks off, or you are in Tennessee, pick small, medium or large, counting only the grass. If the size turns out wrong, we tell you before the first visit and you decide.</p>'),
 'big': ('What if my lawn is over 12,000 sq ft?', '<p>You get a custom quote. Send us the address and we get back to you, usually within 2 business hours.</p>'),
 'card': ('Do I need a card on file?', '<p>Yes, to book. Nothing is charged when you book. The card is charged after each visit, so there are no checks to write and no invoices to chase.</p>'),
 'contract': ('Is there a contract or a minimum?', '<p>No. Cancel anytime, even after one cut. There is no fee and no minimum number of visits.</p>'),
 'skip': ('Can I skip a week?', '<p>Yes. Text us at least 24 hours before your mow day.</p>'),
 'season': ('When does mowing season run?', '<p>Mid-March through October. Your mowing starts back up each spring without signing up again.</p>'),
 'rain': ('What happens when it rains?', '<p>We text you the same day. Most rained-out cuts are made up within 24 to 48 hours, once the ground can take a mower.</p>'),
 'home': ('Do I need to be home?', '<p>No. If there is a gate, make sure we can get in and tell us about any dogs. We close the gate when we leave.</p>'),
 'fast': ('How fast can I get on the schedule?', '<p>In season, usually within a week. In April through June it can take 7 to 10 days. Over the winter, you are booking your spot for mid-March.</p>'),
 'promise': ('What if I am not happy with a cut?', '<p>Tell us and we are back within 24 hours to fix it free. If you are still not happy, we pay another local lawn company to finish the job.</p>'),
 'damage': ('What if something gets broken?', '<p>We are insured. Tell us right away and we will repair or replace what we damaged.</p>'),
 'where': ('Where do you work?', '<p>We mow in Southaven and Olive Branch, Mississippi, and in Germantown and Collierville, Tennessee.</p>'),
 'fwhere': ('Where do you offer weed control?', '<p>Only in Southaven and Olive Branch, Mississippi.</p>'),
 'fcost': ('What does weed control cost?', f'<p>Per treatment, a small lawn is {usd(M[SMALL][2])}, a medium one is {usd(M[MED][2])} and a large one is {usd(M[LARGE][2])}. Over 12,000 sq ft gets a custom quote. You can book it by itself, or put it with mowing and take 10% off both.</p>'),
 'fwhat': ('What is in the weed control program?', '<p>Eight visits across the year for Bermuda and zoysia lawns: weed preventer, fertilizer at the right times, and treatment for the weeds that show up.</p>'),
 'fpay': ('Do I have to pay for the whole year?', '<p>No. You save a card to book, nothing is charged that day, and you pay for each treatment after it is done. Pause or cancel anytime.</p>'),
 'fadd': ('Can you treat fire ants and grubs?', '<p>Yes, as add-ons: fire ants, grubs and armyworms, and weeds in your flower beds. Ask when you book.</p>'),
 'fgood': ('What if the weeds come back?', '<p>If something is not right, we come back and fix it at no charge.</p>'),
 'bundle': ('How does the bundle work?', '<p>Put mowing and weed control together and take 10% off both. It is for homes in Southaven and Olive Branch. If you drop one, the other goes back to its regular price.</p>'),
 'oneoff': ('Do you do one-time mowing?', '<p>Our routes are built around regular service, so weekly and every other week lawns come first. Call or text and we will tell you if we can fit you in.</p>'),
 'who': ('Who shows up at my house?', '<p>Our own crew, in an orange Odyssey truck. We do not hand your lawn to subcontractors.</p>'),
}
qs = lambda *k: [Q[x] for x in k]

# ---------- pages ----------
P = {}
def page(slug, title, desc, body, tn=False, faq=None, area=None): P[slug] = dict(title=title, desc=desc, body=body, tn=tn, faq=faq or [], area=area)

page('', 'Lawn Care in Southaven & Olive Branch, MS | From $49 a Cut | Odyssey', 'See your mowing price in a minute. Weekly mowing from $49 per cut in Southaven, Olive Branch, Germantown and Collierville. No contract, cancel anytime.',
 hero('The lawn gets mowed. You get your Saturday back.', 'Weekly mowing from a local crew that shows up, texts you when plans change and fixes what is not right.', FROM + ticks(['Mowed, edged, trimmed and blown off every visit','No contract and no minimum','4.9 stars from 116 Google reviews']) + CHIPS)
 + f'''<section class="band forest"><div class="wrap trust"><img src="/hero-image-1200.webp" width="1200" height="900" alt="Orange Odyssey Lawn Care truck parked in front of a two-story home" loading="lazy"><div class="stack" style="gap:34px"><h2>If you see an orange truck, a neighbor already hired us.</h2>{STATS}</div></div></section>
<section class="band"><div class="wrap"><div class="head"><h2>Pick what you need.</h2><p>Start with mowing. Add the rest when you want it.</p></div><div class="svc">
<a class="big" href="/lawn-mowing/"><h3>Lawn mowing</h3><span class="pr">From $49 per cut</span><p>Weekly or every other week, mid-March through October.</p><span class="ms">All four cities</span></a>
<a class="big" href="/fertilization-weed-control/"><h3>Weed control and fertilizer</h3><span class="pr">From $65 per application</span><p>Eight treatments a year for Bermuda and zoysia lawns.</p><span class="ms">Southaven and Olive Branch, Mississippi only</span></a>
<a href="/bush-trimming-removal/"><h3>Bush and hedge trimming</h3><span class="pr">Free estimate</span><p>Shaped up once, or kept that way through the year.</p></a>
<a href="/mulch-installation/"><h3>Mulch</h3><span class="pr">Free estimate</span><p>Delivered, spread and swept up, for one price.</p></a>
<a href="/flowerbed-maintenance/"><h3>Flower beds</h3><span class="pr">Free estimate</span><p>One big cleanup, or a monthly visit so the weeds never win.</p></a>
<a href="/leaf-cleanup/"><h3>Leaf and yard cleanup</h3><span class="pr">Free estimate</span><p>For the fall pileup, or a yard that got away from you.</p></a>
<a href="/fire-ant-treatment/"><h3>Fire ants and grubs</h3><span class="pr">Free estimate</span><p>Treated across the whole yard, not one mound at a time.</p></a>
<a href="/christmas-lights/"><h3>Christmas lights</h3><span class="pr">Starting at $595</span><p>Our lights, hung, fixed, taken down and stored.</p></a></div><p class="fine" style="margin-top:18px">Everything but mowing is for homes in Southaven and Olive Branch, Mississippi.</p></div></section>'''
 + BUNDLE + STEPS
 + '''<section class="band"><div class="wrap split"><div class="stack"><h2>You know how it usually goes.</h2><p>The new lawn guy is great for three cuts. Then he misses one. Then he stops answering, and you are out there Sunday evening borrowing a mower.</p><p>You were paying to not think about it. That is the whole job, and it is the part most companies get wrong.</p></div>
<div class="stack"><div><h3>We show up</h3><p>You get a set mow day, and your lawn stays on it.</p></div><div><h3>We tell you things</h3><p>Rain moved us? You hear it from us, the same day.</p></div><div><h3>We answer</h3><p>Call or text and talk to a real person who can look up your yard.</p></div><div><h3>We own it</h3><p>If we got it wrong, we come back and fix it. You do not have to ask twice.</p></div></div></div></section>'''
 + PROMISE
 + '''<section class="band white"><div class="wrap split"><img style="border-radius:18px" src="/michael-image-800.webp" width="800" height="600" loading="lazy" alt="Michael Walker, owner of Odyssey Lawn Care, beside the company truck"><div class="stack"><h2>Started here. Still here.</h2><p>I’m Michael Walker. I grew up in Southaven and started Odyssey in 2021 to do one thing: show up when I said I would.</p><p>That is still the standard. Show up, do the work, and make it right when it isn’t.</p><p><b>Michael Walker</b><br>Owner, Odyssey Lawn Care</p></div></div></section>'''
 + reviews(['sherry','erica','brendan'], 'Ask the neighbors.')
 + pricing('What mowing costs.') + faqband('Good questions.', qs('cost','bi','size','card','contract','promise','where','bundle')) + end(), faq=['cost','bi','size','card','contract','promise','where'])

page('lawn-mowing', 'Lawn Mowing From $49 a Cut | Southaven, Olive Branch, Germantown, Collierville', 'Weekly lawn mowing from $49 per cut, with edging, trimming and blow-off included. See prices by lawn size and get yours in a minute.',
 hero('Weekly mowing you never have to chase.', 'See the price for your lawn before you talk to anyone.', FROM + ticks(['Mowing, edging, trimming and blowing off','Weekly or every other week','Card on file, charged after each visit','No contract and no minimum']) + CHIPS)
 + INCL + pricing('What does mowing cost?', lead='Prices go by how much grass you have. Weekly is the better deal per cut.')
 + '''<section class="band"><div class="wrap"><div class="head"><h2>What your lawn is doing, and what we do about it.</h2></div><div class="three"><div><h3>March and April</h3><p>Bermuda and zoysia wake up. We start in mid-March and get edges back in shape.</p></div><div><h3>May through August</h3><p>Grass grows fastest now. This is when weekly mowing earns its keep, and two weeks can look like a month.</p></div><div><h3>September and October</h3><p>Growth slows and leaves start to fall. We mow into October, then the lawn rests for the winter.</p></div></div></div></section>'''
 + BUNDLE + PROMISE + reviews(['jeff','cornelia','tandrea'], 'What customers say.') + faqband('About mowing.', qs('cost','bi','size','season','rain','home','fast','oneoff')) + end(), faq=['cost','bi','size','season','rain','home','fast'])

page('fertilization-weed-control', 'Weed Control & Fertilizer | Southaven & Olive Branch, MS | From $65', 'Eight-step fertilizer and weed control for Bermuda and zoysia lawns in Southaven and Olive Branch, MS. From $65 per application, no contract.',
 hero('Fewer weeds. Thicker grass. No contract.', 'Eight treatments a year for Bermuda and zoysia lawns in Southaven and Olive Branch, Mississippi.', '<div class="from">$65 <span>per application and up</span></div>' + ticks(['See your price and book it right here','Pay per treatment, after it is done','Pause or cancel anytime','10% off when we mow for you too']) + '<div class="chips"><a href="/southaven-ms/">Southaven, MS</a><a href="/olive-branch-ms/">Olive Branch, MS</a></div>')
 + '''<section class="band"><div class="wrap"><div class="head"><h2>One plan, eight visits.</h2><p>Each one is timed to what your grass and the weeds are doing.</p></div><div class="three"><div><h3>Stop weeds early</h3><p>Weed preventer goes down before the seeds sprout, so there is less to fight later.</p></div><div><h3>Feed the grass</h3><p>Fertilizer goes down when Bermuda and zoysia can use it, so the lawn fills in and crowds weeds out.</p></div><div><h3>Treat what shows up</h3><p>Some weeds always get through. We treat the ones we find while we are there.</p></div></div></div></section>
<section class="band white"><div class="wrap split"><div class="stack"><h2>Add what your yard needs.</h2><p>These are priced on their own, on top of the eight visits.</p></div>''' + ticks(['<b>Fire ants</b> across the whole yard, with extra attention to active mounds','<b>Grubs and armyworms</b>, before they thin the lawn out','<b>Flower bed weeds</b>, so you are not on your knees in July'],'g') + '''</div></section>'''
 + fwctable() + BUNDLE + '''<section class="band"><div class="wrap"><div class="prom" style="grid-template-columns:minmax(0,1fr)"><div class="a"><h3>If something isn’t right, we come back and fix it at no charge.</h3><p>That goes for every treatment.</p></div></div></div></section>'''
 + faqband('About weed control.', qs('fcost','fwhat','fwhere','fpay','fadd','fgood','bundle')) + end('Get ahead of the weeds.', 'Treatments start in January. Get your price now, and add mowing if you want 10% off both.'), faq=['fcost','fwhat','fwhere','fpay','fadd','fgood'])

page('southaven-ms', 'Lawn Care in Southaven, MS | Mowing From $49 a Cut | Odyssey', 'Southaven’s own lawn company. Weekly mowing from $49 per cut, weed control from $65. See your price in a minute.',
 hero('Southaven is home, and it shows in our schedule.', 'We finished more than 1,500 mowing visits in Southaven in 2026, more than in any other city.', FROM + ticks(['Based in Southaven','Weekly or every other week','Weed control from $65 per application']), 'southaven')
 + '''<section class="band"><div class="wrap split"><div class="stack"><h2>Close enough to come right back.</h2><p>Michael grew up in Southaven and the company is based here. When a cut needs a second look, the truck is usually already in town.</p><p>We mow across the city, in 38671 and 38672. If your address is inside the city limits, we can get to you.</p></div>''' + ticks(['<b>Mowing</b> from $49 per cut','<b>Weed control</b> from $65 per application, with fire ant and grub add-ons','<b>Mulch, beds and bush trimming</b> with a free estimate','<b>Leaf cleanup</b> in the fall and <b>Christmas lights</b> after that'],'g') + '</div></section>'
 + pricing('What mowing costs in Southaven.') + BUNDLE + reviews(['erica','cornelia','danny'], 'From Southaven customers.') + PROMISE + faqband('Southaven questions.', qs('cost','fast','fwhere','bundle','contract')) + end(), faq=['cost','fast','fwhere','contract'], area='Southaven, MS')

page('olive-branch-ms', 'Lawn Care in Olive Branch, MS | Mowing From $49 a Cut | Odyssey', 'Olive Branch lawn mowing with flat prices by lawn size. Weekly from $49 per cut, weed control from $65. Reviews from Olive Branch customers.',
 hero('Our trucks start their day in Olive Branch.', 'One flat price for each size of lawn, on the screen in about a minute. Bigger lots get a custom quote.', FROM + ticks(['980+ Olive Branch mowing visits in 2026','Our shop is in Olive Branch','Weed control from $65 per application']), 'olive-branch')
 + pricing('What mowing costs in Olive Branch.')
 + reviews(['sherry','jeff','john'], 'From Olive Branch customers.', 'Three Olive Branch homeowners, in their own words.')
 + '''<section class="band"><div class="wrap split"><div class="stack"><h2>Your street is on the way.</h2><p>Our equipment is kept in Olive Branch, so our day starts near you. We mow here every week of the season.</p><p>The city lists overgrown grass, weeds and shrubs as code violations. If a yard has gotten ahead of you, send us the address. We will price the first cut and the regular ones together.</p></div>''' + ticks(['<b>Bigger lots</b>, with a custom quote over 12,000 sq ft','<b>Weed control</b> for Bermuda and zoysia, with fire ant and grub add-ons','<b>Mulch and flower beds</b> with a free estimate','<b>Bush trimming and leaf cleanup</b> with a free estimate'],'g') + '</div></section>'
 + BUNDLE + PROMISE + faqband('Olive Branch questions.', [('Do you mow lots close to an acre?', '<p>Yes. Anything over 12,000 sq ft of grass gets a custom quote. Send us the address and we get back to you, usually within 2 business hours.</p>'), ('Do you cover all of Olive Branch?', '<p>Yes, anywhere in the city limits, ZIP code 38654. If you are just outside, text us the address and we will tell you.</p>')] + qs('size','fwhere','bundle','contract')) + end(), faq=['size','fwhere','contract'], area='Olive Branch, MS')

def tn_page(slug, city, h1, lead, tick, local, keys, key):
    page(slug, f'Lawn Mowing in {city}, TN | From $49 a Cut | Odyssey', f'Weekly lawn mowing in {city}, TN from $49 per cut, with edging, trimming and blow-off. See your price in a minute. No contract.',
     hero(h1, lead, FROM + ticks([tick,'Weekly or every other week','No contract and no minimum']), key)
     + local + pricing(f'What mowing costs in {city}.', bundle=False) + INCL + PROMISE + reviews(keys, 'What customers say.', '4.9 stars from 116 Google reviews. These customers are in our Mississippi cities.')
     + faqband(f'{city} questions.', [(f'What do you do in {city}?', f'<p>Lawn mowing, weekly or every other week, with edging, trimming and blowing off every time.</p>')] + qs('cost','bi','size','card','fast','promise')) + end(p=f'We are adding {city} lawns for spring. Get your price now and be on the first route in mid-March.'), tn=True, faq=['cost','bi','size','card','fast','promise'], area=f'{city}, TN')
tn_page('germantown-tn', 'Germantown', 'Germantown wants grass under 6 inches. Weekly mowing keeps it there.', 'Regular mowing for Germantown homes, with the price on the screen before you talk to anyone.', 'Mowed, edged, trimmed and blown off every visit',
 '''<section class="band"><div class="wrap split"><div class="stack"><h2>The city has rules. We mow to them.</h2><p>Germantown requires grass to be cut regularly and kept below 6 inches. Weekly mowing keeps a growing lawn well under that.</p></div><div class="stack"><h3>Clippings stay out of the street</h3><p>Blowing grass or leaves into the street breaks city code here. We blow clippings back onto the lawn, off your drive and walks.</p><h3>New here for 2027</h3><p>We already mow a few lawns in Germantown and Collierville and are building the route this spring, so early sign-ups have the best pick of mow days.</p></div></div></section>''', ['sherry','cornelia','tandrea'], 'germantown')
tn_page('collierville-tn', 'Collierville', 'Collierville mowing, without the runaround.', 'A set mow day, a price you can see now, and a text when anything changes.', 'We already mow in Collierville',
 '''<section class="band"><div class="wrap split"><div class="stack"><h2>Close to where our trucks start.</h2><p>Our shop is in Olive Branch, about ten miles from Collierville. We mowed here through the 2026 season, and we are adding more lawns for 2027.</p></div><div class="stack"><h3>Got a letter from the town?</h3><p>Collierville’s code office handles overgrown grass and typically gives owners 7 to 10 days to fix it. Send us the address and tell us the date on the letter.</p><h3>Larger lots are welcome</h3><p>Anything over 12,000 sq ft of grass gets a custom quote, usually within 2 business hours.</p></div></div></section>''', ['brendan','erica','jeff'], 'collierville')

page('get-price', 'Get Your Lawn Care Price in a Minute | Odyssey Lawn Care', 'Enter your address and lawn size and see your mowing and weed control prices on the screen.',
 hero('Your price, on the screen, in about a minute.', 'Tell us who you are and where the lawn is. That is all it takes.', ticks(['Mowing, weekly or every other week','Weed control in Southaven and Olive Branch, by itself or with mowing','No home visit','Book right here, or just look']) + f'<div class="btns"><a class="btn line" href="{TEL}">Call {PHONE}</a><a class="btn line" href="{SMS}">Text us</a></div>')
 + pricing('Or read it off the chart.') + PROMISE + faqband('Before you book.', qs('size','bi','card','contract','fast')), faq=['size','bi','card','contract','fast'])

Q.update({
 'other': ('What do you do besides mow?', '<p>Weed control, fire ants, grubs, <a href="/bush-trimming-removal/">bush trimming</a>, <a href="/mulch-installation/">mulch</a>, <a href="/flowerbed-maintenance/">flower beds</a>, <a href="/leaf-cleanup/">leaf cleanup</a> and <a href="/christmas-lights/">Christmas lights</a>. All of it is for homes in Southaven and Olive Branch, Mississippi.</p>'),
 'est': ('How do estimates work?', '<p>Send the address, and a photo if you have one. We send back one price, usually within 2 business hours on weekdays. Nothing is scheduled until you say yes.</p>'),
 'haul': ('Do you haul away the debris?', '<p>We leave it in a neat pile at the curb. If you would rather we take it away, ask and we add that to your estimate as its own line, so you can choose.</p>'),
 'lights': ('How much are Christmas lights?', '<p>They start at $595. Most one-story homes run $595 to $1,100 and most two-story homes $1,000 to $1,800. That covers our lights, hanging them, a timer, repairs, take-down in January and storage.</p>'),
})
GROUPS = [('Prices', 'prices', ['cost','bi','size','big','bundle']), ('Booking and payment', 'booking', ['fast','card','contract','skip']), ('Mowing', 'mowing', ['season','rain','home','who','oneoff']), ('Weed control, Mississippi only', 'weeds', ['fwhat','fcost','fpay','fadd','fgood','fwhere']), ('Beds, bushes, cleanups and lights', 'other', ['other','est','haul','lights']), ('Our promise', 'promise', ['promise','damage']), ('Where we work', 'where', ['where'])]
page('faq', 'Lawn Care FAQ: Prices, Booking, Weed Control | Odyssey Lawn Care', 'What mowing costs by lawn size, how booking and cards work, what weed control includes, and what happens if you are not happy.',
 '<section class="band forest"><div class="wrap stack"><h1>Straight answers.</h1><p class="soft" style="font-size:19px">Prices first, since that is what most people want to know.</p><div class="chips">' + ''.join(f'<button type="button" data-jump="g-{k}">{n.split(",")[0]}</button>' for n, k, _ in GROUPS) + '</div></div></section>'
 + '<section class="band"><div class="wrap">' + ''.join(f'<div class="group" data-at="g-{k}"><h2>{n}</h2>' + (table(SML, True) if k == 'prices' else '') + faqs(qs(*q)) + '</div>' for n, k, q in GROUPS) + '</div></section>' + end('Still not sure? Ask a person.', f'Call or text {PHONE}. Or see your price now.'), faq=[x for _, _, q in GROUPS for x in q])

# ---------- every other page ----------
import more, types
_old = subprocess.check_output(['git', '-C', ROOT, 'show', 'f37785a:privacy/index.html'], text=True)
old_privacy = re.sub(r'<!--.*?-->', '', re.search(r'<article class="policy-body">(.*?)</article>', _old, re.S).group(1), flags=re.S).strip()
more.add(types.SimpleNamespace(**globals()))

# ---------- notes for the owner (preview only, kept outside this public repository) ----------
PRIVATE = os.environ.get('ODYSSEY_PRIVATE', '/mnt/project-files/website-private')
if '--one' in sys.argv and os.path.exists(os.path.join(PRIVATE, 'notes.py')):
    sys.path.insert(0, PRIVATE); import notes
    page('notes', 'Notes for Mike', 'What is decided, what is not, and the numbers behind it.', notes.body(M, usd, off))

# ---------- output ----------
strip = lambda h: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', h))).strip()
def ld(p):
    biz = {'@context': 'https://schema.org', '@type': 'HomeAndConstructionBusiness', 'name': 'Odyssey Lawn Care LLC', 'telephone': '+1-662-733-0133', 'url': LIVE + '/', 'image': LIVE + '/og-share.jpg', 'priceRange': '$49 and up',
           'address': {'@type': 'PostalAddress', 'addressLocality': 'Southaven', 'addressRegion': 'MS', 'addressCountry': 'US'},
           'areaServed': [p['area']] if p['area'] else ['Southaven, MS', 'Olive Branch, MS', 'Germantown, TN', 'Collierville, TN']}
    out = [biz]
    if p['faq']: out.append({'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': Q[k][0], 'acceptedAnswer': {'@type': 'Answer', 'text': strip(Q[k][1])}} for k in p['faq']]})
    return ''.join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in out)
def shell(slug, p):
    return f'<div class="page" data-page="{slug or "home"}">{pvbar(p["tn"])}{header(p["tn"])}<main>{p["body"]}</main>{footer(p["tn"])}</div>'

def document(slug, p):
    url = f'{LIVE}/{slug + "/" if slug else ""}'
    t, d = html.escape(p['title']), html.escape(p['desc'])
    return f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<!-- PREVIEW BUILD from _src/build.py. The quote form sends nothing yet. Do not deploy until the form is connected and this noindex is removed. -->
<meta name="robots" content="noindex,nofollow">
<title>{t}</title><meta name="description" content="{d}"><link rel="canonical" href="{url}">
<meta property="og:title" content="{t}"><meta property="og:description" content="{d}"><meta property="og:image" content="{LIVE}/og-share.jpg"><meta property="og:url" content="{url}">
<link rel="icon" href="/favicon.ico"><link rel="preload" href="/fonts/inter-latin.woff2" as="font" type="font/woff2" crossorigin><link rel="stylesheet" href="/assets/site.css">{ld(p)}</head>
<body>{shell(slug, p).replace('<a href="/notes/">Notes for Mike</a>', '')}<script src="/assets/price.js"></script><script src="/assets/site.js"></script></body></html>
'''

def site():
    os.makedirs(os.path.join(ROOT, 'assets'), exist_ok=True)
    open(os.path.join(ROOT, 'assets/site.css'), 'w').write(CSS.replace('FONTURL', '/fonts/inter-latin.woff2'))
    open(os.path.join(ROOT, 'assets/site.js'), 'w').write(JS.replace('__API__', API)); open(os.path.join(ROOT, 'assets/price.js'), 'w').write(PRICE)
    for slug, p in P.items():
        if slug == 'notes': continue
        if slug == '404': open(os.path.join(ROOT, '404.html'), 'w', encoding='utf-8').write(document(slug, p)); continue
        os.makedirs(os.path.join(ROOT, slug), exist_ok=True)
        open(os.path.join(ROOT, slug, 'index.html'), 'w', encoding='utf-8').write(document(slug, p))

def lists():
    live = [s for s in P if s not in ('notes', '404', 'terms')]
    open(os.path.join(ROOT, 'sitemap.xml'), 'w').write("<?xml version='1.0' encoding='UTF-8'?>\n<urlset xmlns=\"http://www.sitemaps.org/schemas/sitemap/0.9\">\n" + ''.join(f'  <url>\n    <loc>{LIVE}/{s + "/" if s else ""}</loc>\n  </url>\n' for s in sorted(live)) + '</urlset>\n')
    size = lambda k: f'{_S[k]["name"]} ({_S[k]["range"]}): {usd(M[k][0])} weekly, {usd(M[k][1])} every other week, weed control {usd(M[k][2])} per treatment'
    open(os.path.join(ROOT, 'llms.txt'), 'w').write(f'''# Odyssey Lawn Care

Odyssey Lawn Care LLC is a residential lawn care company in Southaven, Mississippi.

Phone: {PHONE}

## Prices
Lawn mowing starts at $49 per cut. One flat price per lawn size, counting only the grass:
- {size(SMALL)}
- {size(MED)}
- {size(LARGE)}
- Over 12,000 sq ft: custom quote
Mowing and weed control together: 10% off both. Christmas lights start at $595. Other work is a free estimate.

## Service area
- Southaven, MS and Olive Branch, MS: every service
- Germantown, TN and Collierville, TN: lawn mowing only

## Pages
''' + ''.join(f'- [{P[s]["title"].split(" | ")[0]}]({LIVE}/{s + "/" if s else ""})\n' for s in live))

def one(out):
    os.makedirs(out, exist_ok=True)
    body = ''.join(shell(s, p) for s, p in P.items())
    body = re.sub(r'href="/([a-z0-9-]*)/?"', lambda m: f'href="#{m.group(1) or "home"}"', body)
    body = re.sub(r'(src=")/', r'\1', body)
    os.makedirs(os.path.join(out, 'christmas-lights'), exist_ok=True)
    for f in re.findall(r'src="(christmas-lights/[^"]+)"', body): shutil.copy(os.path.join(ROOT, f), os.path.join(out, f))
    for f in ('hero-image-1200.webp', 'michael-image-800.webp', 'header-logo-528.webp'): shutil.copy(os.path.join(ROOT, f), out)
    shutil.copy(os.path.join(ROOT, 'fonts/inter-latin.woff2'), out)
    open(os.path.join(out, 'site.css'), 'w').write(CSS.replace('FONTURL', 'inter-latin.woff2'))
    open(os.path.join(out, 'site.js'), 'w').write(JS.replace('__API__', '')); open(os.path.join(out, 'price.js'), 'w').write(PRICE)
    open(os.path.join(out, 'index.html'), 'w', encoding='utf-8').write(f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Odyssey website preview</title>
<meta name="claude:search" content="Clickable private preview of a redesigned lawn care company website. Browse every page: mowing, weed control, trimming, mulch, flower beds, cleanups, fire ants, grubs, Christmas lights, cities, about, contact, careers, privacy and draft booking terms. Try the instant mowing quote that shows weekly beside every other week prices. Forest green, cream and truck orange. Nothing typed is sent. Also: site mockup, website redesign.">
<link rel="stylesheet" href="site.css"></head><body>{body}<script src="price.js"></script><script src="site.js"></script></body></html>''')

def test(out):
    # The real quote form on one page, for the bookings program to serve in test mode. It talks to whatever address serves it.
    page = lambda s, b: f'<div class="page" data-page="{s}"><main>{b}</main></div>'
    terms = re.sub(r'<div class="draft">.*?</div></div>', '<div class="draft"><div class="wrap"><b>Draft.</b> Not in effect yet.</div></div>', P['terms']['body'], flags=re.S)
    body = page('get-price', '<section class="band forest"><div class="wrap stack"><h1>Test booking</h1><p class="soft">Private test page. Only the business email can get through, and nothing here charges a card.</p></div></section><section class="band"><div class="wrap" style="max-width:640px">' + quote() + '</div></section>') + page('terms', terms)
    body = re.sub(r'href="/[a-z0-9-]*/?"', 'href="#get-price"', body)
    css = re.sub(r'@font-face\s*\{[^}]*FONTURL[^}]*\}', '', CSS); assert 'FONTURL' not in css
    js = JS.replace("'__API__'", 'location.origin'); assert '__API__' not in js and '</script' not in js
    open(out, 'w', encoding='utf-8').write('<!DOCTYPE html>\n<!-- Built by _src/build.py --test in the website repository. Do not edit here. -->\n'
        f'<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow"><title>Odyssey test booking</title><style>{css}</style></head><body>{body}<script>{PRICE}</script><script>{js}</script></body></html>\n')

if __name__ == '__main__':
    if '--test' in sys.argv: test(sys.argv[sys.argv.index('--test') + 1])
    elif '--one' in sys.argv: one(sys.argv[sys.argv.index('--one') + 1])
    else: site(); lists()
    BAN = ('—', '–', '10+ years', 'gravel', 'limestone', 'Hernando', 'Horn Lake', 'Byhalia', 'free timer', 'pre-emergent', 'full-time', '$50', 'DeSoto', '100+ Google', 'call Michael', 'text Michael', '2026 is nearly')
    bad = [(s, w) for s, p in P.items() if s != 'notes' for w in BAN if w.lower() in p['body'].lower()]
    bad += [(s, w) for s in ('christmas-lights', 'fire-ant-treatment', 'grub-treatment') for w in ('Germantown', 'Collierville', 'Tennessee') if w in P[s]['body']]
    assert not bad, bad
    for s, p in P.items():
        if p['tn']:
            t = strip(shell(s, p)).lower()
            hit = [w for w in ('weed', 'fertiliz', 'fire ant', 'grub', 'bundle', 'armyworm') if w in t]
            assert not hit, (s, hit)
    print('built', ', '.join(s or 'home' for s in P))
