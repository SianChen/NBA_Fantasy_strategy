// 逐日球員數據（Yahoo S_D）慢速抓取：只抓 data/gamelog 還沒有的美國日期，一次一頁、每頁間隔 1.2 秒，遇到 999 限流停 10 分鐘再試
// 用法：在已登入的 Yahoo 聯盟分頁執行；window.__GLDAYS = ['2026-12-13', ...]（缺的日期）。結果在 window.__GD[day]，每行 球員|分鐘|FGM/A|FTM/A|3PTM|PTS|REB|AST|ST|BLK|TO
window.__GD = window.__GD || {}; window.__GDP = { state: 'run', pages: 0, days: 0, blocked: 0 };
(async () => {
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  const tx = c => (c ? c.textContent.replace(/\s+/g, ' ').trim() : '');
  async function get(u) { for (;;) { const r = await fetch(u, { credentials: 'include' }); if (r.status === 999) { window.__GDP.state = 'wait999'; window.__GDP.blocked++; await sleep(600000); continue; } window.__GDP.state = 'run'; return await r.text(); } }
  for (const day of (window.__GLDAYS || [])) {
    const out = [], seen = new Set();
    for (let c = 0; c < 775; c += 25) {
      await sleep(1200);
      const d = new DOMParser().parseFromString(await get(`/nba/67857/players?status=ALL&pos=P&stat1=S_D&date=${day}&sort=OR&sdir=1&count=${c}`), 'text/html');
      window.__GDP.pages++;
      const tb = [...d.querySelectorAll('table')].find(x => /FGM\/A/.test(x.textContent)); if (!tb) break;
      const H = [...tb.querySelectorAll('thead tr:last-child th')].map(t => t.textContent.trim());
      const iGP = H.indexOf('GP*'), iMIN = H.indexOf('MIN*'), iFG = H.indexOf('FGM/A*'), iFT = H.indexOf('FTM/A*'), i3 = H.indexOf('3PTM');
      const rows = [...tb.querySelectorAll('tbody tr')].map(r => [...r.cells]).filter(x => x.length >= 20);
      for (const x of rows) { const a = x[2].querySelector('a.name'); if (!a) continue; const n = tx(a); if (seen.has(n) || tx(x[iGP]) !== '1') continue; seen.add(n);
        out.push([n, tx(x[iMIN]), tx(x[iFG]), tx(x[iFT]), ...[0, 1, 2, 3, 4, 5, 6].map(j => tx(x[i3 + j]))].join('|')); }
      if (rows.length < 25) break;
    }
    window.__GD[day] = out.join('\n'); window.__GDP.days++;
  }
  window.__GDP.state = 'done';
})();
