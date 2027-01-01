// 完整收集（12/17 版）：12 隊陣容（本季、近 7 天）、本週對戰、可撿名單、交易、近 14/30 天、排名、單日數據。
// 用法：在已登入的 Yahoo 聯盟分頁執行；window.__DAYQ='YYYY-MM-DD'（台灣今天上午打完的美國日期）。
// 結果在 window.__CH（6 段）；搬資料：把換行換成 ' ¶ '，寫進 document.body.textContent，用 '.' 補到 66000 字，再 get_page_text。
window.__LOG = ['queued'];
setTimeout(async () => {
  const L = 67857, base = `/nba/${L}`;
  const DAYQ = window.__DAYQ;
  window.__LOG = []; window.__CH = null;
  const log = s => window.__LOG.push(s);
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  const get = async u => { await sleep(200); const r = await fetch(u, { credentials: 'include' }); return new DOMParser().parseFromString(await r.text(), 'text/html'); };
  const tx = c => (c ? c.textContent.replace(/\s+/g, ' ').trim() : '');
  const s11 = parts => { const s = parts.join(' ').replace(/\//g, ' ').trim(); return /(^| )-( |$)/.test(s) || !/\d/.test(s) ? null : s.split(' ').map(Number); };
  const f1 = a => a.map(v => v.toFixed(1)).join(' ');
  const kOf = tb => [...tb.querySelectorAll('thead th')].some(th => /Pos Rank/.test(th.textContent)) ? 1 : 0;
  const PID = {};
  const pid = a => { const m = (a && a.getAttribute('href') || '').match(/players\/(\d+)/); if (m) PID[tx(a)] = m[1]; };
  try {
    // 1/1：Yahoo 太平洋時間午夜（台灣 16:00）才換日；換日前近 7／14 天平均少昨天的比賽、單日名單是空的 → 停下來等
    const ek = ((await get(`${base}/6`)).documentElement.innerHTML.replace(/\\/g, '').match(/"editKey":"(\d{4}-\d\d-\d\d)"/) || [])[1];
    log('yahoo day ' + ek); if (!ek || ek <= DAYQ) throw new Error('Yahoo 還沒換日（' + ek + '），先不要抓');
    let T = '', Ls = '';
    for (let t = 1; t <= 12; t++) {
      const rows = [], l7 = [];
      for (const per of ['AS_2026', 'AL7']) {
        const d = await get(`${base}/${t}?stat1=S&stat2=${per}`);
        const tb = d.querySelector('#statTable0'); if (!tb) { log('no table ' + t); continue; }
        const k = kOf(tb);
        for (const r of tb.querySelectorAll('tbody tr')) {
          const x = [...r.cells]; const pi = x.findIndex(c => c.querySelector('a.name')); if (pi < 0) continue;
          const o = pi === 2 ? 0 : 1; const pc = x[pi]; const a = pc.querySelector('a.name'); pid(a);
          const st = s11([tx(x[10 + o + k]), tx(x[12 + o + k]), ...[14, 15, 16, 17, 18, 19, 20].map(j => tx(x[j + o + k]))]);
          const gp = +tx(x[3 + o]) || 0;
          if (per === 'AS_2026') {
            const [nba, pos] = tx(pc.querySelector('span.Fz-xxs:not(.ysf-player-status)')).split(' - ');
            const slot = (tx(x[0]).match(/^(PG|SG|G|SF|PF|F|C|Util|BN|IL\+|IL)/) || [, tx(x[0])])[1];
            rows.push([slot, tx(a), (nba || '') + ' ' + (pos || ''), tx(pc.querySelector('.ysf-player-status')), gp || '-', tx(x[5 + o]), tx(x[6 + o]), gp ? tx(x[9 + o + k]) : '-', st && gp ? f1(st) : '-'].join('|'));
          } else l7.push(gp && st ? `${gp}|${tx(x[9 + o + k])}|${f1(st)}` : '0|-|-');
        }
      }
      T += `T${t}\n` + rows.join('\n') + '\n'; Ls += `L${t}\n` + l7.join('\n') + '\n';
      log('roster ' + t + ' ' + rows.length);
    }
    const rost = T + Ls;
    const home = await get(`${base}`);
    const pairs = [...new Set([...home.querySelectorAll('a')].map(a => (a.getAttribute('href') || '').match(/matchup\?week=(\d+)&mid1=(\d+)&mid2=(\d+)/)).filter(Boolean).map(m => `${m[1]},${m[2]},${m[3]}`))];
    let mw = '', msc = '';
    for (const pr of pairs) {
      const [wk, a, b] = pr.split(',').map(Number);
      const d = await get(`${base}/matchup?week=${wk}&mid1=${a}&mid2=${b}`);
      const tb = [...d.querySelectorAll('table')].find(x => /FGM\/A/.test(x.textContent)); if (!tb) continue;
      const rows = [...tb.querySelectorAll('tbody tr')].map(r => [...r.cells].map(tx)).filter(r => r.length >= 12);
      const g = tx(d.body).match(/(\d+) Remaining (\d+)\/(\d+) Games Played (\d+)\/(\d+) Remaining (\d+)/);
      const st = r => [r[1], r[3], ...r.slice(5, 12)].join(' ');
      mw += `${a},${b}|${g ? g.slice(1).join(',') : ''}|${st(rows[0])}|${st(rows[1])}\n`;
      const wa = +rows[0][12], wb = +rows[1][12];
      msc += `${a},${b}|${wa}-${wb}-${9 - wa - wb}|${rows[0][0]}|${rows[1][0]}\n`;
    }
    log('matchups ' + mw.split('\n').length);
    async function plist(q, maxn) {
      const res = [];
      for (let c = 0; c < maxn; c += 25) {
        let d;
        for (let tr = 0; tr < 4; tr++) {
          d = await get(`${base}/players?${q}&count=${c}`);
          const tb0 = [...d.querySelectorAll('table')].find(x => /FGM\/A/.test(x.textContent)); if (!tb0) break;
          const rr = [...tb0.querySelectorAll('tbody tr')].map(r => [...r.cells]).filter(x => x.length >= 21);
          const k0 = kOf(tb0); if (rr.length === 0 || rr.some(x => /\d/.test(tx(x[15 + k0])))) break;
          log('retry'); await sleep(1500);
        }
        const tb = [...d.querySelectorAll('table')].find(x => /FGM\/A/.test(x.textContent)); if (!tb) break;
        const k = kOf(tb);
        let n = 0;
        for (const r of tb.querySelectorAll('tbody tr')) {
          const x = [...r.cells]; if (x.length < 21) continue; n++;
          const pc = x[2]; const a = pc.querySelector('a.name'); pid(a);
          const [nba, pos] = tx(pc.querySelector('span.Fz-xxs:not(.ysf-player-status)')).split(' - ');
          const rawp = [tx(x[10 + k]), tx(x[12 + k]), ...[14, 15, 16, 17, 18, 19, 20].map(i => tx(x[i + k]))].join(' ');
          res.push({ n: tx(a), tp: (nba || '') + ' ' + (pos || ''), st: tx(pc.querySelector('.ysf-player-status')), own: tx(x[4]), gp: +tx(x[5]) || 0, rk: tx(x[7]), pct: tx(x[8]), mpg: tx(x[9 + k]), raw: /\d/.test(rawp) && !/(^| )-( |$)/.test(rawp) ? rawp : null,
            s: s11([tx(x[10 + k]), tx(x[12 + k]), ...[14, 15, 16, 17, 18, 19, 20].map(i => tx(x[i + k]))]) });
        }
        if (n < 25) break;
      }
      return res;
    }
    const P = 'pos=P&sort=AR&sdir=1';
    const fs = await plist(`status=A&stat1=S_AS_2026&${P}`, 50);
    const f7 = await plist(`status=A&stat1=S_AL7&${P}`, 150);
    const f14 = await plist(`status=A&stat1=S_AL14&${P}`, 150);
    const ln = (k, p) => `${k}|${p.n}|${p.tp}|${p.st}|${p.own}|${p.gp}|${p.rk}|${p.pct}|${p.s ? p.s.join(' ') : '-'}`;
    const fa = fs.map(p => ln('S', p)).join('\n') + '\n' + f7.filter(p => p.gp >= 1).slice(0, 25).map(p => ln('L', p)).join('\n') + '\n';
    const m7 = Object.fromEntries(f7.map(p => [p.n, p])), m14 = Object.fromEntries(f14.map(p => [p.n, p]));
    const sv = p => p && p.gp >= 1 && p.s ? `${p.gp}|${p.s.join(' ')}` : '0|-';
    const names = [...new Set([...fs.map(p => p.n), ...f7.filter(p => p.gp >= 1).slice(0, 25).map(p => p.n)])];
    const faper = names.map(n => `${n}|${sv(m7[n])}|${sv(m14[n])}`).join('\n') + '\n';
    log('fa ' + fs.length + ' ' + f7.length + ' ' + f14.length);
    const d = await get(`${base}/transactions`);
    const txr = [...d.querySelectorAll('table tbody tr')].map(r => ' ' + tx(r)).filter(s => s.length > 10).slice(0, 25).join('\n') + '\n';
    const faN = new Set(names);
    let l30 = '';
    for (const stt of ['A', 'W']) { const L3 = await plist(`status=${stt}&stat1=S_AL30&${P}`, 300); for (const p of L3) if (faN.has(p.n) && p.gp >= 1 && p.s) l30 += `${p.n}|${p.gp}|${p.s.join(' ')}\n`; }
    log('l30');
    let perT = '';
    for (const [k, q] of [['14', 'S_AL14'], ['30', 'S_AL30']]) { const L2 = await plist(`status=T&stat1=${q}&${P}`, 300); for (const p of L2) perT += `${k}|${p.n}|${p.gp}|${p.raw || '-'}\n`; }
    let pown = '';   // 12/26：被持有球員全部的 Yahoo 排名與分鐘（近期表現最熱／最冷用；rkraw 只有前 175 名）
    for (const q of ['S_AL7', 'S_AL14', 'S_AL30']) { const L6 = await plist(`status=T&stat1=${q}&${P}`, 300); for (const p of L6) pown += `${q}|${p.n}|${p.gp}|${p.rk}|${p.mpg}|${p.raw || '-'}\n`; }
    log('perT');
    let rkr = '';
    for (const q of ['S_AL7', 'S_AL14', 'S_AL30', 'S_AS_2026']) { const L4 = await plist(`status=ALL&stat1=${q}&${P}`, q === 'S_AS_2026' ? 350 : 175); for (const p of L4) rkr += `${q}|${p.n}|${p.tp.replace(' ', ' - ')}|${p.st}|${p.own}|${p.gp}|${p.rk}|${p.mpg}|${p.raw || '-'}\n`; }
    log('rk');
    let day = '';
    try { const sD = `status=ALL&stat1=S_L&date=${DAYQ}&pos=P&sdir=1&sort=`; const mD = {}; for (const so of ['AR', 'NAME']) for (const p of await plist(sD + so, 750)) if (p.s && !mD[p.n]) mD[p.n] = p; const L5 = Object.values(mD); /* 12/29：兩種排序取聯集，防翻頁位移漏人 */ for (const p of L5) if (p.mpg && p.mpg !== '-' && p.mpg !== '0' && p.s) day += `${p.n}|${p.tp}|${p.st}|${p.own}|${p.mpg}|${p.s.join(' ')}\n`; } catch (e) { log('day failed ' + e.message); }
    log('day');
    const pids = Object.entries(PID).map(([n, i]) => `${i}|${n}`).join('\n') + '\n';
    const A = `@@FILE r23_rost.txt\n${rost}@@FILE r17_w7.txt\n${mw}@@FILE r17_score.txt\n${msc}@@FILE dayraw.txt\n${day}`;
    const B = `@@FILE fa.txt\n${fa}@@FILE fa_per.txt\n${faper}@@FILE txraw.txt\n${txr}@@FILE pids_new.txt\n${pids}@@FILE fa_l30.txt\n${l30}`;
    const half = rkr.lastIndexOf('\n', Math.floor(rkr.length / 2)) + 1;
    window.__CH = [A, B, `@@FILE per.txt\n${perT}`, `@@FILE pown.txt\n${pown}`, `@@FILE rkraw.txt\n${rkr.slice(0, half)}`, `@@FILE rkraw2.txt\n${rkr.slice(half)}`];
    window.__sh = k => { document.body.innerHTML = ''; document.body.textContent = ('---\n' + window.__CH[k] + '@@END').replace(/\n/g, ' ¶ ').padEnd(66000, '.'); return window.__CH[k].length; };
    log('done ' + window.__CH.map(c => c.length).join(','));
  } catch (e) { log('ERR ' + e.message); }
}, 0);
'started';
