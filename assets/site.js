{
  const P = window.OdysseyPrice, $ = P.money, PREVIEW = true;   // PREVIEW: the form sends nothing, anywhere
  const PHONE = '(662) 733-0133', ONE = document.querySelectorAll('.page').length > 1, TERMS = ONE ? '#terms' : '/terms/', PRICE = ONE ? '#get-price' : '/get-price/';
  const CITIES = { southaven: 'Southaven, MS', 'olive-branch': 'Olive Branch, MS', germantown: 'Germantown, TN', collierville: 'Collierville, TN', other: 'Somewhere else' };
  const SIZES = P.SIZES, ART = { small: 40, medium: 66, large: 96 }, size = () => SIZES[S.pick];
  const blank = () => ({ step: 1, first: '', last: '', phone: '', email: '', address: '', city: '', sms: false, pick: '', bundle: false, plan: 'weekly', errs: {} });
  let S = blank();
  const esc = t => String(t).replace(/[&<>"']/g, c => '&#' + c.charCodeAt(0) + ';');
  const tn = () => P.isTennessee(S.city, S.address);
  const bundled = () => S.bundle && !tn();
  const cut = c => bundled() ? P.tenOff(c) : c;

  // a lawn seen from above: house, drive and mowing stripes, bigger yard for bigger picks
  const lot = w => {
    const x = 60 - w / 2, h = 20 + w * .42, y = 32 - h / 2, n = Math.round(w / 8); let s = '';
    for (let i = 0; i < n; i++) s += `<rect x="${x + i * w / n}" y="${y}" width="${w / n + .3}" height="${h}" fill="${i % 2 ? '#8fc73e' : '#6fa32b'}"/>`;
    return `<svg viewBox="0 0 120 64" aria-hidden="true">${s}<rect x="63" y="32" width="7" height="${y + h - 32}" fill="#d9d2c3"/><path d="M48 22h24v13H48z" fill="#8a4a25"/><path d="M48 22h24l-5 6.5H53z" fill="#a95f33"/></svg>`;
  };
  const field = (u, k, label, type, auto, extra = '') => `<div class="f"><label for="${u}${k}">${label}</label><input id="${u}${k}" data-k="${k}" type="${type}" autocomplete="${auto}" value="${esc(S[k])}" ${extra} ${S.errs[k] ? `aria-invalid="true" aria-describedby="${u}${k}e"` : ''}>${S.errs[k] ? `<span class="err" id="${u}${k}e">${S.errs[k]}</span>` : ''}</div>`;

  // the size buttons, shared by the mowing quote and the weed control quote
  const sizer = () => `<p class="sub">Count the grass only, not the house or driveway. A good guess is fine.</p>
      <div class="sizes">${Object.entries(SIZES).map(([k, v]) => `<button type="button" data-pick="${k}" aria-pressed="${S.pick === k}">${lot(ART[k])}<b>${v.name}</b><span>${v.range}</span></button>`).join('')}</div>
      <button class="bigger" type="button" data-act="hand"><b>Bigger than 12,000 sq ft?</b><span>Get a custom quote</span></button>`;
  const weed = () => { const f = size().fwc; return S.bundle ? `<s>${$(f)}</s> <b>${$(P.tenOff(f))}</b>` : `<b>${$(f)}</b>`; };

  const views = {
    1: (u, el) => `<h2 tabindex="-1">See your price in a minute</h2><p class="sub">No home visit and no sales call.</p>
      <div class="two">${field(u, 'first', 'First name', 'text', 'given-name')}${field(u, 'last', 'Last name', 'text', 'family-name')}</div>
      ${field(u, 'phone', 'Cell phone', 'tel', 'tel', 'inputmode="tel"')}
      ${field(u, 'email', 'Email <em>(optional)</em>', 'email', 'email')}
      ${field(u, 'address', 'Street address', 'text', 'street-address')}
      <div class="f"><label for="${u}city">City</label><select id="${u}city" data-k="city" ${S.errs.city ? 'aria-invalid="true"' : ''}><option value="">Pick your city</option>${Object.entries(CITIES).map(([k, v]) => `<option value="${k}" ${S.city === k ? 'selected' : ''}>${v}</option>`).join('')}</select>${S.errs.city ? `<span class="err">${S.errs.city}</span>` : ''}</div>
      <label class="agree"><input type="checkbox" id="${u}sms" data-k="sms" ${S.sms ? 'checked' : ''}><span>Optional: I agree to get texts from Odyssey Lawn Care about my quote and service. Message and data rates may apply. Reply STOP to opt out.</span></label>
      <button class="btn go" data-act="price">Show my price</button>`,
    2: () => {
      const has = !!S.pick, w = has && size().weekly, b = has && size().biweekly;
      const price = c => `${cut(c) !== c ? `<s>${$(c)}</s>` : ''}<span class="p">${$(cut(c))}</span>`;
      return `<h2 tabindex="-1">${has ? `${esc(S.first)}, here is your price` : `Thanks, ${esc(S.first)}. How big is your lawn?`}</h2>
      ${sizer()}
      ${has ? `<div class="plans" role="group" aria-label="How often we mow">
        <button type="button" class="plan w" data-plan="weekly" aria-pressed="${S.plan === 'weekly'}"><span class="best">Best price per cut</span><span class="n">Weekly</span>${price(w)}<small>per cut. The healthiest schedule for your grass.</small></button>
        <button type="button" class="plan" data-plan="biweekly" aria-pressed="${S.plan === 'biweekly'}"><span class="n">Every other week</span>${price(b)}<small>per cut. Two weeks of growth takes longer to mow.</small></button>
      </div>
      ${tn() ? '' : `<label class="add"><input type="checkbox" data-bundle ${S.bundle ? 'checked' : ''}><span><b>Add weed control and save 10%</b><br><span data-weed>${weed()}</span> per treatment for this size, eight a year. You pay after each one.</span></label>`}
      <button class="btn go" data-act="book">Book ${S.plan === 'weekly' ? 'weekly' : 'every other week'} at ${$(cut(S.plan === 'weekly' ? w : b))}</button>
      <p class="fine">One flat price for every ${size().name.toLowerCase()} lawn. If you picked the wrong size, we tell you before the first cut.</p>` : ''}
      ${tn() ? '' : '<button class="back" data-act="weeds">I only want weed control</button>'}
      <button class="back" data-act="1">Back to your details</button>`;
    },
    3: u => `<h2 tabindex="-1">Save a card to book</h2><p class="sub">Nothing is charged today. Your card is charged after each visit, and you can cancel anytime.</p>${summary()}
      ${field(u, 'email', 'Email for receipts', 'email', 'email')}
      <div class="card"><b>Secure card form goes here</b><span>Stripe would run this step. The preview takes no card.</span></div>
      <button class="btn go" data-act="done">Book my mowing</button><p class="fine">By booking you agree to our <a href="${TERMS}">booking terms</a>.</p><button class="back" data-act="2">Back to your price</button>`,
    4: () => `<h2 tabindex="-1">You are on the list, ${esc(S.first)}</h2><p class="sub">In this preview nothing was sent, saved or charged.</p>${summary()}
      <ol class="ticks g"><li><span>We check the address and the size you picked.</span></li><li><span>We text you your mow day.</span></li><li><span>Mowing runs mid-March through October. No visit is charged until it is done.</span></li></ol>
      <button class="back" data-act="reset">Start over</button>`,
    5: () => `<h2 tabindex="-1">Your lawn gets a custom quote</h2><p>Lawns over 12,000 sq ft are priced one at a time. We will look at ${S.address ? esc(S.address) : 'your address'} and get back to you, usually within 2 business hours.</p>
      <p class="fine">Want it sooner? Call or text <a href="tel:+16627330133">${PHONE}</a>. In this preview nothing was sent.</p><button class="back" data-act="2">Back to lawn size</button>`,
    7: () => `<h2 tabindex="-1">${S.pick ? 'Your weed control price' : 'Weed control: how big is your lawn?'}</h2>${sizer()}
      ${S.pick ? `<div class="plans one"><div class="plan w"><span class="n">Weed control and fertilizer</span><span class="p" data-solo>${$(size().fwc)}</span><small>per treatment, eight a year. Cancel anytime.</small></div></div>
      <p>We get back to you to set up the first treatment, usually within 2 business hours.</p>` : ''}
      <p class="fine">Mowing too? Book both and save 10%. In this preview nothing was sent.</p><button class="btn go" data-act="2">See mowing prices</button>`,
    6: () => `<h2 tabindex="-1">We may not mow there yet</h2><p>Right now we mow in Southaven, Olive Branch, Germantown and Collierville. If you are close to one of them, call or text <a href="tel:+16627330133">${PHONE}</a> and we will tell you straight.</p><button class="back" data-act="1">Back to your details</button>`
  };
  const summary = () => {
    const c = size()[S.plan];
    return `<div class="sum"><div><span>${S.plan === 'weekly' ? 'Weekly' : 'Every other week'} mowing</span><b>${$(cut(c))} per cut</b></div>${bundled() ? `<div><span>Weed control, 8 a year</span><b>${$(P.tenOff(size().fwc))} each</b></div>` : ''}<div><span>Lawn</span><b>${size().name}, ${size().range.toLowerCase()}</b></div><div><span>Where</span><b>${esc(S.address)}, ${CITIES[S.city]}</b></div></div>`;
  };

  // Where the visitor first came from (from PR 15): the first landing page and referrer are kept for the whole visit,
  // and a newer ad click replaces only the campaign fields. It rides along with every form as hidden values.
  const CAMPAIGN = ['utm_source', 'utm_medium', 'utm_campaign', 'utm_term', 'utm_content', 'gclid', 'fbclid'];
  const attribution = (() => {
    const KEY = 'odyssey_attribution', q = new URLSearchParams(location.search); let a = {};
    try { const s = JSON.parse(sessionStorage.getItem(KEY) || '{}'); if (s && typeof s === 'object' && !Array.isArray(s)) a = s; } catch (_) {}
    if (CAMPAIGN.some(k => q.has(k))) { CAMPAIGN.forEach(k => { delete a[k]; if (q.get(k)) a[k] = q.get(k).slice(0, 300); }); }
    if (typeof a.landing_page !== 'string' || !a.landing_page) a.landing_page = (location.origin + location.pathname + location.search).slice(0, 1000);
    if (typeof a.referrer !== 'string') a.referrer = (document.referrer || '').slice(0, 1000);
    try { sessionStorage.setItem(KEY, JSON.stringify(a)); } catch (_) {}
    return a;
  })();
  // Every form ends here. The live version sends `lead` to the Homeworks connection; the preview only keeps the last one in memory.
  const submit = (form, el, data) => {
    const lead = Object.assign({ form, page: el.closest('.page').dataset.page }, data, attribution);
    if (PREVIEW) { window.OdysseyLastLead = lead; return; }
    throw new Error('The form is not connected yet');
  };
  const quoteLead = extra => { const { step, errs, ...d } = S; return Object.assign(d, { bundle: bundled() }, extra); };

  const widgets = [...document.querySelectorAll('.quote')];
  const draw = () => widgets.forEach((el, i) => {
    const pct = { 1: 20, 2: S.pick ? 65 : 45, 3: 85, 4: 100, 5: 100, 6: 20, 7: 100 }[S.step];
    el.innerHTML = `<div class="bar"><i style="width:${pct}%"></i></div><form class="q" novalidate>${views[S.step]('q' + i + '-', el)}</form>`;
  });
  const go = (step, el) => { S.step = step; draw(); const h = el.querySelector('h2'); h.focus({ preventScroll: true }); if (el.getBoundingClientRect().top < 0) el.scrollIntoView({ block: 'start' }); };
  const okMail = m => /^\S+@\S+\.\S{2,}$/.test(m);
  const check = step => {
    const e = {};
    if (step === 1) {
      if (!S.first.trim()) e.first = 'Add your first name';
      if (!S.last.trim()) e.last = 'Add your last name';
      if (S.phone.replace(/\D/g, '').replace(/^1/, '').length !== 10) e.phone = 'Add a 10-digit phone number';
      if (S.email && !okMail(S.email)) e.email = 'That email looks off';
      if (!/\d+\s+\S/.test(S.address)) e.address = 'Add your house number and street';
      if (!S.city) e.city = 'Pick your city';
    } else if (!okMail(S.email)) e.email = 'Add an email for your receipts';
    S.errs = e; return !Object.keys(e).length;
  };
  widgets.forEach(el => {
    const home = el.dataset.city;
    el.addEventListener('submit', ev => { ev.preventDefault(); const b = el.querySelector('.btn.go'); if (b) act(b.dataset.act); });
    el.addEventListener('input', ev => {
      const t = ev.target;
      if (t.dataset.k) { S[t.dataset.k] = t.type === 'checkbox' ? t.checked : t.value; return; }
    });
    el.addEventListener('change', ev => {
      const t = ev.target;
      if ('bundle' in t.dataset) { S.bundle = t.checked; draw(); el.querySelector('[data-bundle]').focus(); }
    });
    const act = a => {
      if (a === 'price') { if (!check(1)) { draw(); el.querySelector('[aria-invalid]').focus(); return; } submit('price', el, quoteLead()); go(S.city === 'other' ? 6 : 2, el); }
      else if (a === 'book') go(3, el);
      else if (a === 'done') { if (!check(3)) { draw(); el.querySelector('[aria-invalid]').focus(); return; } submit('booking', el, quoteLead({ mowing: cut(size()[S.plan]), weeds: bundled() ? P.tenOff(size().fwc) : 0 })); go(4, el); }
      else if (a === 'hand') { submit('custom quote', el, quoteLead()); go(5, el); }
      else if (a === 'weeds') { submit('weed control', el, quoteLead()); go(7, el); }
      else if (a === 'reset') { S = blank(); S.city = home || ''; go(1, el); }
      else go(+a, el);
    };
    el.addEventListener('click', ev => {
      const b = ev.target.closest('button'); if (!b) return; ev.preventDefault();
      if (b.dataset.pick) { S.pick = b.dataset.pick; draw(); el.querySelector(`[data-pick=${S.pick}]`).focus({ preventScroll: true }); el.querySelector('.plans').scrollIntoView({ block: 'nearest' }); }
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
      const d = {}; new FormData(f).forEach((v, k) => { d[k] = v; }); submit(f.dataset.form, f, d);
      const est = f.dataset.form === 'estimate', mow = d.service === 'Lawn mowing', far = est && !mow && d.service !== 'Other' && P.isTennessee(d.city, d.address);
      const more = far ? `Right now we only mow in Germantown and Collierville. Everything else we do is in Southaven and Olive Branch, Mississippi. <a href="${PRICE}">See your mowing price</a>.`
        : est && d.city === 'other' ? 'We work in Southaven and Olive Branch, and mow in Germantown and Collierville. If you are close to one of them, we will tell you straight if we can get to you.'
        : mow ? `You can also <a href="${PRICE}">see your mowing price now</a>, without waiting on us.` : f.dataset.done;
      f.innerHTML = `<h2 tabindex="-1">${far ? 'We don’t do that in Tennessee yet' : `Thanks, ${esc(d.first)}`}</h2><p>${more}</p><p class="fine">In a hurry? Call or text <a href="tel:+16627330133">${PHONE}</a>. In this preview nothing was sent.</p>`;
      const h = f.querySelector('h2'); h.focus({ preventScroll: true }); if (f.getBoundingClientRect().top < 0) f.scrollIntoView({ block: 'start' });
    });
  });
  // menus
  document.querySelectorAll('.burger').forEach(b => b.onclick = () => { const m = b.closest('.top').querySelector('.menu'); b.setAttribute('aria-expanded', m.classList.toggle('open')); });
  document.addEventListener('click', ev => document.querySelectorAll('.menu details[open]').forEach(d => { if (!d.contains(ev.target)) d.open = false; }));
  document.addEventListener('keydown', ev => { if (ev.key === 'Escape') document.querySelectorAll('.menu details[open]').forEach(d => { d.open = false; d.querySelector('summary').focus(); }); });

  // jump buttons, and "Get my price" goes to the quote on this page if there is one
  const reveal = n => n.scrollIntoView({ block: 'start' });
  document.addEventListener('click', ev => {
    const j = ev.target.closest('[data-jump]'); if (j) { const t = j.closest('.page').querySelector(`[data-at="${j.dataset.jump}"]`); reveal(t); const i = t.querySelector('input:not([type=hidden])'); if (i) i.focus({ preventScroll: true }); return; }
    const p = ev.target.closest('a[data-price]'); if (!p) return;
    const w = p.closest('.page').querySelector('.quote'); if (!w) return;
    ev.preventDefault(); if (p.dataset.price === 'bundle') { S.bundle = true; draw(); }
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
      const c = p.querySelector('.quote'); if (S.step === 1 && c && c.dataset.city) S.city = c.dataset.city; draw();
    };
    addEventListener('hashchange', show); show();
  } else { const c = widgets[0]; if (c && c.dataset.city) S.city = c.dataset.city; }
  const start = d => { if (d && d.S) S = Object.assign(blank(), d.S); draw(); };
  const hot = window.claude && window.claude.hot;
  if (hot && hot.snapshot) hot.snapshot(() => ({ S }));
  if (hot && hot.ready) hot.ready(start); else start(hot && hot.data);
}
