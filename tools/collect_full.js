(async () => {
  const L = 67857, base = `/nba/${L}`;
  const DAYQ = window.__DAYQ || '2026-12-05';  // 單日：台灣今天上午打完的美國日期
  window.__LOG = []; window.__CH = null;
  const log = s => window.__LOG.push(s);
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  const get = async u => { await sleep(200); const r = await fetch(u, { credentials: 'include' }); return new DOMParser().parseFromString(await r.text(), 'text/html'); };
  const tx = c => (c ? c.textContent.replace(/\s+/g, ' ').trim() : '');
  const s11 = parts => { const s = parts.join(' ').replace(/\//g, ' ').trim(); return /(^| )-( |$)/.test(s) || !/\d/.test(s) ? null : s.split(' ').map(Number); };
  const f1 = a => a.map(v => v.toFixed(1)).join(' ');
  // 12/9 起 Yahoo 在表格多了 Pos Rank 欄，分鐘與九類欄位往右移一格；依表頭判斷位移
  const kOf = tb => [...tb.querySelectorAll('thead th')].some(th => /Pos Rank/.test(th.textContent)) ? 1 : 0;
  const PID = {};
  const pid = a => { const m = (a && a.getAttribute('href') || '').match(/players\/(\d+)/); if (m) PID[tx(a)] = m[1]; };
  try {
    // rosters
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
    // matchups
    // 配對一律從聯盟首頁的 matchup?week=&mid1=&mid2= 連結取得；/{team}/matchup 或 matchup?mid1= 只會回自己隊，不可用。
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
      // Yahoo 顯示的類別勝數（最後一欄）＋隊名，給 r17check.py 比對
      const wa = +rows[0][12], wb = +rows[1][12];
      msc += `${a},${b}|${wa}-${wb}-${9 - wa - wb}|${rows[0][0]}|${rows[1][0]}\n`;
    }
    log('matchups ' + mw.split('\n').length);
    // player lists
    async function plist(q, maxn, noP) {
      const res = [];
      for (let c = 0; c < maxn; c += 25) {
        // Yahoo 偶爾回傳整頁數據都是「-」的版本（12/6 遇到兩次），整頁失敗就重抓，最多 4 次
        let d;
        for (let tr = 0; tr < 4; tr++) {
          d = await get(`${base}/players?${q}&count=${c}`);
          const tb0 = [...d.querySelectorAll('table')].find(x => /FGM\/A/.test(x.textContent)); if (!tb0) break;
          const rr = [...tb0.querySelectorAll('tbody tr')].map(r => [...r.cells]).filter(x => x.length >= 21);
          const k0 = kOf(tb0); if (rr.length === 0 || rr.some(x => /\d/.test(tx(x[15 + k0])))) break;
          log('retry ' + q + ' ' + c); await sleep(1500);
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
    // transactions
    const d = await get(`${base}/transactions`);
    const txr = [...d.querySelectorAll('table tbody tr')].map(r => ' ' + tx(r)).filter(s => s.length > 10).slice(0, 25).join('\n') + '\n';
    const pids = Object.entries(PID).map(([n, i]) => `${i}|${n}`).join('\n') + '\n';
    // FA 近 30 天
    const faN = new Set(names);
    let l30 = '';
    for (const stt of ['A', 'W']) { const L3 = await plist(`status=${stt}&stat1=S_AL30&${P}`, 300); for (const p of L3) if (faN.has(p.n) && p.gp >= 1 && p.s) l30 += `${p.n}|${p.gp}|${p.s.join(' ')}\n`; }
    log('l30 ' + l30.split('\n').length);
    // 有人持有的球員 近 14/30 天
    let perT = '';
    for (const [k, q] of [['14', 'S_AL14'], ['30', 'S_AL30']]) { const L2 = await plist(`status=T&stat1=${q}&${P}`, 300); for (const p of L2) perT += `${k}|${p.n}|${p.gp}|${p.raw || '-'}\n`; }
    log('perT ' + perT.split('\n').length);
    // 全聯盟各期間（含自由球員）175 人
    let rkr = '';
    for (const q of ['S_AL7', 'S_AL14', 'S_AL30', 'S_AS_2026']) { const L4 = await plist(`status=ALL&stat1=${q}&${P}`, q === 'S_AS_2026' ? 350 : 175); /* 季榜抓到 350 名給傷兵前 40 用（derive.py 只把前 175 名寫進 rk 檔） */ for (const p of L4) rkr += `${q}|${p.n}|${p.tp.replace(' ', ' - ')}|${p.st}|${p.own}|${p.gp}|${p.rk}|${p.mpg}|${p.raw || '-'}\n`; }
    log('rk ' + rkr.split('\n').length);
    // 單日：一定要翻完全部頁數（約 700 人），只收當天有上場分鐘的球員。12/7 曾因只抓前 300 名而漏掉 Ace Bailey 等人。
    let day = '';
    if (!window.__SKIPDAY) { try { const L5 = await plist(`status=ALL&stat1=S_L&date=${DAYQ}&pos=P&sort=OR&sdir=1`, 750); for (const p of L5) if (p.mpg && p.mpg !== '-' && p.mpg !== '0' && p.s) day += `${p.n}|${p.tp}|${p.st}|${p.own}|${p.mpg}|${p.s.join(' ')}\n`; } catch (e) { log('day failed ' + e.message); } }  // 單日失敗不擋其他資料
    log('day ' + day.split('\n').length);
    const A = `@@FILE r23_rost.txt\n${rost}@@FILE r17_w7.txt\n${mw}@@FILE r17_score.txt\n${msc}`;
    const B = `@@FILE fa.txt\n${fa}@@FILE fa_per1206.txt\n${faper}@@FILE txraw.txt\n${txr}@@FILE pids_new.txt\n${pids}@@FILE fa_l30_1205.txt\n${l30}`;
    window.__CH = [A, B, `@@FILE per1206.txt\n${perT}`, `@@FILE rkraw.txt\n${rkr}`, `@@FILE dayraw.txt\n${day}`];
    let pre = document.getElementById('zz'); if (!pre) { const ar = document.createElement('article'); pre = document.createElement('pre'); pre.id = 'zz'; ar.appendChild(pre); document.body.prepend(ar); }
    log('done ' + A.length + ' ' + B.length);
  } catch (e) { log('ERR ' + e.message + ' ' + e.stack); }
})();
'started'
