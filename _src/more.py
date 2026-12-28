"""The pages without an instant price: estimates, lights, about, contact, careers, privacy and the draft terms.
build.py calls add(b) with its own helpers. Everything here except mowing is Mississippi only."""
import re

MSC = [('southaven', 'Southaven, MS'), ('olive-branch', 'Olive Branch, MS'), ('other', 'Somewhere else')]
ALL4 = MSC[:2] + [('germantown', 'Germantown, TN'), ('collierville', 'Collierville, TN')] + MSC[2:]

def add(b):
    page, hero, ticks, reviews, faqs, usd, M = b.page, b.hero, b.ticks, b.reviews, b.faqs, b.usd, b.M
    TEL, SMS, PHONE = b.TEL, b.SMS, b.PHONE

    # ---------- forms (preview: nothing is sent) ----------
    TEXTS = 'By submitting your phone number, you agree to start receiving texts from Odyssey Lawn Care about your quote and service. Message and data rates may apply. Reply STOP to opt out.'
    def field(u, name, label, type_='text', auto='', need='', extra=''):
        req = f' data-need="{need}"' if need else ''
        return f'<div class="f"><label for="{u}-{name}">{label}</label><input id="{u}-{name}" name="{name}" type="{type_}" autocomplete="{auto or "off"}"{req} {extra}></div>'
    def pick(u, name, label, opts, need=''):
        o = ''.join(f'<option value="{v}">{t}</option>' for v, t in opts)
        return f'<div class="f"><label for="{u}-{name}">{label}</label><select id="{u}-{name}" name="{name}"' + (f' data-need="{need}"' if need else '') + f'><option value="">Pick one</option>{o}</select></div>'
    who = lambda u: '<div class="two">' + field(u, 'first', 'First name', 'text', 'given-name', 'Add your first name') + field(u, 'last', 'Last name', 'text', 'family-name', 'Add your last name') + '</div>'
    def ask(u, title, sub, service='', note='Anything we should know? <em>(optional)</em>', cities=MSC, services=None, done='We look at your address and text or call you with a price, usually within 2 business hours.', btn='Get my free estimate'):
        svc = pick(u, 'service', 'What do you need?', services, 'Pick what you need') if services else f'<input type="hidden" name="service" value="{service}">'
        return f'''<div class="panel" data-at="ask"><form class="q" data-form="estimate" data-done="{done}" novalidate><h2 tabindex="-1">{title}</h2><p class="sub">{sub}</p>
{who(u)}{field(u, 'phone', 'Cell phone', 'tel', 'tel', 'Add a 10-digit phone number', 'inputmode="tel"')}{field(u, 'email', 'Email', 'email', 'email', 'Add your email')}
{svc}{field(u, 'address', 'Street address', 'text', 'street-address', 'Add your house number and street')}{pick(u, 'city', 'City', cities, 'Pick your city')}
<div class="f"><label for="{u}-note">{note}</label><textarea id="{u}-note" name="note" rows="3"></textarea></div>
<input type="hidden" name="sms" value="yes"><p class="fine">{TEXTS}</p>
<button class="btn go" type="submit">{btn}</button><p class="fine">By sending this you agree to our <a href="/privacy/">privacy policy</a>.</p></form></div>'''
    ONLY = '<div class="chips"><a href="/southaven-ms/">Southaven, MS</a><a href="/olive-branch-ms/">Olive Branch, MS</a></div>'
    def close(h, p, label='Get my free estimate'):
        return f'<section class="band end"><div class="wrap"><h2>{h}</h2><p>{p}</p><div class="btns" style="justify-content:center"><button class="btn dark" type="button" data-jump="ask">{label}</button><a class="btn line" href="{TEL}">Call {PHONE}</a></div></div></section>'
    head = lambda h, p='': f'<div class="head"><h2>{h}</h2>' + (f'<p>{p}</p>' if p else '') + '</div>'
    three = lambda items: '<div class="three">' + ''.join(f'<div><h3>{h}</h3><p>{p}</p></div>' for h, p in items) + '</div>'
    band = lambda inner, c='': f'<section class="band {c}"><div class="wrap">{inner}</div></section>'
    split = lambda a, z, c='': f'<section class="band {c}"><div class="wrap split">{a}{z}</div></section>'
    stack = lambda h, *ps: f'<div class="stack"><h2>{h}</h2>' + ''.join(f'<p>{p}</p>' for p in ps) + '</div>'
    def questions(title, items): return band(head(title) + faqs([(q, f'<p>{a}</p>') for q, a in items]))
    def tbl(heads, rows): return '<div class="tbl"><table><thead><tr>' + ''.join(f'<th scope="col">{h}</th>' for h in heads) + '</tr></thead><tbody>' + ''.join(f'<tr><th scope="row">{r[0]}</th>' + ''.join(f'<td>{c}</td>' for c in r[1:]) + '</tr>' for r in rows) + '</tbody></table></div>'
    ESTIMATE = lambda what: split(stack('The price comes before the work.', what),
        ticks(['<b>Send the address.</b> A photo or two gets you a tighter price', '<b>We price it</b>, usually within 2 business hours on weekdays', '<b>You say yes or no.</b> Nothing goes on the calendar until you do', '<b>Bigger jobs</b> take half up front to hold the date'], 'g'), 'white')
    WHERE = ('Where do you do this?', 'Southaven and Olive Branch, Mississippi. In Germantown and Collierville we only mow.')
    CURB = 'It goes in a neat pile at the curb. If you would rather we haul it off, ask and we add that to your estimate as its own line, so you can choose.'

    # ---------- bush trimming ----------
    page('bush-trimming-removal', 'Bush & Hedge Trimming | Southaven & Olive Branch, MS | Odyssey', 'Bush and hedge trimming and removal in Southaven and Olive Branch, MS. Send a photo and get a price, usually within 2 business hours.',
     hero('Your bushes grew. Let’s get your windows back.', 'We trim shrubs and hedges to a size that suits the house and leave the beds tidy.', ticks(['One trim, or a set schedule', 'Priced from a photo and your address', 'Removals when a bush has to go']) + ONLY,
          panel=ask('trim', 'Get a trimming price', 'No home visit for most yards.', 'Bush trimming', 'Which bushes, and about how many? <em>(optional)</em>'))
     + band(head('When to trim what.', 'The wrong month can cost you a year of flowers.') + tbl(['Plant', 'Best time', 'How often'], [
        ('Boxwood, holly and yaupon', 'Late winter, then a touch-up in summer', '1 to 2 times a year'),
        ('Privet and other fast hedges', 'Spring through late summer', 'Up to 3 times a year'),
        ('Azaleas', 'Right after they bloom', 'Once a year'),
        ('Crape myrtles', 'Late winter, and lightly', 'Once a year')]) + '<p class="fine" style="margin-top:16px">Not sure what you have? Text a photo and we will tell you if it should wait.</p>', 'wide')
     + split(stack('What a trimming visit covers.', 'You tell us how you want it to look. Low and square, soft and natural, or just off the gutters.'),
        ticks(['<b>Shaping</b> to the height and width you want', '<b>Dead branches</b> cut out', '<b>Beds raked</b> and clippings picked up', '<b>Walks and drive</b> blown off before we leave'], 'g'), 'sand')
     + ESTIMATE('Trimming is priced by the job. What matters is how many bushes there are, how big they are and how long it has been.')
     + reviews(['jeff', 'danny', 'brendan'], 'From people nearby.')
     + questions('About trimming.', [('What happens to the clippings?', CURB), ('Can you take a bush out completely?', 'Yes. Removal is priced on its own because the roots take longer than the bush does. Send a photo that shows the base.'),
        ('Will cutting it back hard kill it?', 'Some plants bounce back from a hard cut and some do not. If yours is one that may not, we tell you before we cut.'), ('Do I have to be a mowing customer?', 'No. Plenty of people call us for one job.'), WHERE])
     + close('Tired of looking at them?', 'Send the address and a photo. We will send back a price.'), area='Southaven, MS')

    # ---------- mulch ----------
    yd = lambda sf, inch: f'{sf * inch / 12 / 27:.1f}'
    page('mulch-installation', 'Mulch Installation | Southaven & Olive Branch, MS | Odyssey', 'Mulch delivered and spread in Southaven and Olive Branch, MS. One price up front for material and labor. See how much your beds need.',
     hero('Fresh mulch, without the forty bags.', 'We bring it, spread it and sweep up. You get one price for the mulch and the work.', ticks(['Hardwood mulch, with other colors on request', 'Spread 2 to 3 inches deep', 'Usually done in one visit']) + ONLY,
          panel=ask('mulch', 'Get a mulch price', 'We can price most beds from the address.', 'Mulch', 'What color, and which beds? <em>(optional)</em>'))
     + band(head('How much mulch do your beds need?', 'A rough guide in cubic yards. We work out the real number for you.') + tbl(['Bed space', '2 inches deep', '3 inches deep'],
        [(f'{sf} sq ft<span>{ex}</span>', yd(sf, 2) + ' yards', yd(sf, 3) + ' yards') for sf, ex in ((150, 'a bed along the front porch'), (300, 'beds across the front of the house'), (600, 'front beds, sides and a tree ring or two'))])
        + '<p class="fine" style="margin-top:16px">One cubic yard is 13 or 14 of the 2 cubic foot bags at the store.</p>')
     + split(stack('What you are paying for.', 'The mulch is the easy part. Getting it on evenly, at the right depth and off the trunks is what makes it last.'),
        ticks(['<b>Mulch and delivery</b>, picked out with you', '<b>Leaves and old debris</b> cleared off the beds first', '<b>An even 2 to 3 inches</b>, pulled back from stems and trunks', '<b>Driveway and walks</b> blown clean after'], 'g'), 'sand')
     + ESTIMATE('You see one total for material and labor before we order anything. If your beds need weeding or trimming first, that shows up in the same estimate.')
     + questions('About mulch.', [('When should I do it?', 'March through May is best, before summer heat. Fall works too if you want the beds to look good through winter.'), ('Will it stop weeds?', 'It slows them down by blocking light. A few will still get through, and those pull out easily.'),
        ('Can you put it over my old mulch?', 'Usually. If the old layer is already thick, we rake some out so the new mulch does not bury your plants.'), ('What colors can I get?', 'Hardwood is what we use unless you ask for something else. Black, brown and red are available, and cedar or cypress by request.'), WHERE])
     + close('Get the beds done before spring gets busy.', 'Tell us where the beds are and we will price the mulch and the work together.'), area='Southaven, MS')

    # ---------- flower beds ----------
    page('flowerbed-maintenance', 'Flower Bed Weeding & Care | Southaven & Olive Branch, MS | Odyssey', 'Flower bed cleanups and monthly weeding in Southaven and Olive Branch, MS. One price per visit, no contract.',
     hero('Beds you don’t have to apologize for.', 'One big cleanup, a monthly visit, or both. We pull the weeds so you can stop meaning to.', ticks(['One-time cleanup or monthly care', 'One price per visit, agreed up front', 'No contract, pause or cancel anytime']) + ONLY,
          panel=ask('beds', 'Get a price for your beds', 'A photo helps, and you can text it after.', 'Flower beds', 'What do the beds look like right now? <em>(optional)</em>'))
     + band(head('Two ways to do it.') + '''<div class="prom"><div class="b"><h3>The reset</h3><p>For beds that got away from you. We pull everything that should not be there, cut back the dead growth, clean out the leaves and leave them ready for mulch.</p><p><b>Good for:</b> spring, a new house, or before company comes.</p></div><div class="b"><h3>The monthly visit</h3><p>For beds that are in decent shape and need to stay that way. We weed by hand, take off spent blooms and do light pruning.</p><p><b>Good for:</b> April through October, when weeds come back in weeks.</p></div></div>''')
     + reviews(['danny'], 'One of our bed cleanups, in the owner’s words.')
     + ESTIMATE('Beds are priced by how much space there is, how thick they are planted and how often we come. Bigger jobs like new mulch or heavy trimming are priced on their own.')
     + questions('About flower beds.', [('How often do you come?', 'Monthly suits most yards. In the thick of summer some people go to every two or three weeks.'), ('Do you spray or pull?', 'We pull by hand around your plants. If you want fewer weeds between visits, ask us about flower bed weed control.'),
        ('What do you do with what you pull?', CURB), ('Do you plant flowers?', 'Not as a service on its own. If you want a few plants put in while we redo a bed, ask and we will tell you.'), WHERE])
     + close('Hand us the weeds.', 'Send the address and we will price a cleanup, a monthly visit, or both.'), area='Southaven, MS')

    # ---------- leaf cleanup ----------
    page('leaf-cleanup', 'Leaf & Yard Cleanup | Southaven & Olive Branch, MS | Odyssey', 'Fall leaf removal and spring yard cleanup in Southaven and Olive Branch, MS. One price before we start.',
     hero('The leaves won. We’ll take it from here.', 'Fall leaves, storm mess, or a yard that sat too long. We clear it in a visit.', ticks(['Lawn, beds and hard surfaces', 'One visit for most yards', 'One price before we start']) + ONLY,
          panel=ask('leaf', 'Get a cleanup price', 'Most yards can be priced from the address.', 'Leaf and yard cleanup', 'How bad is it, honestly? <em>(optional)</em>'))
     + band(head('When to call.', 'The timing changes what we do.') + three([('Late October to early December', 'Fall cleanup. If your trees drop late, wait until most of it is down so you only pay once.'), ('January and February', 'Catch up. Wet leaves left all winter can smother Bermuda and zoysia before spring.'), ('March and April', 'Spring cleanup. Dead growth cut back, sticks picked up, beds cleared for mulch.')]))
     + split(stack('What gets cleared.', 'All of it, not only the part you can see from the street.'),
        ticks(['<b>Leaves</b> off the lawn, out of the beds and away from the house', '<b>Sticks and small limbs</b> picked up', '<b>Dead growth</b> cut back in the beds', '<b>Porch, patio, walks and drive</b> blown clean'], 'g'), 'sand')
     + ESTIMATE('Cleanups are priced by the size of the yard, how many trees you have and how deep it is out there.')
     + questions('About cleanups.', [('Where do the leaves go?', CURB), ('Do I need fall and spring both?', 'With big trees, usually yes. If you have one or two small ones, fall is probably enough.'), ('Can you clean up after a storm?', 'Yes, for limbs and debris on the ground. If a whole tree is down, send a photo and we will tell you if it is a job for us.'), ('Can you mow it at the same time?', 'If the grass is still growing, yes. Say so in the form and we price both.'), WHERE])
     + close('Get your yard back.', 'Send the address. You will have a price, usually within 2 business hours.'), area='Southaven, MS')

    # ---------- fire ants ----------
    page('fire-ant-treatment', 'Fire Ant Treatment | Southaven & Olive Branch, MS | Odyssey', 'Fire ant treatment in Southaven and Olive Branch, MS. Whole-yard bait plus treatment on active mounds, priced by lawn size.',
     hero('Kick one mound and two more show up.', 'So we treat the whole yard, then go after the mounds you can see.', ticks(['Bait across the whole lawn', 'Extra treatment on active mounds', 'Mississippi homes only']) + ONLY,
          panel=ask('ants', 'Get a fire ant price', 'Priced by lawn size before we schedule.', 'Fire ant treatment', 'Where are the mounds? <em>(optional)</em>'))
     + band(head('Why the mound is not the problem.') + '''<div class="prom"><div class="b"><h3>What you see</h3><p>A mound is the top of one colony. Pour something on it and the ants that live often move a few feet and start over.</p></div><div class="a"><h3>What we treat</h3><p>Bait spread over the whole lawn gets carried back by the workers and fed to the queen. That reaches colonies that have not built a mound yet. Then we treat the active ones directly.</p></div></div>''')
     + band(head('It works on their schedule.') + three([('Spring', 'Ants start feeding once the ground warms up. This is the best first treatment.'), ('Summer', 'Mounds pop up after rain. We hit new ones near walks, play areas and the patio first.'), ('Fall', 'A second round while they are still feeding means fewer mounds next spring.')]), 'white')
     + questions('About fire ants.', [('How fast does it work?', 'Treated mounds go quiet first. Bait is slower because it has to reach the queen, so give it a few weeks.'), ('Will they ever come back?', 'They can. New colonies move in from the yards around you, which is why most people treat every year.'), ('What about kids and pets?', 'We tell you before we treat and tell you how long to stay off the grass, going by the product label.'),
        ('What does it cost?', 'It goes by the size of your lawn and how many mounds there are. Send the address and we give you a price first.'), ('Can I add it to weed control?', 'Yes. It is an add-on to our weed control plan, or you can book it by itself.'), ('Where do you treat?', 'Southaven and Olive Branch, Mississippi only.')])
     + close('Take the yard back.', 'Tell us where you are seeing mounds and we will price it.', 'Get a fire ant price'), area='Southaven, MS')

    # ---------- grubs ----------
    page('grub-treatment', 'Grub Treatment | Southaven & Olive Branch, MS | Odyssey', 'Grub control for lawns in Southaven and Olive Branch, MS. Preventive treatment in summer, or help with an active problem.',
     hero('If your grass lifts like carpet, look underneath.', 'Grubs eat the roots. We can stop them before they start, or treat the ones you have.', ticks(['Preventive treatment in summer', 'Treatment for active grubs', 'Mississippi homes only']) + ONLY,
          panel=ask('grubs', 'Get a grub price', 'Priced by lawn size before we schedule.', 'Grub treatment', 'What are you seeing? <em>(optional)</em>'))
     + split(stack('Check it yourself in two minutes.', 'Go to the edge of a brown patch and pull up on the grass. Healthy turf holds on. If it peels back and you count more than a few white, C-shaped grubs in a square foot, call us.'),
        ticks(['<b>Brown patches</b> that water does not fix', '<b>Spongy ground</b> when you walk on it', '<b>Birds, moles or skunks</b> digging in the lawn', '<b>Turf that peels up</b> with no roots on it'], 'g'))
     + band(head('Before or after.', 'The timing decides which treatment makes sense.') + '''<div class="prom"><div class="a"><h3>Before: mid to late summer</h3><p>A preventive treatment is down when the eggs hatch and the grubs are small. This is the one to get if you have had them before.</p></div><div class="b"><h3>After: once the damage shows</h3><p>If they are already eating, we treat what is there. It can stop the damage, but the dead spots still have to grow back.</p></div></div>''', 'white')
     + questions('About grubs.', [('Could it be something else?', 'Easily. Drought and fungus both make brown patches. Send a photo of the spot and of what is under it.'), ('Do I need it every year?', 'Not always. If you or your neighbors had grubs last year, it is worth it.'), ('Do you treat armyworms too?', 'Yes. Armyworms eat the blades and can take a lawn down in days, so call as soon as you see them.'),
        ('What does it cost?', 'It goes by lawn size and whether we are preventing or treating. You get the price before we schedule.'), ('Where do you treat?', 'Southaven and Olive Branch, Mississippi only.')])
     + close('Not sure what is killing the grass?', 'Send us a photo and the address. We will tell you what we think it is.', 'Send it to us'), area='Southaven, MS')

    # ---------- Christmas lights ----------
    cl = lambda n, w, h, alt: f'<img src="/christmas-lights/christmas-lights-{n}-800.webp" width="{w}" height="{h}" loading="lazy" alt="{alt}">'
    page('christmas-lights', 'Christmas Light Installation | Southaven & Olive Branch, MS | From $595', 'Christmas light installation in Southaven and Olive Branch, MS, starting at $595. Our lights, hung, repaired, taken down and stored.',
     hero('Come home to it done.', 'Our lights, hung by our crew, fixed if one goes out, taken down in January and stored until next year.', '<div class="from">$595 <span>and up, everything included</span></div>' + ticks(['We own the lights, so there is nothing to buy', 'A timer is included', 'Insured crew']) + ONLY,
          photo='christmas-lights/christmas-lights-hero-1280.webp', size=(1280, 720),
          panel=ask('lights', 'Get on the 2027 list', 'We quote from photos, usually within a few hours.', 'Christmas lights', 'What do you want lit? <em>(optional)</em>', done='We will text or call with a price, usually within a few hours on weekdays. A photo of the front of the house helps, and you can text it to us.', btn='Get my lights price'))
     + band(head('Homes we have lit.', 'All in Southaven and Olive Branch.') + '<div class="gal">' + cl(1, 800, 600, 'Two-story brick home at night with warm white lights on the roofline and shrubs') + cl(3, 800, 600, 'Two-story brick home with warm white lights on the roof edge and front peak') + cl(4, 800, 380, 'Two-story home with red, white and blue lights along every peak') + cl(5, 800, 600, 'Stone and brick home at dusk with warm white lights on the peaks and gutters') + '</div>', 'forest')
     + split(stack('What $595 and up covers.', 'One price for the season. You do not rent, store or untangle anything.'),
        ticks(['<b>The lights</b>, commercial grade and ours', '<b>Hanging them</b> on the roofline, trees, shrubs or columns', '<b>A timer</b>, so they come on at dusk', '<b>Repairs all season.</b> Outages go to the front of the line', '<b>Take-down in January</b> and storage until next year'], 'g'))
     + band(head('What most homes run.', 'Your price depends on the roofline and what you want lit.') + tbl(['Home', 'Usual range'], [('One story<span>roofline</span>', '$595 to $1,100'), ('Two story<span>roofline</span>', '$1,000 to $1,800'), ('Trees, shrubs and columns<span>added to the roofline</span>', 'Quoted with your home')])
        + '<p class="fine" style="margin-top:16px">Half holds your place on the schedule. The other half is due when your lights are up.</p>', 'white')
     + band('<div class="head"><h2>How the season goes.</h2></div><ol class="steps"><li><h3>Now through fall</h3><p>Get your price and pay the deposit. We hang lights in the order people book.</p></li><li><h3>November and December</h3><p>We hang the lights and set the timer. If something goes out, text us and we come fix it.</p></li><li><h3>January</h3><p>We take it all down, label it and store it for next year.</p></li></ol>')
     + questions('About the lights.', [('Can you hang the lights I already have?', 'No, only ours. That way we know they work, and we can fix them when they do not.'), ('What colors are there?', 'Warm white, multicolor and most solid colors. A few specialty colors depend on what our supplier has, so we confirm yours in the quote.'), ('Do you need to come look first?', 'Usually not. Satellite images and a photo of the front of the house are enough for most homes. If you would rather we come by, we can.'),
        ('Will my price be the same next year?', 'It may change from year to year. You will always see the price before you book.'), ('When will mine go up?', 'Installs start in November and go in the order people booked. The earlier you book, the earlier your lights go up.'), ('Do you install permanent lights?', 'No. We put up seasonal lights and take them back down.'), ('Where do you install?', 'Southaven and Olive Branch, Mississippi only.')])
     + close('Stay off the ladder this year.', 'Get your price now and be near the front of the line for November.', 'Get my lights price'), area='Southaven, MS')

    # ---------- about ----------
    page('about-us', 'About Odyssey Lawn Care | Southaven, MS', 'Odyssey Lawn Care is owner-operated and based in Southaven, MS. Who we are, how we work and what we promise.',
     '<section class="band forest"><div class="wrap split"><div class="stack"><h1>We started Odyssey because calling people back shouldn’t be a selling point.</h1><p class="soft" style="font-size:19px">Owner-operated and based in Southaven since 2021.</p><div class="btns"><a class="btn go" href="/get-price/" data-price>Get my price</a><a class="btn line" href="/contact-us/">Contact us</a></div></div><img style="border-radius:18px" src="/michael-image-800.webp" width="800" height="600" alt="Michael Walker, owner of Odyssey Lawn Care, beside the company truck"></div></section>'
     + split(stack('From commercial sites to your front yard.', 'I’m Michael Walker. I grew up in Southaven. Before Odyssey I worked in commercial landscape maintenance, where someone walks the site the next morning and writes down everything you missed.', 'Then I looked at how most homeowners get treated. No call back, no set day, a different price every time. I thought a house deserved the same standard as an office park, so in 2021 I started a company to do that.', '<b>Michael Walker</b><br>Owner, Odyssey Lawn Care'),
        '<div class="stack"><div><h3>We tell you the price</h3><p>Mowing prices are on this site by lawn size. You do not have to sit through a call to hear one.</p></div><div><h3>We keep your day</h3><p>You get a set mow day. If rain moves it, you hear from us the same day.</p></div><div><h3>We know who is in your yard</h3><p>It is our crew in an orange truck, not a subcontractor you have never heard of.</p></div><div><h3>We answer</h3><p>Call or text and talk to a real person, usually within 2 business hours on weekdays.</p></div></div>', 'white')
     + f'<section class="band forest"><div class="wrap">{b.STATS}</div></section>'
     + b.PROMISE
     + band(head('Where we work.') + tbl(['City', 'What we do there'], [('Southaven, MS', 'Everything'), ('Olive Branch, MS', 'Everything'), ('Germantown, TN', 'Lawn mowing'), ('Collierville, TN', 'Lawn mowing')]) , 'wide')
     + reviews(['erica', 'tandrea', 'john'], 'What people say about us.') + b.end('See if we are a fit.', 'Look up your mowing price. If it works for you, book it. If not, no one is going to chase you.'))

    # ---------- contact ----------
    S = [('Lawn mowing', 'Lawn mowing'), ('Weed control and fertilizer', 'Weed control and fertilizer'), ('Bush trimming', 'Bush trimming or removal'), ('Mulch', 'Mulch'), ('Flower beds', 'Flower beds'), ('Leaf and yard cleanup', 'Leaf or yard cleanup'), ('Fire ant treatment', 'Fire ants'), ('Grub treatment', 'Grubs'), ('Christmas lights', 'Christmas lights'), ('Other', 'Something else')]
    page('contact-us', 'Contact Odyssey Lawn Care | (662) 733-0133', 'Call or text (662) 733-0133, or send a note. A real person gets back to you, usually within 2 business hours on weekdays.',
     f'''<section class="band forest"><div class="wrap split" style="align-items:start"><div class="stack"><h1>Talk to a real person.</h1><p class="soft" style="font-size:19px">Call, text or write. We usually get back to you within 2 business hours on weekdays.</p>
<div class="reach"><a href="{TEL}"><span>Call</span><b>{PHONE}</b></a><a href="{SMS}"><span>Text</span><b>{PHONE}</b></a><a href="mailto:michael@odysseylawncarellc.com"><span>Email</span><b>michael@odysseylawncarellc.com</b></a></div>
<div><h3>Hours</h3><p class="soft">Monday to Friday, 8 AM to 5 PM. Closed weekends. Messages after hours get an answer the next business morning.</p></div>
<div><h3>Where we are</h3><p class="soft">Based in Southaven, Mississippi. We do not have a storefront, we come to you.</p></div></div>'''
     + ask('contact', 'Send us a note', 'Only want a mowing price? <a href="/get-price/">See it in a minute</a>.', cities=ALL4, services=S, note='What’s going on with the yard? <em>(optional)</em>', done='A real person reads it and gets back to you, usually within 2 business hours on weekdays.', btn='Send it') + '</div></section>'
     + questions('Before you call.', [('How much is mowing?', f'Weekly mowing starts at {usd(M["small"][0])} per cut, by lawn size. <a href="/get-price/">See your price</a> without calling anyone.'), ('I am already a customer. Can I skip a week?', 'Yes. Text us at least 24 hours before your mow day.'), ('Something was not right with my last visit.', 'Call or text us. We come back within 24 hours and fix it at no charge.'), ('Do you work in Tennessee?', 'We mow in Germantown and Collierville. Everything else we do is in Southaven and Olive Branch, Mississippi.')]))

    # ---------- careers ----------
    yn = [('Yes', 'Yes'), ('No', 'No')]
    apply_ = f'''<div class="panel" data-at="ask"><form class="q" data-form="application" data-done="We read every one. If it looks like a fit, we call you." novalidate><h2 tabindex="-1">Apply</h2><p class="sub">Takes about three minutes. No resume needed.</p>
{who('job')}{field('job', 'phone', 'Phone', 'tel', 'tel', 'Add a 10-digit phone number', 'inputmode="tel"')}{field('job', 'email', 'Email', 'email', 'email', 'Add your email')}{field('job', 'town', 'City you live in', 'text', 'address-level2', 'Add your city')}
{pick('job', 'position', 'Job', [('Lawn Care Team Member', 'Lawn care team member'), ('Crew Lead', 'Crew lead or experienced technician'), ('Christmas Light Installer', 'Seasonal Christmas light installer'), ('Not sure', 'Not sure yet')], 'Pick a job')}
<div class="two">{pick('job', 'experience', 'Lawn care experience?', [('Yes', 'Yes'), ('Some', 'Some'), ('No', 'No')], 'Pick one')}{pick('job', 'license', 'Driver’s license?', yn, 'Pick one')}</div>
{pick('job', 'available', 'Can you start at 7 AM, Monday to Friday?', yn + [('Need to discuss', 'Need to talk about it')], 'Pick one')}
<div class="f"><label for="job-note">Why would you be good at this?</label><textarea id="job-note" name="note" rows="4" data-need="Tell us a little about yourself"></textarea></div>
<button class="btn go" type="submit">Send my application</button><p class="fine">We only use this to review your application and contact you about it.</p></form></div>'''
    page('careers', 'Lawn Care Jobs in Southaven, MS | Odyssey Lawn Care', 'Work with Odyssey Lawn Care in Southaven, MS. Lawn care team members, crew leads and seasonal Christmas light installers.',
     '<section class="band forest"><div class="wrap split" style="align-items:start"><div class="stack"><h1>Show up. Do it right. Move up.</h1><p class="soft" style="font-size:19px">We hire people who show up on time and care how the yard looks when they leave.</p>'
     + ticks(['7 AM start, Monday to Friday', 'Saturday only when weather backs us up', 'Lawn experience helps, but we can teach it', 'Based in Southaven']) + '</div>' + apply_ + '</div></section>'
     + band(head('The jobs.', 'We may not be hiring for every one today. Apply anyway and we will keep you in mind.') + three([('Lawn care team member', 'Mowing, trimming, edging, blowing off, cleanups and mulch on homes around town. Fine for a first job in lawn care.'), ('Crew lead', 'You run the route, keep the quality up and talk to customers. You need experience and a valid driver’s license.'), ('Christmas light installer', 'Seasonal, starting in November. You work on ladders and roofs, so careful beats fast.')]), 'white')
     + split(stack('What we ask of you.', 'None of it is complicated. All of it matters.'), ticks(['A ride to the shop every morning', 'Working outside in Mississippi heat', 'Following the safety and quality standards', 'Treating people’s homes with respect', 'A driver’s license for lead and driver jobs'], 'g'))
     + questions('Questions people ask.', [('Is it year-round?', 'It depends on the job and the season. Mowing runs mid-March through October, and lights run November into January. Ask us what is open now.'), ('Do I need my own equipment?', 'No. We supply the mowers and tools.'), ('Can I move up?', 'Yes. When we need a crew lead, we would rather it be someone who already knows how we work.')])
     + close('Think you would fit in?', 'Fill out the form or call and ask for a real answer.', 'Apply now'))

    # ---------- privacy: his current policy, word for word, with the lines marked "New" added ----------
    old = b.old_privacy
    new = lambda t: f'<li><b class="newline">New</b> {t}</li>'
    old = old.replace('<li>Scheduling, job, and billing history once you become a customer</li>', '<li>Scheduling, job, and billing history once you become a customer</li>' + new('If you book online, your card details. These go straight to Stripe, our payment processor. We never see or store the full card number'))
    old = old.replace('<li>Scheduling, job, and billing history once you become a customer</li>', '<li>Scheduling, job, and billing history once you become a customer</li>' + new('If you ask for a price, the size of your lot and its buildings, from public property records'))
    old = old.replace('<li>Accounting and payment processing providers</li>', '<li>Accounting and payment processing providers</li>' + new('Homeworks, our customer and scheduling system, and Stripe, which stores your card and processes payments'))
    page('privacy', 'Privacy Policy | Odyssey Lawn Care', 'How Odyssey Lawn Care LLC collects, uses and protects your information.',
     '<section class="band forest"><div class="wrap stack"><h1>Privacy policy</h1><p class="soft">Effective October 4, 2026. The three lines marked New would take effect when online booking opens.</p></div></section>' + f'<div class="band"><div class="wrap legaltext">{old}</div></div>')

    # ---------- terms, DRAFT ----------
    T = [
     ('What these terms cover', ['These terms cover mowing and weed control that you book on this website with Odyssey Lawn Care LLC. Any other work, like mulch, trimming or Christmas lights, follows the estimate you approve for it.', 'You agree to them when you press the button to book. You need to be 18 or older and allowed to order work at the address.']),
     ('Your price', ['Mowing is one flat price per cut, by lawn size and how often we come. It covers mowing, edging, trimming and blowing off. Weed control is one price per treatment, by lawn size.', 'We may change prices from time to time. If yours is going to change, we tell you at least 14 days ahead, and you can cancel before it does.']),
     ('Your lawn size', ['Your lawn size comes from public lot records, counting only the grass. We check it before the first visit. If it is a different size, we tell you the right price and wait for your yes. You are not charged for anything if you decide not to go ahead.', 'Lawns over 12,000 sq ft get a custom quote.']),
     ('The first cut', ['The flat price is for a lawn that has been kept up. If the grass is much taller than normal, we tell you what the first cut costs before we start. After that you pay your regular price.']),
     ('Your card', ['We need a card on file to book. Stripe, our payment processor, stores it. We do not see or keep the full number.', 'Nothing is charged when you book. When you book, you give us permission to charge that card after each finished visit or treatment, for the price we agreed on. You get a receipt by email. We do not charge for visits we did not do.', 'You can change your card or ask us to remove it anytime. Without a card on file, visits stop.']),
     ('If a payment does not go through', ['Payment is due when the work is done. If your card is declined, we contact you to fix it. If an invoice is still unpaid after 14 days, we pause service. If it is still unpaid after 42 days, we may send it to a collections agency.']),
     ('Skipping and cancelling', ['There is no contract, no minimum and no cancellation fee. You can cancel anytime by text, call or email.', 'To skip or cancel a visit, tell us at least 24 hours before your mow day. With less notice, the visit may still happen and be charged. You still owe for visits already finished.']),
     ('Schedule and weather', ['Mowing runs mid-March through October. You get a regular mow day. If rain or a breakdown moves it, we text you and come as soon as we can, usually within 24 to 48 hours.', 'Mowing starts again each spring without signing up again. We contact you before the first cut, and you can say no.']),
     ('Getting to the lawn', ['Leave gates unlocked on your mow day, keep pets inside, and move toys, hoses and furniture off the grass. If we cannot get to part of the lawn, we mow what we can reach and let you know.', 'Tell us about anything we might not see, like sprinkler heads, a pet fence or low wires.']),
     ('The Odyssey Promise', ['If you are not happy with a mow, tell us before your next one. We come back within 24 hours, weather permitting, and make it right at no charge.', 'If you are still not happy after that, we pay another local lawn company to finish that mow. There is no dollar limit. We agree with you on the company before they start, and we pay them directly.', 'For weed control, if something is not right, we come back and fix it at no charge.']),
     ('Weed control', ['We only offer weed control in Southaven and Olive Branch, Mississippi. You pay after each treatment and can pause or cancel anytime. Results depend on weather, watering and how the lawn is cared for, so we cannot promise a lawn with no weeds at all.']),
     ('The 10% bundle', ['When you have both mowing and weed control with us, you get 10% off both. If you stop one, the other goes back to its regular price from the next visit.']),
     ('If something gets damaged', ['Tell us right away and send a photo if you can. We look into it and work it out with you.']),
     ('Texts', ['When you send us your phone number, you agree to get texts from us about your quote and service. Message and data rates may apply. Reply STOP to stop them at any time. You can still book after you stop them.']),
     ('Changes to these terms', ['If we change these terms, we post the new ones here and tell current customers before they take effect.', f'Questions? Call or text {PHONE}, or email michael@odysseylawncarellc.com.'])]
    page('terms', 'Terms for Online Booking | Odyssey Lawn Care', 'The terms for booking mowing and weed control online with Odyssey Lawn Care.',
     '<section class="band forest"><div class="wrap stack"><h1>Booking terms</h1><p class="soft" style="font-size:19px">How pricing, your card, skipping and cancelling work.</p></div></section><div class="draft"><div class="wrap"><b>Draft for Mike to approve.</b> Not in effect. The choices I made for you are listed in <a href="/notes/">Notes for Mike</a>.</div></div>'
     + '<div class="band"><div class="wrap legaltext">' + ''.join(f'<h2>{h}</h2>' + ''.join(f'<p>{p}</p>' for p in ps) for h, ps in T) + '</div></div>')

    # ---------- 404 ----------
    page('404', 'Page Not Found | Odyssey Lawn Care', 'That page is not here.', '<section class="band forest"><div class="wrap stack"><h1>We mowed over that page.</h1><p class="soft" style="font-size:19px">It is not here anymore. These are.</p><div class="btns"><a class="btn go" href="/get-price/" data-price>Get my price</a><a class="btn line" href="/">Home</a><a class="btn line" href="/contact-us/">Contact us</a></div></div></section>')
