// 出版前重讀（12/29 存檔）：12 隊陣容＋6 組對戰頁場次＋最新交易，一次一頁。跑完 body 是 '--- T1 …¶…@@END'，get_page_text 存檔後 python3 tools/lineup_diff.py <json> <RAW>
window.__RR = null;
(async () => {
  const base = '/nba/67857', sleep = ms => new Promise(r => setTimeout(r, ms)), tx = c => (c ? c.textContent.replace(/\s+/g, ' ').trim() : '');
  const get = async (u, ok) => { for (let k = 0; k < 8; k++) { await sleep(250 + k * 1500); const r = await fetch(u, { credentials: 'include' }); const d = new DOMParser().parseFromString(await r.text(), 'text/html'); if (r.ok && ok(d)) return d; } throw new Error('retry ' + u.slice(0, 30)); };
  const L = [];
  for (let t = 1; t <= 12; t++) {
    const d = await get(`${base}/${t}?stat1=S&stat2=AS_2026`, d => d.querySelector('#statTable0')), o = [];
    for (const r of d.querySelector('#statTable0').querySelectorAll('tbody tr')) {
      const pc = [...r.cells].find(c => c.querySelector('a.name')); if (!pc) continue;
      const s = (tx(r.cells[0]).match(/^(PG|SG|G|SF|PF|F|C|Util|BN|IL\+|IL)/) || [, tx(r.cells[0])])[1];
      o.push([s, tx(pc.querySelector('a.name')), tx(pc.querySelector('.ysf-player-status'))].join(':'));
    }
    L.push(`T${t} ${o.join(';')}`);
  }
  const home = await get(base, d => d.querySelector('a[href*="matchup?week="]'));
  const pairs = [...new Set([...home.querySelectorAll('a')].map(a => (a.getAttribute('href') || '').match(/matchup\?week=(\d+)&mid1=(\d+)&mid2=(\d+)/)).filter(Boolean).map(m => m.slice(1).join(',')))];
  for (const p of pairs) {
    const [w, a, b] = p.split(',');
    const d = await get(`${base}/matchup?week=${w}&mid1=${a}&mid2=${b}`, d => /Remaining/.test(d.body.textContent));
    const g = tx(d.body).match(/(\d+) Remaining (\d+)\/(\d+) Games Played (\d+)\/(\d+) Remaining (\d+)/);
    if (g) L.push(`${a},${b}|${g[1]},${g[2]},${g[3]},${g[4]},${g[5]},${g[6]}|`);
  }
  const x = await get(`${base}/transactions`, d => d.querySelector('table tbody tr'));
  [...x.querySelectorAll('table tbody tr')].map(tx).filter(s => s.length > 10).slice(0, 8).forEach(s => L.push('X ' + s));
  window.__RR = L.length;
  document.body.innerHTML = ''; document.body.textContent = ('--- ' + L.join(' ¶ ') + ' ¶ @@END').padEnd(52000, '.');
})().catch(e => window.__RR = 'ERR ' + e.message);
'started';
