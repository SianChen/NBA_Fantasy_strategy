# GoatCounter → 儀表板資料。用法：python3 build_data.py <pay.json> <prev_pay.json> <outdir> <last_day> <read_label> <prev_label>
# pay.json 由 GoatCounter 頁面內 gcFetch 匯出（gc: gc_all.txt + gc_YYYY-MM-DD.txt；rep；tot；env）
import sys, re, json, collections, csv, os
def envparse(s):
    out = {}
    for m in re.finditer(r'(\.?\d+)% (.+?) ((?:\d{1,3})(?: \d{3})*)(?= \.?\d+%|$)', s):
        out[m.group(2)] = int(m.group(3).replace(' ', ''))
    return out
REFN = {'sianchen.github.io/NBA_Fantasy_strategy': '戰報首頁', 'sianchen.github.io/NBA_Fantasy_strategy/fatool.html': '撿人模擬頁', 'sianchen.github.io/NBA_Fantasy_strategy/en/index.html': '英文戰報',
        'sianchen.github.io/NBA_Fantasy_strategy/en/fatool.html': '英文撿人模擬', 'sianchen.github.io/NBA_Fantasy_strategy/index.html': '戰報首頁', '(unknown)': '(未知，多為直接開啟)'}
SN = {1: '叫爸爸', 2: '功夫', 3: 'YUMA', 4: 'OH', 5: 'CBC', 6: '啞唬', 7: '唐粉', 8: 'TWCA', 9: '金融', 10: '閃身步', 11: '波波', 12: '瑰骰'}
import datetime as _dt
def days_to(last):   # 2027/1/1：last 改成 ISO 日期，可跨年
    a = _dt.date(2026, 12, 2); z = _dt.date.fromisoformat(last)
    return [(a + _dt.timedelta(days=i)).isoformat() for i in range((z - a).days + 1)]
def lab_(d): return f'{int(d[5:7])}/{int(d[8:])}'
def build(PAY, last):
    F = PAY['gc']; DAYS = days_to(last)
    ENV = {e.split(' ')[0].lower(): e for e in PAY['env']}
    W = {}
    for g, key, ren in [('systems', 'systems', None), ('browsers', 'browsers', None), ('languages', 'languages', None), ('referrers', 'top', REFN)]:
        d = envparse(ENV[key].split(' ', 2 if key == 'top' else 1)[-1])
        if ren:
            d2 = collections.Counter()
            for k, v in d.items(): d2[ren.get(k, k)] += v
            d = dict(d2)
        W[g] = d
    A = F['gc_all.txt']; M = collections.Counter()
    for k, v in A.items():
        k2 = k[1:] if k.startswith('/') else k
        M[re.sub(r'^en/', '', k2)] += v
    R, FT = M['report'], M['fatool']; rows = []
    def add(group, key, label, n, base):
        rows.append({'group': group, 'key': key, 'label': label, 'n': n, 'base': base, 'pct': round(n / base * 100) if base else None})
    def sump(p): return sum(v for k, v in M.items() if k.startswith(p))
    add('kpi', 'report', '戰報造訪', R, R); add('kpi', 'fatool', '撿人模擬造訪', FT, FT)
    add('kpi', 'report_en', '英文版戰報造訪', A.get('/en/report', 0), R)
    add('kpi', 'perday', '戰報每日平均造訪', round(R / len(DAYS), 1), R)
    add('kpi', 'gofatool', '從戰報點進撿人模擬', M['report/go/fatool'], R)
    add('kpi', 'phone', '戰報手機造訪', M['report/device/phone'], R)
    add('kpi', 'min1', '停留 1 分鐘以上', M['report/time/60s'], R)
    add('kpi', 'half', '捲過半頁', M['report/scroll/50'], R)
    for s, lab in [('10s', '10 秒'), ('30s', '30 秒'), ('60s', '1 分鐘'), ('120s', '2 分鐘'), ('300s', '5 分鐘'), ('600s', '10 分鐘')]:
        add('time', s, '≥ ' + lab, M['report/time/' + s], R)
    for s in ['25', '50', '75', '100']: add('scroll', s, '捲到 ' + s + '%', M['report/scroll/' + s], R)
    SEC = [('today', '今日前 10', 0), ('week5', '本週即時戰況', 1), ('injuries', '傷兵', 1), ('advice', '給各隊的建議', 1), ('roster', '陣容與球員', 1), ('history', '歷史分析', 0), ('gm', '最佳 GM', 0), ('gmtrend', 'GM 每週走勢（12/21 新增）', 0), ('week4', '上週回顧', 0), ('standings', '戰績與運氣', 0), ('notes', '聯盟觀察', 0), ('teams', '各隊點評', 0), ('tiers', '戰力分級（收合）', 0), ('heat', '九類熱度表（收合）', 0), ('matrix', '對戰矩陣（收合）', 0), ('method', '計算方式', 0)]
    for k, lab, tall in SEC: add('section', k, lab + ('（長章節，被低估）' if tall else ''), M['report/view/' + k], R)
    FEAT = [('player', '球員卡預覽（滑過）', M['report/player-open/hover']), ('playertap', '球員卡（手機點開）', M['report/player-open/tap']),
            ('range', '期間切換（各章節）', sump('report/range/')), ('fold', '展開收合章節', sum(v for k, v in M.items() if k.startswith('report/fold/') and k.endswith('open'))),
            ('matrix', '自由配對選隊（模擬對戰）', sump('report/select/fm')), ('h2h', '對戰矩陣點格子', sump('report/matrix/')), ('injf', '傷兵篩選', sump('report/injury-filter/')), ('nav', '章節目錄跳轉', sump('report/nav/')),
            ('lang', '切換語言', sump('report/lang/')), ('toc', '手機目錄選單', sump('report/toc/')), ('out', '外連 Yahoo', sump('report/out/')), ('copy', '複製文字', sump('report/copy')), ('heatsort', '九類熱度表排序（12/18 新增）', sump('report/heat-sort/')),
            ('gmtrend', 'GM 走勢互動（12/21 新增）', sump('report/gmtrend/')), ('l7range', '近期表現期間切換（12/21 新增）', sump('report/range/roster-l7/'))]
    for k, lab, n in FEAT: add('feature', k, lab, n, R)
    for g, pfx, base, top in [('player', 'report/player/', R, 12), ('injf', 'report/injury-filter/', R, 13), ('pick', 'fatool/pick/', FT, 10), ('range', 'report/range/', R, 20)]:
        for k, v in sorted([(k[len(pfx):], v) for k, v in M.items() if k.startswith(pfx)], key=lambda x: (-x[1], x[0]))[:top]:
            add(g, k, k.replace('-', ' ').title() if g in ('player', 'pick') else k, v, base)
    for side, g in [('a', 'sim_left'), ('b', 'sim_right')]:
        mt = collections.Counter()
        for k, v in M.items():
            m = re.match(r'report/select/fm-' + side + r'/(\d+)$', k)
            if m: mt[int(m.group(1))] += v
        for t, v in mt.most_common(): add(g, str(t), SN[t], v, R)
    add('kpi', 'sim', '自由配對選隊次數', sump('report/select/fm'), R)
    add('kpi', 'h2h', '對戰矩陣點格子次數', sump('report/matrix/'), R)
    add('kpi', 'playersim', '球員卡→撿人模擬', sump('report/player-sim/'), R)
    add('kpi', 'playernosim', '球員卡上「不在可撿名單」', sump('report/player-nosim/'), R)
    for d in DAYS:
        D = F.get(f'gc_{d}.txt', {}); lab = lab_(d)
        add('simday', lab, lab, sum(v for k, v in D.items() if re.search(r'report/select/fm-[ab]/', k)), R)
        add('h2hday', lab, lab, sum(v for k, v in D.items() if re.search(r'report/matrix/', k)), R)
    mr = collections.Counter()
    for k, v in M.items():
        m = re.match(r'report/matrix/(\d+)v(\d+)$', k)
        if m: mr[int(m.group(1)) + 1] += v
    for t, v in mr.most_common(): add('h2hrow', str(t), SN[t], v, R)
    for k, lab, n in [('picks', '選撿進球員', sump('fatool/pick/')), ('suggest', '點前三建議', sump('fatool/suggest/')), ('period', '切統計期間', sump('fatool/period/')),
                      ('team', '換隊伍', sump('fatool/select/team/')), ('drop', '選要放掉的人', sump('fatool/select/drop/')), ('pos', '位置篩選', sump('fatool/pos/')), ('back', '回到戰報', M['fatool/go/report'])]:
        add('fatool', k, lab, n, FT)
    for g, pfx in [('device', 'report/device/'), ('theme', 'report/theme/')]:
        for k, v in sorted([(k[len(pfx):], v) for k, v in M.items() if k.startswith(pfx)], key=lambda x: -x[1]):
            add(g, k, {'phone': '手機', 'desktop': '桌機', 'dark': '深色', 'light': '淺色'}.get(k, k), v, R)
    for g in ['systems', 'browsers', 'languages', 'referrers']:
        tot = sum(W[g].values())
        for k, v in W[g].items(): add('env_' + g, k, k, v, tot)
    SUMS = {'range', 'fold', 'matrix', 'h2h', 'injf', 'nav', 'lang', 'toc', 'out', 'copy', 'heatsort', 'gmtrend', 'l7range'}
    for r in rows:
        if (r['group'] == 'feature' and r['key'] in SUMS) or r['group'] in ('fatool', 'player', 'pick', 'sim_left', 'sim_right', 'simday', 'h2hday', 'h2hrow', 'injf', 'range'):
            r['pct'] = None
    return rows, M, DAYS
if __name__ == '__main__':
    pay, ppay, out, last, readl, prevl = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5], sys.argv[6]
    PAY = json.load(open(pay)); PP = json.load(open(ppay))
    rows, M, DAYS = build(PAY, last)
    prow, OM, _ = build(PP, PP['tot'][-1][0])  # 上一版：同一套算法套在上一版的 GoatCounter 匯出
    OLD = {(r['group'], r['key']): r for r in prow}
    PFX = {'player': 'report/player/', 'injf': 'report/injury-filter/', 'pick': 'fatool/pick/', 'range': 'report/range/'}
    for r in rows:
        o = OLD.get((r['group'], r['key']))
        r['prev_n'] = o['n'] if o else 0; r['prev_pct'] = o['pct'] if o else None
        if r['group'] in PFX and not o: r['prev_n'] = OM.get(PFX[r['group']] + r['key'], 0)
        if r['group'] == 'kpi' and r['key'] == 'perday': r['prev_n'] = round(OM['report'] / len(days_to(PP['tot'][-1][0])), 1)
        r['dn'] = round(r['n'] - r['prev_n'], 1)
    os.makedirs(out, exist_ok=True)
    code = open(__file__).read()
    json.dump({'rows': rows, 'meta': [{'label': 'build_data.py', 'value': code, 'type': 'code', 'lang': 'python'},
               {'label': 'Input', 'value': f'GoatCounter fantasy-shit 儀表板：各路徑每日造訪（12/2–{lab_(last)}，{readl} 讀取，中英文合併）；系統、瀏覽器、語言、來源為同期間全站事件數。上一版（prev_n、prev_pct）是 {prevl}。'}]},
              open(f'{out}/metrics.json', 'w'), ensure_ascii=False)
    F = PAY['gc']; TOT = {d: (n, h) for d, n, h in PAY['tot']}
    def g(d, p): return F.get(f'gc_{d}.txt', {}).get(p, 0)
    with open(f'{out}/daily.csv', 'w', newline='') as f:
        w = csv.writer(f); w.writerow(['date', 'report', 'fatool', 'hits'])
        for d in DAYS: w.writerow([d, g(d, '/report') + g(d, '/en/report'), g(d, '/fatool') + g(d, '/en/fatool'), TOT.get(d, (0, [0]*24))[0]])
    hr = [0] * 24; ht = [0] * 24
    for d in DAYS:
        for p in ('/report', '/en/report'):
            for i, v in enumerate((PAY['rep'].get(d, {}).get(p) or [0, []])[1]): hr[i] += v
        for i, v in enumerate(TOT.get(d, (0, [0]*24))[1]): ht[i] += v
    with open(f'{out}/hourly.csv', 'w', newline='') as f:
        w = csv.writer(f); w.writerow(['hour', 'report', 'hits'])
        for i in range(24): w.writerow([i, hr[i], ht[i]])
    print(len(rows))
