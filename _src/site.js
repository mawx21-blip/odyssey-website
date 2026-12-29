{
  const P = window.OdysseyPrice, $ = P.money, API = '__API__', PREVIEW = !API;   // API: the address of the bookings program, filled in by build.py. Empty means preview: the forms send nothing, anywhere
  const PHONE = '(662) 733-0133', ONE = document.querySelectorAll('.page').length > 1, TERMS = ONE ? '#terms' : '/terms/', PRICE = ONE ? '#get-price' : '/get-price/';
  const TEXTS = 'By submitting your phone number, you agree to start receiving texts from Odyssey Lawn Care about your quote and service. Message and data rates may apply. Reply STOP to opt out.';
  const TERMS_VERSION = '__TERMS__', MAIL = 'https://formspree.io/f/mbdqkonp', KEEP = 'odyssey_quote';
  const CITIES = { southaven: 'Southaven, MS', 'olive-branch': 'Olive Branch, MS', germantown: 'Germantown, TN', collierville: 'Collierville, TN' };
  const SIZES = P.SIZES, ART = { small: 40, medium: 66, large: 96, over: 100 }, size = () => SIZES[S.pick];
  const blank = () => ({ step: 1, first: '', last: '', phone: '', email: '', address: '', city: '', picked: false, manual: false, pick: '', service: 'both', plan: 'weekly', website: '', lawn: null, looking: false, errs: {} });
  let S = blank();
  const esc = t => String(t).replace(/[&<>"']/g, c => '&#' + c.charCodeAt(0) + ';');
  const tn = () => P.isTennessee(S.city, S.address);
  const svc = () => tn() ? 'mow' : S.service;   // Tennessee gets mowing only
  const cut = c => svc() === 'both' ? P.tenOff(c) : c;
  const mowing = () => svc() === 'weeds' ? 0 : cut(size()[S.plan]), weeds = () => svc() === 'mow' ? 0 : cut(size().fwc);
  const price = c => `${cut(c) !== c ? `<s>${$(c)}</s>` : ''}<span class="p">${$(cut(c))}</span>`;
  const often = () => S.plan === 'weekly' ? 'weekly' : 'every other week';

  // a lawn seen from above: house, drive and mowing stripes, bigger yard for bigger picks
  const lot = w => {
    const x = 60 - w / 2, h = 20 + w * .42, y = 32 - h / 2, n = Math.round(w / 8); let s = '';
    for (let i = 0; i < n; i++) s += `<rect x="${x + i * w / n}" y="${y}" width="${w / n + .3}" height="${h}" fill="${i % 2 ? '#8fc73e' : '#6fa32b'}"/>`;
    return `<svg viewBox="0 0 120 64" aria-hidden="true">${s}<rect x="63" y="32" width="7" height="${y + h - 32}" fill="#d9d2c3"/><path d="M48 22h24v13H48z" fill="#8a4a25"/><path d="M48 22h24l-5 6.5H53z" fill="#a95f33"/></svg>`;
  };
  const field = (u, k, label, type, auto, extra = '') => `<div class="f"><label for="${u}${k}">${label}</label><input id="${u}${k}" data-k="${k}" type="${type}" autocomplete="${auto}" value="${esc(S[k])}" ${extra} ${S.errs[k] ? `aria-invalid="true" aria-describedby="${u}${k}e"` : ''}>${S.errs[k] ? `<span class="err" id="${u}${k}e">${S.errs[k]}</span>` : ''}</div>`;

  // what they want a price for, and how big the lawn is
  const WANT = { mow: 'Mowing', weeds: 'Weed control' }, on = k => S.service === 'both' || S.service === k;
  const wants = () => tn() ? '<p class="sub">In Tennessee we offer mowing only.</p>' : `<div class="wants" role="group" aria-label="What you want a price for">${Object.entries(WANT).map(([k, n]) => `<button type="button" data-want="${k}" aria-pressed="${on(k)}"><i aria-hidden="true"></i><b>${n}</b></button>`).join('')}
      <p>${S.service === 'both' ? 'Both picked, so 10% is off each one.' : `Pick ${S.service === 'mow' ? 'weed control' : 'mowing'} too and take 10% off both.`}</p></div>`;
  const about = () => S.lawn.sqft.toLocaleString('en-US');
  const measured = () => `<div class="measured">${lot(ART[S.pick])}<p><b>About ${about()} sq ft of grass</b><span>${S.lawn.sample ? 'An example. The preview does not look up addresses.' : 'From public lot records: your lot, minus the buildings and a bit for the driveway.'}</span></p></div>`;

  // The address box. It fills itself in from public address records, and only an address in our cities goes through.
  const AREA = 'Southaven, Olive Branch, Germantown and Collierville';
  const address = u => S.picked ? `<div class="f"><span class="lab">Street address</span><div class="locked"><p><b>${esc(S.label)}</b><span>${esc(S.town)}</span></p><button class="back" type="button" data-act="unlock">Change</button></div></div>`
    : S.manual ? `${field(u, 'address', 'Street address', 'text', 'street-address')}
      <div class="f"><label for="${u}city">City</label><select id="${u}city" data-k="city" ${S.errs.city ? 'aria-invalid="true"' : ''}><option value="">Pick your city</option>${Object.entries(CITIES).map(([k, v]) => `<option value="${k}" ${S.city === k ? 'selected' : ''}>${v}</option>`).join('')}</select>${S.errs.city ? `<span class="err">${S.errs.city}</span>` : ''}</div>`
    : field(u, 'address', 'Street address', 'text', 'off', `role="combobox" aria-autocomplete="list" aria-expanded="false" aria-controls="${u}list" placeholder="House number and street"`).replace(/<\/div>$/, `<div class="found" id="${u}list" role="listbox" aria-label="Addresses" hidden></div></div>`);
  const squash = t => t.toUpperCase().replace(/[^A-Z0-9]/g, '');
  const books = {};   // house number -> the addresses that have it
  const houses = n => books[n] || (books[n] = fetch(API + '/houses/' + n, { signal: AbortSignal.timeout(8000) }).then(r => { if (!r.ok) throw new Error(r.status); return r.json(); }).catch(e => { delete books[n]; throw e; }));
  // [address, street without its ending, city, ZIP], the best match first
  const match = (rows, typed) => {
    const t = squash(typed.split(',')[0]), bare = squash(typed.split(',')[0].replace(/^\s*(n|s|e|w|north|south|east|west)\.?\s+(?=\S)/i, ''));
    const fits = (r, q) => {
      if (!q) return true;
      const all = squash(r[0].replace(/^\d+\s+/, '')), tail = all.slice(all.indexOf(r[1]) + r[1].length), left = q.slice(r[1].length);
      return r[1].startsWith(q) || (q.startsWith(r[1]) && (!tail || !left || left[0] === tail[0]));
    };
    const hits = rows.filter(r => fits(r, t) || fits(r, bare));
    return hits.sort((a, b) => !a[2] - !b[2] || a[1].length - b[1].length).slice(0, 6);
  };
  const sample = (n, rest) => [...Object.keys(CITIES), ''].map(c => [`${n} ${rest.split(',')[0].trim()}`, squash(rest.split(',')[0]), c, '']);

  const views = {
    1: (u, el) => `<h2 tabindex="-1">See your price in a minute</h2><p class="sub">No home visit and no sales call.</p>
      <div class="two">${field(u, 'first', 'First name', 'text', 'given-name')}${field(u, 'last', 'Last name', 'text', 'family-name')}</div>
      ${field(u, 'phone', 'Cell phone', 'tel', 'tel', 'inputmode="tel"')}
      <p class="fine consent">${TEXTS}</p>
      ${field(u, 'email', 'Email', 'email', 'email')}
      ${address(u)}
      <input class="hp" data-k="website" tabindex="-1" autocomplete="off" aria-hidden="true">
      <button class="btn go" data-act="price">Show my price</button>`,
    2: () => {
      if (S.looking) return `<h2 tabindex="-1">Measuring your lawn</h2><p class="sub" role="status">Checking the lot records for ${esc(S.address)}.</p><div class="scan">${lot(66)}</div>`;
      const v = svc(), mow = v !== 'weeds', fwc = v !== 'mow';
      return `<h2 tabindex="-1">${esc(S.first)}, here is your price</h2>
      ${measured()}${wants()}
      ${mow ? `<div class="plans" role="group" aria-label="How often we mow">
        <button type="button" class="plan w" data-plan="weekly" aria-pressed="${S.plan === 'weekly'}"><span class="best">Best price per cut</span><span class="n">Weekly</span>${price(size().weekly)}<small>per cut. The healthiest schedule for your grass.</small></button>
        <button type="button" class="plan" data-plan="biweekly" aria-pressed="${S.plan === 'biweekly'}"><span class="n">Every other week</span>${price(size().biweekly)}<small>per cut. Two weeks of growth takes longer to mow.</small></button>
      </div>` : ''}
      ${fwc ? `<div class="plans one"><div class="plan w"><span class="n">Weed control and fertilizer</span><span data-weed>${price(size().fwc)}</span><small>per treatment, eight a year for Bermuda and zoysia lawns. You pay after each one.</small></div></div>` : ''}
      <button class="btn go" data-act="book">${{ mow: `Book ${often()} at ${$(mowing())}`, weeds: `Book weed control at ${$(weeds())}`, both: 'Book both and save 10%' }[v]}</button>
      <p class="fine">One flat price for every ${size().name.toLowerCase()} lawn. If the size is off, we tell you before the first ${mow ? 'cut' : 'treatment'}.</p>
      <button class="back" data-act="1">Back to your details</button>`;
    },
    3: u => `<h2 tabindex="-1">Save a card to book</h2><p class="sub">Nothing is charged today. Your card is charged after each visit, and you can cancel anytime.</p>${summary()}
      ${okMail(S.email.trim()) && !S.errs.email ? `<p class="fine">Receipts go to ${esc(S.email)}.</p>` : field(u, 'email', 'Email for receipts', 'email', 'email')}
      ${PREVIEW ? '<div class="card"><b>Stripe’s card box goes here</b><span>The preview leaves it out and takes no card.</span></div>' : '<div class="cardbox" aria-busy="true"><p class="fine">Opening the card box.</p></div><p class="err" role="alert" hidden></p><p class="fine note">Your card goes straight to Stripe. We never see the number.</p>'}
      <button class="btn go" data-act="done">${PREVIEW ? `Book my ${{ mow: 'mowing', weeds: 'weed control', both: 'mowing and weed control' }[svc()]}` : 'Save my card and book'}</button><p class="fine">By booking you agree to our <a href="${TERMS}">booking terms</a>.</p><button class="back" data-act="2">Back to your price</button>`,
    4: () => `<h2 tabindex="-1">${S.first ? `You are on the list, ${esc(S.first)}` : 'You are on the list'}</h2><p class="sub">${PREVIEW ? 'In this preview nothing was sent, saved or charged.' : 'Your card is saved. Nothing was charged today.'}</p>${summary()}
      <ol class="ticks g"><li><span>We check the address and the lawn size.</span></li><li><span>We text you ${{ mow: 'your mow day', weeds: 'the date of your first treatment', both: 'your mow day and the date of your first treatment' }[svc()]}.</span></li><li><span>${svc() === 'weeds' ? '' : 'Mowing runs mid-March through October. '}No visit is charged until it is done.</span></li></ol>
      <button class="back" data-act="reset">Start over</button>`,
    5: () => `<h2 tabindex="-1">${S.lawn ? `${esc(S.first)}, your lawn gets a custom quote` : `Thanks, ${esc(S.first)}. We will size this one up`}</h2>
      <p>${S.lawn ? `Lot records show about ${about()} sq ft of grass. Over 12,000 sq ft, we price each lawn one at a time.` : 'This address is not in the lot records yet, so a real person will measure it.'} We will get back to you with a price, usually within 2 business hours.</p>
      <p class="fine">Want it sooner? Call or text <a href="tel:+16627330133">${PHONE}</a>. ${PREVIEW ? 'In this preview nothing was sent.' : ''}</p><button class="back" data-act="reset">Look up another address</button>`,
    7: () => !S.pick ? `<h2 tabindex="-1">We could not send that just now</h2><p>Your lawn needs a custom quote. Call or text <a href="tel:+16627330133">${PHONE}</a> and we will take it from here.</p><button class="back" data-act="2">Go back</button>` : `<h2 tabindex="-1">We need to finish this one with you</h2><p>Your card was not saved and nothing is booked yet. ${S.late ? 'We have your details and will get back to you, usually within 2 business hours.' : ''}</p><p>Call or text <a href="tel:+16627330133">${PHONE}</a> to finish now.</p><button class="back" data-act="2">Go back</button>`,
    8: () => `<h2 tabindex="-1">No card was saved</h2><p>Nothing is booked and nothing was charged. ${S.pick && S.first ? 'You can pick up where you left off.' : ''}</p>${S.pick && S.first ? '<button class="btn go" data-act="3">Try again</button>' : '<button class="btn go" data-act="reset">Get my price</button>'}<p class="fine">Rather talk to a real person? Call or text <a href="tel:+16627330133">${PHONE}</a>.</p>`,
    10: () => `<h2 tabindex="-1">We could not check your card yet</h2><p>If it saved, you are booked and we will text you. You do not need to do it again.</p><p>To check with us, call or text <a href="tel:+16627330133">${PHONE}</a>.</p>`,
    9: () => `<h2 tabindex="-1">Checking your card</h2><p>One moment. Keep this page open.</p>`
  };
  const summary = () => `<div class="sum">${mowing() ? `<div><span>${S.plan === 'weekly' ? 'Weekly' : 'Every other week'} mowing</span><b>${$(mowing())} per cut</b></div>` : ''}${weeds() ? `<div><span>Weed control, 8 a year</span><b>${$(weeds())} each</b></div>` : ''}<div><span>Lawn</span><b>${size().name}, ${size().range.toLowerCase()}</b></div>${S.address ? `<div><span>Where</span><b>${esc(S.picked ? S.address : S.address + ', ' + CITIES[S.city])}</b></div>` : ''}</div>`;

  // Where the visitor first came from (from PR 15): the first landing page and referrer are kept for the whole visit,
  // and a newer ad click replaces only the campaign fields. It rides along with every form as hidden values.
  const CAMPAIGN = ['utm_source', 'utm_medium', 'utm_campaign', 'utm_term', 'utm_content', 'gclid', 'fbclid'];
  const back = new URLSearchParams(location.search).get('booked');   // set when Stripe sends them back. Taken out of the address before anything records it
  if (back !== null) history.replaceState(null, '', location.pathname + location.hash);
  const attribution = (() => {
    const KEY = 'odyssey_attribution', q = new URLSearchParams(location.search); let a = {};
    try { const s = JSON.parse(sessionStorage.getItem(KEY) || '{}'); if (s && typeof s === 'object' && !Array.isArray(s)) a = s; } catch (_) {}
    if (CAMPAIGN.some(k => q.has(k))) { CAMPAIGN.forEach(k => { delete a[k]; if (q.get(k)) a[k] = q.get(k).slice(0, 300); }); }
    if (typeof a.landing_page !== 'string' || !a.landing_page) a.landing_page = (location.origin + location.pathname + location.search).slice(0, 1000);
    if (typeof a.referrer !== 'string') a.referrer = (document.referrer || '').slice(0, 1000);
    try { sessionStorage.setItem(KEY, JSON.stringify(a)); } catch (_) {}
    return a;
  })();
  // Every form ends here. The lead goes to the bookings program, which saves it. If that is down, or a
  // person has to answer it, it also goes out by email, the way the old site did. In a preview it stays in memory.
  const post = async (url, body) => {
    const r = await fetch(url, { method: 'POST', headers: { 'content-type': 'application/json', accept: 'application/json' }, body: JSON.stringify(body), signal: AbortSignal.timeout(25000) });
    const j = await r.json().catch(() => ({}));
    if (!r.ok) throw new Error(j.error || r.status);
    return j;
  };
  const mail = lead => { const { website, token, ...d } = lead; return post(MAIL, Object.assign({ _subject: `Website ${d.form}: ${[d.first, d.last].join(' ')}` }, d)); };
  const submit = async (form, el, data) => {
    const lead = Object.assign({ form, page: el.closest('.page').dataset.page }, data, attribution);
    if (PREVIEW) { window.OdysseyLastLead = lead; return { token: '' }; }
    if (lead.website) return { token: '' };   // only bots fill in the hidden box
    if (form === 'application') { await mail(lead); return { token: '' }; }
    const [saved, sent] = await Promise.allSettled([post(API + '/lead', lead), form === 'price' ? null : mail(lead)]);
    if (saved.status === 'fulfilled') return saved.value;
    if (form === 'price') await mail(lead); else if (sent.status === 'rejected') throw sent.reason;
    return { token: '' };
  };
  const quoteLead = extra => { const { step, errs, late, lawn, looking, picked, manual, label, town, where, ...d } = S; d.sms = 'yes'; if (lawn) d.measured = lawn.sqft + ' sq ft'; return Object.assign(d, { service: svc() }, extra); };
  let lead = Promise.resolve({ token: '' });   // the price lead, sent while they look at the price

  // Stripe's card box, on this page. If it cannot open, the button goes to Stripe's own page instead.
  let card = null;
  const stripeJs = () => window.Stripe ? Promise.resolve(window.Stripe) : new Promise((ok, no) => { const s = document.createElement('script'); s.src = 'https://js.stripe.com/endive/stripe.js'; s.onload = () => window.Stripe ? ok(window.Stripe) : no(); s.onerror = no; document.head.append(s); });
  const openCard = async el => {
    const box = el.querySelector('.cardbox'), b = el.querySelector('.btn.go'), mine = () => box.isConnected && S.step === 3; card = null; b.disabled = true;
    const away = () => { if (!mine()) return; card = null; box.remove(); el.querySelector('.note').textContent = 'Next you go to Stripe’s secure page to save the card. We never see the number.'; b.disabled = false; };
    const slow = setTimeout(away, 15000);
    try {
      const { token } = await lead, r = await post(API + '/card', { token });
      if (r.done) { clearTimeout(slow); if (mine()) finish(token, el); return; }
      if (!r.key) throw 0;
      const stripe = (await stripeJs())(r.key, r.account ? { stripeAccount: r.account } : {});
      if (!mine()) { clearTimeout(slow); return; }
      const css = getComputedStyle(document.documentElement), v = (n, or) => css.getPropertyValue(n).trim() || or;
      const elements = stripe.elements(Object.assign(r.secret ? { clientSecret: r.secret, customerSessionClientSecret: r.session } : { mode: 'setup', currency: 'usd', allowedPaymentMethodTypes: ['card'] },
        { appearance: { variables: { colorPrimary: v('--forest', '#123021'), colorText: v('--ink', '#17231b'), colorDanger: '#9b2c12', borderRadius: '10px', fontSizeBase: '16px' } } }));
      const e = elements.create('payment', { wallets: { applePay: 'never', googlePay: 'never', link: 'never' }, defaultValues: { billingDetails: { name: `${S.first} ${S.last}`.trim(), email: S.email.trim(), phone: S.phone, address: { country: 'US', postal_code: (/\b(3[89]\d{3})\s*$/.exec(S.address) || [])[1] || '' } } } });
      e.on('ready', () => { clearTimeout(slow); if (!mine()) return; card = { stripe, elements, secret: r.secret, token }; box.removeAttribute('aria-busy'); box.querySelectorAll('.fine').forEach(x => x.remove()); b.disabled = false; });
      e.on('loaderror', () => { clearTimeout(slow); away(); });
      const spot = document.createElement('div'); box.append(spot); e.mount(spot);
    } catch (_) { clearTimeout(slow); away(); }
  };
  const done = el => { try { sessionStorage.removeItem(KEEP); } catch (_) {} if (S.first) mail(Object.assign({ form: 'booking' }, quoteLead({ mowing: $(mowing()), weeds: $(weeds()) }), attribution)).catch(() => {}); go(4, el); };
  // ask whether the card saved
  const finish = async (token, el) => {
    go(9, el); let r = {};
    for (let i = 0; i < 5; i++) {
      r = await post(API + '/confirm', { token }).catch(() => ({}));
      if (r.booking) { S.service = r.booking.service; S.pick = r.booking.size; S.plan = r.booking.plan; }
      if (r.status === 'booked') { done(el); return; }
      if (r.status === 'again') break;
      await new Promise(next => setTimeout(next, 1500));
    }
    lead = Promise.resolve({ token }); go(r.status ? 8 : 10, el);
  };

  const widgets = [...document.querySelectorAll('.quote')];
  const draw = () => widgets.forEach((el, i) => {
    const pct = { 1: 20, 2: S.pick ? 65 : 45, 3: 85, 4: 100, 5: 100, 7: 85, 8: 85, 9: 90, 10: 90 }[S.step];
    el.innerHTML = `<div class="bar"><i style="width:${pct}%"></i></div><form class="q" novalidate>${views[S.step]('q' + i + '-', el)}</form>`;
  });
  const go = (step, el) => { S.step = step; draw(); const h = el.querySelector('h2'); h.focus({ preventScroll: true }); if (el.getBoundingClientRect().top < 0) el.scrollIntoView({ block: 'start' }); if (step === 3 && !PREVIEW) openCard(el); };
  const okMail = m => /^\S+@\S+\.\S{2,}$/.test(m);
  const check = step => {
    const e = {};
    if (step === 1) {
      if (!S.first.trim()) e.first = 'Add your first name';
      if (!S.last.trim()) e.last = 'Add your last name';
      if (S.phone.replace(/\D/g, '').replace(/^1/, '').length !== 10) e.phone = 'Add a 10-digit phone number';
      if (!okMail(S.email.trim())) e.email = S.email.trim() ? 'That email looks off' : 'Add your email';
      if (!/\d+\s+\S/.test(S.address)) e.address = 'Add your house number and street';
      else if (!S.picked && !S.manual) e.address = 'Pick your address from the list';
      if (S.manual && !S.city) e.city = 'Pick your city';
    } else if (!okMail(S.email.trim())) e.email = 'Add an email for your receipts';
    S.errs = e; return !Object.keys(e).length;
  };
  widgets.forEach(el => {
    const first = el.dataset.service || 'both';
    el.addEventListener('submit', ev => { ev.preventDefault(); const b = el.querySelector('.btn.go'); if (b) act(b.dataset.act); });
    el.addEventListener('input', ev => {
      const t = ev.target;
      if (!t.dataset.k) return;
      S[t.dataset.k] = t.value;
      if (t.getAttribute('role') === 'combobox') suggest(t);
    });
    // the list under the address box
    let list = [], at = -1;
    const box = () => el.querySelector('.found'), input = () => el.querySelector('[role=combobox]');
    const show = html => { const b = box(), i = input(); if (!b) return; b.innerHTML = html; b.hidden = !html; i.setAttribute('aria-expanded', !!html); i.removeAttribute('aria-activedescendant'); at = -1; };
    const suggest = async t => {
      const typed = t.value, m = /^\s*(\d{1,6})\s+(\S.*)$/.exec(typed); list = [];
      if (!m) { show(''); return; }
      let rows;
      try { rows = PREVIEW ? sample(m[1], m[2]) : await houses(+m[1]); } catch (_) { if (input() && input().value === typed) { S.manual = true; draw(); const c = el.querySelector('[data-k=address]'); c.focus(); c.setSelectionRange(typed.length, typed.length); } return; }
      if (!input() || input().value !== typed) return;   // they kept typing
      list = match(rows, m[2]);
      show(list.length ? list.map((r, i) => `<button type="button" role="option" aria-selected="false" tabindex="-1" id="${t.id}-${i}" data-row="${i}"><b>${esc(r[0])}</b><span>${r[2] ? CITIES[r[2]] + (r[3] ? ' ' + esc(r[3]) : '') : 'Outside our area'}</span></button>`).join('')
        : m[2].trim().length > 2 ? `<p role="status"><b>We can’t serve that address.</b> We work in ${AREA}. <button class="back" type="button" data-act="manual">It is in one of those cities</button></p>` : '');
    };
    const choose = r => {
      if (!r[2]) { list = []; show(`<p role="status"><b>We can’t serve that area right now.</b> We work in ${AREA}.</p>`); return false; }
      Object.assign(S, { picked: true, label: r[0], town: CITIES[r[2]] + (r[3] ? ' ' + r[3] : ''), address: `${r[0]}, ${CITIES[r[2]]}${r[3] ? ' ' + r[3] : ''}`, city: r[2] }); delete S.errs.address;
      draw(); const c = el.querySelector('[data-act=unlock]'); if (c) c.focus({ preventScroll: true }); return true;
    };
    el.addEventListener('keydown', ev => {
      if (ev.target.getAttribute('role') !== 'combobox' || !list.length) return;
      if (ev.key === 'Escape') { list = []; show(''); return; }
      if (ev.key === 'Enter') { ev.preventDefault(); if (at >= 0 || list.length === 1) choose(list[Math.max(at, 0)]); return; }
      if (ev.key !== 'ArrowDown' && ev.key !== 'ArrowUp') return;
      ev.preventDefault(); at = (at + (ev.key === 'ArrowDown' ? 1 : -1) + list.length) % list.length;
      box().querySelectorAll('[role=option]').forEach((o, i) => { o.setAttribute('aria-selected', i === at); if (i === at) { ev.target.setAttribute('aria-activedescendant', o.id); if (o.scrollIntoView) o.scrollIntoView({ block: 'nearest' }); } });
    });
    const wait = (on, text) => { const b = el.querySelector('.btn.go'); if (b) { b.disabled = on; if (on) b.textContent = text; } };
    const book = async () => {
      const shown = { mowing: mowing(), weeds: weeds() };
      if (PREVIEW) { submit('booking', el, quoteLead(shown)); go(4, el); return; }
      const c = card, label = 'Save my card and book', oops = m => { const p = el.querySelector('.err[role=alert]'); p.textContent = m || ''; p.hidden = !m; };
      if (c) {
        oops(''); wait(true, 'Saving your card');
        const bad = (await c.elements.submit()).error; if (bad) { wait(false); el.querySelector('.btn.go').textContent = label; if (bad.type !== 'validation_error') oops(bad.message); return; }
      } else wait(true, 'Opening the card page');
      try {
        let { token } = await lead;
        if (!token) ({ token } = await post(API + '/lead', Object.assign({ form: 'price', page: el.closest('.page').dataset.page }, quoteLead(), attribution)));
        const r = await post(API + '/book', { token, service: svc(), size: S.pick, plan: S.plan, email: S.email, terms: TERMS_VERSION, shown, here: !!c && !!c.secret });
        if (r.here) {
          try { sessionStorage.setItem(KEEP, JSON.stringify(S)); } catch (_) {}   // some banks send them away to approve it
          const { error } = await c.stripe.confirmSetup({ elements: c.elements, clientSecret: c.secret, confirmParams: { return_url: `${location.origin}${location.pathname}?booked=${token}` }, redirect: 'if_required' });
          if (error && error.code !== 'setup_intent_unexpected_state') { wait(false); el.querySelector('.btn.go').textContent = label; oops(error.message || 'That card did not save. Try again or use another card.'); return; }
          finish(token, el); return;
        }
        if (r.url && /^https:\/\//.test(r.url)) { try { sessionStorage.setItem(KEEP, JSON.stringify(S)); } catch (_) {} location.assign(r.url); return; }
        S.late = false;
      } catch (_) {
        S.late = await mail(Object.assign({ form: 'booking that did not finish' }, quoteLead({ mowing: $(shown.mowing), weeds: $(shown.weeds) }), attribution)).then(() => true, () => false);
      }
      go(7, el);
    };
    // How big is the lawn? It comes from public lot records. No size on record, or too big for a flat price, means a person quotes it.
    const measure = () => {
      const where = S.address + '|' + S.city; if (S.where === where && S.pick) return;
      Object.assign(S, { where, lawn: null, pick: '', looking: true });
      const got = l => {
        if (S.where !== where || !S.looking) return;
        S.lawn = l || null; S.looking = false; if (l && SIZES[l.size]) S.pick = l.size;
        if (S.step !== 2) return;
        if (S.pick) go(2, el); else act('hand');
      };
      if (PREVIEW) { S.looking = true; got(S.manual ? null : { sqft: 6200, size: 'medium', sample: true }); return; }
      Promise.race([post(API + '/lawn', { address: S.address, city: S.city }), new Promise((_, no) => setTimeout(no, 8000))]).then(r => got(r.lawn), () => got(null));
    };
    const act = a => {
      if (a === 'price') { if (!S.picked && list.length === 1 && !choose(list[0])) return; if (!check(1)) { draw(); el.querySelector('[aria-invalid]').focus(); return; } lead = submit('price', el, quoteLead()).catch(() => ({ token: '' })); S.step = 2; measure(); if (S.step === 2) go(2, el); }
      else if (a === 'unlock') { Object.assign(S, { picked: false, address: '', city: '' }); draw(); input().focus(); }
      else if (a === 'manual') { S.manual = true; draw(); el.querySelector('[data-k=city]').focus(); }
      else if (a === 'book') go(3, el);
      else if (a === 'done') { if (!check(3)) { draw(); el.querySelector('[aria-invalid]').focus(); return; } book(); }
      else if (a === 'hand') {
        if (PREVIEW) { submit('custom quote', el, quoteLead()); go(5, el); return; }
        el.querySelectorAll('button').forEach(b => { b.disabled = true; });
        submit('custom quote', el, quoteLead()).then(() => go(5, el), () => { S.late = false; go(7, el); });
      }
      else if (a === 'reset') { S = blank(); S.service = first; go(1, el); }
      else go(a === '2' && !S.pick ? 1 : +a, el);
    };
    el.addEventListener('click', ev => {
      const b = ev.target.closest('button'); if (!b) return; ev.preventDefault();
      if (b.dataset.row) choose(list[+b.dataset.row]);
      else if (b.dataset.want) { const k = b.dataset.want, other = k === 'mow' ? 'weeds' : 'mow'; S.service = !on(k) ? 'both' : on(other) ? other : k; draw(); el.querySelector(`[data-want=${k}]`).focus({ preventScroll: true }); }
      else if (b.dataset.plan) { S.plan = b.dataset.plan; draw(); el.querySelector(`[data-plan=${S.plan}]`).focus({ preventScroll: true }); }
      else if (b.dataset.act) act(b.dataset.act);
    });
  });
  // estimate, contact and job forms
  document.querySelectorAll('form[data-form]').forEach(f => {
    const say = (x, msg) => {
      const box = x.closest('.f'), id = x.id + '-e'; let e = box.querySelector('.err');
      if (!msg) { if (e) e.remove(); x.removeAttribute('aria-invalid'); x.removeAttribute('aria-describedby'); return; }
      if (!e) { e = document.createElement('span'); e.className = 'err'; e.id = id; box.append(e); }
      e.textContent = msg; x.setAttribute('aria-invalid', 'true'); x.setAttribute('aria-describedby', id);
    };
    const wrong = x => {
      const v = x.value.trim(), need = x.dataset.need;
      if (need && !v) return need;
      if (x.name === 'phone' && v.replace(/\D/g, '').replace(/^1/, '').length !== 10) return need;
      if (x.name === 'email' && v && !okMail(v)) return 'That email looks off';
      if (x.name === 'address' && !/\d+\s+\S/.test(v)) return need;
      return '';
    };
    const inputs = [...f.querySelectorAll('.f input,.f select,.f textarea')];
    f.addEventListener('input', ev => { if (ev.target.getAttribute('aria-invalid')) say(ev.target, wrong(ev.target)); });
    f.addEventListener('submit', ev => {
      ev.preventDefault(); inputs.forEach(x => say(x, wrong(x)));
      const bad = f.querySelector('[aria-invalid]'); if (bad) { bad.focus(); return; }
      const d = {}; new FormData(f).forEach((v, k) => { d[k] = v; });
      const est = f.dataset.form === 'estimate', mow = d.service === 'Lawn mowing', far = est && !mow && d.service !== 'Other' && P.isTennessee(d.city, d.address);
      const more = far ? `Right now we only mow in Germantown and Collierville. Everything else we do is in Southaven and Olive Branch, Mississippi. <a href="${PRICE}">See your mowing price</a>.`
        : est && d.city === 'other' ? 'We work in Southaven and Olive Branch, and mow in Germantown and Collierville. If you are close to one of them, we will tell you straight if we can get to you.'
        : mow ? `You can also <a href="${PRICE}">see your mowing price now</a>, without waiting on us.` : f.dataset.done;
      const thanks = () => { f.innerHTML = `<h2 tabindex="-1">${far ? 'We don’t do that in Tennessee yet' : `Thanks, ${esc(d.first)}`}</h2><p>${more}</p><p class="fine">In a hurry? Call or text <a href="tel:+16627330133">${PHONE}</a>. ${PREVIEW ? 'In this preview nothing was sent.' : ''}</p>`;
        const h = f.querySelector('h2'); h.focus({ preventScroll: true }); if (f.getBoundingClientRect().top < 0) f.scrollIntoView({ block: 'start' }); };
      if (PREVIEW) { submit(f.dataset.form, f, d); thanks(); return; }
      const b = f.querySelector('[type=submit]'), label = b.textContent; b.disabled = true; b.textContent = 'Sending';
      submit(f.dataset.form, f, d).then(thanks, () => {
        b.disabled = false; b.textContent = label;
        let m = f.querySelector('.lost'); if (!m) { m = document.createElement('p'); m.className = 'err lost'; m.setAttribute('role', 'alert'); b.after(m); }
        m.innerHTML = `That did not send. Try once more, or call or text <a href="tel:+16627330133">${PHONE}</a>.`;
      });
    });
  });
  // menus
  document.querySelectorAll('.burger').forEach(b => b.onclick = () => { const m = b.closest('.top').querySelector('.menu'); b.setAttribute('aria-expanded', m.classList.toggle('open')); });
  document.addEventListener('click', ev => document.querySelectorAll('.menu details[open]').forEach(d => { if (!d.contains(ev.target)) d.open = false; }));
  document.addEventListener('keydown', ev => { if (ev.key === 'Escape') document.querySelectorAll('.menu details[open]').forEach(d => { d.open = false; d.querySelector('summary').focus(); }); });

  let want = '';   // the service a "Get my price" link asked for
  // jump buttons, and "Get my price" goes to the quote on this page if there is one
  const reveal = n => n.scrollIntoView({ block: 'start' });
  document.addEventListener('click', ev => {
    const j = ev.target.closest('[data-jump]'); if (j) { const t = j.closest('.page').querySelector(`[data-at="${j.dataset.jump}"]`); reveal(t); const i = t.querySelector('input:not([type=hidden])'); if (i) i.focus({ preventScroll: true }); return; }
    const p = ev.target.closest('a[data-price]'); if (!p) return;
    want = p.dataset.price;
    const w = p.closest('.page').querySelector('.quote'); if (!w) { if (!ONE && want) p.href = PRICE + '?for=' + want; return; }
    ev.preventDefault(); if (p.dataset.price && S.step < 3) { S.service = p.dataset.price; draw(); }
    reveal(w); const i = w.querySelector('input,h2'); if (i) i.focus({ preventScroll: true });
  });

  // the one-file preview shows one page at a time by #name; the real site has one page per file
  const pages = [...document.querySelectorAll('.page')];
  if (pages.length > 1) {
    const show = () => {
      const k = location.hash.slice(1), p = pages.find(x => x.dataset.page === k) || pages[0];
      pages.forEach(x => { x.hidden = x !== p; });
      p.querySelectorAll('.menu').forEach(m => m.classList.remove('open'));
      document.documentElement.style.scrollBehavior = 'auto'; scrollTo(0, 0); document.documentElement.style.scrollBehavior = '';
      const c = p.querySelector('.quote'); if (S.step === 1 && c) { S.service = want || c.dataset.service || 'both'; } want = ''; draw();
    };
    addEventListener('hashchange', show); show();
  } else { const c = widgets[0]; if (c) { const q = new URLSearchParams(location.search).get('for'); S.service = WANT[q] || q === 'both' ? q : c.dataset.service || 'both'; } }
  const start = d => { if (d && d.S) S = Object.assign(blank(), d.S); draw(); };
  const hot = window.claude && window.claude.hot;
  if (hot && hot.snapshot) hot.snapshot(() => ({ S }));
  if (hot && hot.ready) hot.ready(start); else start(hot && hot.data);

  // back from Stripe: ask whether the card saved, and pick the quote back up either way
  if (!PREVIEW && back !== null && widgets[0]) (async () => {
    const el = widgets[0]; let old = {};
    try { old = JSON.parse(sessionStorage.getItem(KEEP) || '{}') || {}; } catch (_) {}
    S = Object.assign(blank(), old, { errs: {} }); finish(back, el); el.scrollIntoView({ block: 'start' });
  })();
}
