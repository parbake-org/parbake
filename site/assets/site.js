{
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];

  // Label stacked table cells on phones.
  for (const c of $$('.stack td')) {
    let i = 0, p = c;
    while ((p = p.previousElementSibling)) i += p.colSpan;
    c.dataset.l = c.closest('table').rows[0].cells[i]?.textContent || '';
  }

  // Copy buttons: <button class="copy" data-copy="#id">
  for (const b of $$('.copy')) {
    b.addEventListener('click', async () => {
      const src = $(b.dataset.copy);
      try { await navigator.clipboard.writeText(src.innerText); b.textContent = 'Copied'; }
      catch { b.textContent = 'Select and copy'; }
      setTimeout(() => (b.textContent = 'Copy'), 1800);
    });
  }

  // Scale explorer: toggle rolls, update level and badge.
  const live = $('.tray.live');
  if (live) {
    const level = $('#level'), segs = $('#segs'), badgeN = $('#badge-n'), missing = $('#missing');
    const update = () => {
      const cells = $$('.cell', live);
      const on = cells.filter(c => c.classList.contains('met'));
      level.textContent = 'PB' + on.length;
      badgeN.textContent = on.length + '/10';
      segs.innerHTML = cells.map(c => `<i class="${c.classList.contains('met') ? 'on' : ''}"></i>`).join('');
      const off = cells.filter(c => !c.classList.contains('met')).map(c => c.textContent.trim());
      missing.textContent = off.length ? 'Not yet met: ' + off.join(', ') + '.' : 'All ten points met.';
    };
    for (const c of $$('.cell', live)) {
      c.addEventListener('click', () => {
        const met = c.classList.toggle('met');
        c.classList.toggle('par', !met);
        c.setAttribute('aria-pressed', String(met));
        update();
      });
    }
    // Start at the worked example: PB8 (Performant and Compliant not met).
    for (const id of ['performant', 'compliant']) $(`.cell[data-p="${id}"]`, live)?.click();
    update();
  }

  // Fit demo (Parbake Fit v0.1 formulas).
  const fit = $('#fit-demo');
  if (fit) {
    const W = { must: 3, should: 2, nice: 1 };
    const C = { covered: 1, adapt: 0.75, gap: 0, conflict: 0 };
    const ADAPT = { XS: [0.25, 0.5], S: [0.5, 1], M: [1, 3] };
    const GAP = { S: [1, 2], M: [2, 5], L: [5, 10], XL: [10, 20] };
    const ORDER = ['XS', 'S', 'M', 'L', 'XL'];
    const half = x => Math.floor(x * 2 + 0.5) / 2;
    const calc = () => {
      let num = 0, den = 0, musts = 0, ok = 0, lo = 0, hi = 0;
      const blocked = [];
      for (const tr of $$('tbody tr', fit)) {
        const pr = $('.pr', tr).value, cls = $('.cls', tr).value;
        let size = tr.dataset.size;
        den += W[pr]; num += W[pr] * C[cls];
        if (pr === 'must') { musts++; if (cls === 'covered' || cls === 'adapt') ok++; if (cls === 'conflict') blocked.push(tr.dataset.id); }
        let r = null;
        if (cls === 'adapt') r = ADAPT[ORDER.indexOf(size) > 2 ? 'M' : size];
        if (cls === 'gap') r = GAP[size === 'XS' ? 'S' : size];
        if (cls === 'conflict') r = GAP[ORDER[Math.min(Math.max(ORDER.indexOf(size), 1) + 1, 4)]];
        if (r) { lo += r[0]; hi += r[1]; }
      }
      const fitPct = den ? Math.round(100 * num / den) : 0;
      $('#r-fit').textContent = fitPct + '%';
      $('#r-must').textContent = ok + ' of ' + musts;
      $('#r-finish').textContent = half(lo * 1.25 + 0.5) + '–' + half(hi * 1.25 + 2) + ' days';
      const b = $('#r-blocked');
      b.textContent = blocked.length ? 'Blocked' : 'No';
      b.closest('div').classList.toggle('blocked', blocked.length > 0);
      $('#r-line').textContent = `PB8 · Fit ${fitPct}% · Finish ${$('#r-finish').textContent}` + (blocked.length ? ' · BLOCKED' : '');
    };
    fit.addEventListener('change', calc);
    calc();
  }
}
