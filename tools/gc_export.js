// GoatCounter 匯出（在 https://fantasy-shit.goatcounter.com/?period-start=2026-12-02&period-end=<E> 頁面用 javascript_tool 執行）
// 設定 window.__GC_S / window.__GC_E（YYYY-MM-DD）後執行；完成後 body 只剩 '{"gc"...}@@END'，用 get_page_text 存檔。
// 產出格式同 gcdash/v*/pay.json：gc（gc_all.txt＋gc_<日>.txt，日檔只留 build_data.py 用得到的路徑）、rep、tot、env。
(async () => {
  const S = window.__GC_S || '2026-12-02', E = window.__GC_E;
  // env 卡片（Top referrers / Browsers / Systems / Languages），整段期間
  // 12/30：小工具還在 Loading… 就讀會存到空殼，先等載完（最多 30 秒）
  for (let i = 0; i < 60 && [...document.querySelectorAll('div[data-widget]')].some(w => /Loading…/.test(w.innerText)); i++) await new Promise(r => setTimeout(r, 500));
  const env = [];
  for (const w of document.querySelectorAll('div[data-widget]')) {
    const t = w.innerText.replace(/\s+/g, ' ').trim();
    if (/^(Top referrers|Browsers|Systems|Languages) /.test(t) && !env.some(e => e.split(' ')[0] === t.split(' ')[0])) env.push(t.replace(/ ⚙️/, ''));
  }
  const all = {}, days = {}, rep = {}, tot = {};
  let n = 0;
  // 12/29：路徑超過約 700 條後 exclude 太長會「Failed to fetch」，改成每 5 天一段分開抓再相加
  for (let a = S; a <= E;) {
  const nx = new Date(a + 'T00:00:00Z'); nx.setUTCDate(nx.getUTCDate() + 4);
  const b = nx.toISOString().slice(0, 10) > E ? E : nx.toISOString().slice(0, 10);
  const ids = []; let more = true;
  while (more && n < 600) {
    n++;
    const j = await (await fetch(`/load-widget?widget=0&group=hour&max=10&period-start=${a}&period-end=${b}&exclude=${ids.join(',')}`)).json();
    const d = document.createElement('table'); d.innerHTML = j.html;
    const trs = [...d.querySelectorAll('tr[id]')];
    if (!trs.length) break;
    for (const tr of trs) {
      ids.push(tr.dataset.id);
      const p = tr.id, st = JSON.parse(tr.querySelector('[data-stats]').getAttribute('data-stats'));
      for (const s of st) {
        const h = s.hourly.concat(Array(24).fill(0)).slice(0, 24), c = h.reduce((a, b) => a + b, 0);
        if (!c || s.day < a || s.day > b) continue;
        all[p] = (all[p] || 0) + c;
        if (/^\/(en\/)?(report|fatool)$|report\/select\/fm-|report\/matrix\//.test(p)) (days[s.day] = days[s.day] || {})[p] = c;
        if (/^\/(en\/)?(report|fatool)$/.test(p)) (rep[s.day] = rep[s.day] || {})[p] = [c, h];
        const T = tot[s.day] = tot[s.day] || [0, Array(24).fill(0)];
        T[0] += c; h.forEach((v, i) => T[1][i] += v);
      }
    }
    more = j.more;
  }
  const n2 = new Date(b + 'T00:00:00Z'); n2.setUTCDate(n2.getUTCDate() + 1); a = n2.toISOString().slice(0, 10);
  }
  const gc = { 'gc_all.txt': all };
  for (const k of Object.keys(days).sort()) gc['gc_' + k + '.txt'] = days[k];
  const pay = { gc, rep, tot: Object.keys(tot).sort().map(k => [k, tot[k][0], tot[k][1]]), env };
  window.__pay = pay;
  document.body.innerText = JSON.stringify(pay) + '@@END';
  window.__GC_DONE = { pages: n, paths: Object.keys(all).length, hits: Object.values(all).reduce((a, b) => a + b, 0), env: env.length };
})();
