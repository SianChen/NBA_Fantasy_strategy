# 週報驗證（12/20 重建；12/17 容器重置時舊的 verify／selftest／r17check 遺失、一直沒補）
# 用法：source gen/envXXXX.sh; python3 gen/verify.py [index.html 路徑]
# 每抓到一個錯，就在這裡加一項對應檢查（使用者 12/20 規則）。
import json,re,os,sys,html,subprocess,hashlib,itertools,datetime
sys.path.insert(0,os.path.dirname(__file__)); from model import probs,cv
ROOT=os.path.join(os.path.dirname(__file__),'..')
P=sys.argv[1] if len(sys.argv)>1 else ROOT+'/index.html'
S=open(P).read(); D=json.load(open(ROOT+'/data/live_D.json'))
TN={'叫爸爸':1,'功夫':2,'YUMA':3,'OH':4,'CBC':5,'啞唬':6,'唐粉':7,'TWCA':8,'金融':9,'閃身步':10,'波波':11,'瑰骰':12}
SN={v:k for k,v in TN.items()}
ERR=[]
def bad(k,m): ERR.append(f'[{k}] {m}')
def txt(h): return html.unescape(re.sub(r'<[^>]+>','',h))
def sec(id_):
    a=S.find(f'id="{id_}"'); b=S.find('<section class="sec"',a+10); return S[a:b if b>0 else len(S)]
T={int(k):v for k,v in D['t'].items()}
PW={t:probs(T[t],T[T[t]['op']],D) for t in T}

# 1. 頁面內嵌 const D 必須等於 data/live_D.json（自由配對卡用它算）
m=re.search(r'const D=(\{"t".*?\});\n',S)
if not m or json.loads(m.group(1))!=D: bad(1,'頁面內嵌 const D 和 data/live_D.json 不同')

# 2. 六張對戰卡：勝率、比分、剩餘場次都要等於模型重算（12/20 事故：卡片停在前一版）
w5=sec('week5'); arts=re.findall(r'<article class="w3">(.*?)</article>',w5,re.S)
if len(arts)!=6: bad(2,f'對戰卡 {len(arts)} 張，應為 6')
for a in arts:
    ids=[int(x) for x in re.findall(r'class="tm tm(\d+)"',a)[:2]]
    big=re.findall(r'<b class="num w3big">(.*?)</b>',a)
    pl=int(re.sub(r'\D','',txt(big[0]))); sc=txt(big[1])
    rem=[int(x) for x in re.findall(r'剩 (\d+)</span>',a)]
    r=PW[ids[0]]; want=f"{r['w']}-{r['l']}"+(f"-{r['t']}" if r['t'] else '')
    if abs(pl-r['pw']*100)>0.51: bad(2,f'{SN[ids[0]]} 對 {SN[ids[1]]} 卡片勝率 {pl}%，模型 {r["pw"]*100:.1f}%')
    if sc!=want: bad(2,f'{SN[ids[0]]} 卡片比分 {sc}，資料 {want}')
    if rem!=[T[ids[0]]['rem'],T[ids[1]]['rem']]: bad(2,f'{SN[ids[0]]} 卡片剩餘場次 {rem}，資料 {[T[ids[0]]["rem"],T[ids[1]]["rem"]]}')

# 2b. 12/28 事故 28：開打前（全部 0）卡片不能有名次；GM 說明換週版不能寫「變動都來自陣容、異動和紀律」
if all(abs(v)<1e-9 for t in T for v in T[t]['sa']):
    if any(any(T[t]['rk']) for t in T) or re.search(r'<table class="w3s">(?:(?!</table>).)*?第 \d+</small>',w5,re.S): bad(2,'開打前對戰卡不該有本週名次')
    if '這版的變動都來自陣容、異動和紀律' in S: bad(2,'換週版 GM 說明還寫「變動都來自陣容、異動和紀律」')

# 3. 戰況重點：「<b>A 對 B</b>（A N%）」與「A 對 B 5-4，A N%」、剩 X 對 Y 場
ul=re.search(r'<ul class="highlights">(.*?)</ul>',w5,re.S).group(1)
for li in re.findall(r'<li>(.*?)</li>',ul,re.S):
    t=txt(li)
    for A,B,C,N in re.findall(r'(\S+?) 對 (\S+?)（(\S+?) ([\d.]+)%）',t)+[(a,b,c,n) for a,b,_,c,n in re.findall(r'(\S+?) 對 (\S+?) (\d-\d(?:-\d)?)，(\S+?) ([\d.]+)%',t)]:
        if A in TN and C in TN:
            v=PW[TN[C]]['pw']*100
            if abs(float(N)-v)>(0.06 if '.' in N else 0.51): bad(3,f'戰況重點 {A} 對 {B}：寫 {C} {N}%，模型 {v:.1f}%')
    for A,B in re.findall(r'(\S{1,4}) 對 (\S{1,4})（',t):
        if A in TN and B in TN:
            m2=re.search(r'剩 (\d+) 對 (\d+) 場',t)
            if m2 and [int(m2.group(1)),int(m2.group(2))]!=[T[TN[A]]['rem'],T[TN[B]]['rem']]: bad(3,f'{A} 對 {B} 剩餘場次寫 {m2.group(0)}，資料 {T[TN[A]]["rem"]} 對 {T[TN[B]]["rem"]}')

# 4. 轉播：280–320 字、每隊最多一次、和 meta／og 描述一致
bc=txt(re.search(r'<aside class="bcast".*?<p>(.*?)</p>',S,re.S).group(1))
if not 280<=len(bc)<=320: bad(4,f'轉播 {len(bc)} 字')
for n in TN:
    if bc.count(n)>1: bad(4,f'轉播裡 {n} 出現 {bc.count(n)} 次')
for k in ['name="description"','property="og:description"']:
    m=re.search(r'<meta '+k+r' content="([^"]*)"',S)
    if not m or html.unescape(m.group(1))!=bc: bad(4,f'{k} 和轉播不一致')

# 5. 本週實力排行：兩張表的數值要等於重算（目前累計 sa、預估終值 f；平手 0.5）
def score(key):
    V={t:cv(T[t][key]) for t in T}
    return {t:sum((1 if d>1e-9 else .5 if abs(d)<=1e-9 else 0) for o in T if o!=t for i in range(9) for d in [(V[t][i]-V[o][i])*(-1 if i==8 else 1)])/(len(T)-1) for t in T}
pw2=re.search(r'<div class="pow2".*?<!--/power8-->',S,re.S)
if not pw2: bad(5,'找不到本週實力排行')
else:
    blocks=re.findall(r'<section class="power" data-k="(sa|f)">.*?<ol>(.*?)</ol>',pw2.group(0),re.S)
    if not any(k=='f' for k,_ in blocks): bad(5,'本週實力排行缺預估終值')
    for key,blk in blocks:
        want=score(key)
        for tid,v in re.findall(r'class="tm tm(\d+)".*?<b class="num">([\d.]+)</b>',blk):
            if abs(float(v)-want[int(tid)])>0.006: bad(5,f'實力排行（{key}）{SN[int(tid)]} {v}，重算 {want[int(tid)]:.2f}')

# 6. 異動評比：卡片小標必須全部手寫、彼此不同、不像，且不能沿用上一版
mv=S[S.find('id="moves"'):S.find('</section>',S.find('id="moves"'))]
st=[html.unescape(x) for x in re.findall(r'<span class="mvsty">(.*?)</span>',mv)]
cards=len(re.findall(r'<article class="mv (?!idle)',mv))
if len(st)!=cards: bad(6,f'異動卡 {cards} 張，小標只有 {len(st)} 個')
AUTO=re.compile(r'送走 .+ 送對|的代價$|個過客$|^小賺$|^小虧$|^打平$|^撿到 \S+$|^還沒上場$|^只丟不撿$|^交易還沒開打$')
for x in st:
    if AUTO.search(x): bad(6,f'異動小標是自動模板：「{x}」')
for x,n in __import__('collections').Counter(st).items():
    if n>1: bad(6,f'異動小標重複 {n} 次：「{x}」')
def grams(x): x=re.sub(r'[\d.+−\-]+','#',x); return {x[i:i+2] for i in range(len(x)-1)}-{'##'}
for a,b in itertools.combinations(st,2):
    ga,gb=grams(a),grams(b)
    if ga and gb and len(ga&gb)/min(len(ga),len(gb))>=0.5: bad(6,f'異動小標太像：「{a}」／「{b}」')
prevrev=os.environ.get('VERIFY_PREV','HEAD')
old=subprocess.run(['git','-C',ROOT,'show',prevrev+':index.html'],capture_output=True,text=True).stdout
oldst=set(html.unescape(x) for x in re.findall(r'<span class="mvsty">(.*?)</span>',old))|set(html.unescape(x) for x in re.findall(r'<p class="mv-t"><b>(.*?)</b>',old))
for x in st:
    if x in oldst: bad(6,f'異動小標沿用上一版（{prevrev}）：「{x}」')

# 7. 異動評比的資料要用本版期間算（12/20 事故：patch_moves 沒帶環境變數，用預設 12/17 期間重算）
lab=re.search(r'最近 7 天（(\d+/\d+)–(\d+/\d+)）',mv)
td=os.environ.get('MV_TODAY')
if not td: bad(7,'沒設 MV_TODAY')
elif not lab or lab.group(2)!=f'{int(td[5:7])}/{int(td[8:])}': bad(7,f'異動評比期間 {lab and lab.group(0)}，應到 {td}')
LM=json.load(open(ROOT+'/data/live_moves.json'))
for rk in ['w1','w2','w4','all']:
    v=mv[mv.find(f'<div class="rngv'+(' on' if rk=='w1' else '')+f'" data-rng="{rk}">'):]
    v=v[:v.find('</div></div>')+1] if '</div></div>' in v else v
    got={int(a):float(b) for a,b in re.findall(r'class="tm tm(\d+)">[^<]*</span></h4><span class="grade[^>]*>[^<]*</span><span class="mv-net">淨效益 <b class="num">([+\-−\d.]+)</b>',v.replace('−','-'))}
    want={w['t']:w['net'] for w in LM[rk] if w['rows']}
    for t,n in want.items():
        if t in got and abs(got[t]-n)>0.05: bad(7,f'異動 {rk} {SN[t]} 頁面 {got[t]}，資料 {n}')

# 8. 讀取時間：頁面上所有「… 讀取」時間一致，且等於 READ_AT
rd=os.environ.get('READ_AT'); stamps=set(re.findall(r'(\d{4}/\d\d/\d\d \d\d:\d\d)(?:</b>)? *(?:從聯盟頁)?讀取',S))|set(re.findall(r'讀取\s*<b class="num">(\d{4}/\d\d/\d\d \d\d:\d\d)',S))
if rd and stamps!={rd}: bad(8,f'讀取時間不一致：{sorted(stamps)}，應為 {rd}')

# 9. 各區塊列數
for id_,sel,n in [('today',r'<tbody>.*?</tbody>',10),('injuries',r'<tbody>.*?</tbody>',40)]:
    b=re.search(sel,sec(id_),re.S); k=len(re.findall(r'<tr',b.group(0))) if b else 0
    if k!=n: bad(9,f'{id_} {k} 列，應為 {n}')
gm=sec('gm'); rk=[int(x) for x in re.findall(r'<tr><td class="num">(\d+)</td>',gm)]
if sorted(rk)!=list(range(1,13)): bad(9,f'最佳 GM 名次 {rk}')
if S.count('<article class="adv')!=12 and len(re.findall(r'<article class="adv',S))!=12: bad(9,f'建議卡 {len(re.findall(r"<article class=.adv",S))} 張')

# 10. 英文版：對戰卡勝率和中文版相同、沒有未翻譯句
if P.endswith('/index.html') and os.path.exists(ROOT+'/en/index.html'):
    E=open(ROOT+'/en/index.html').read()
    zh=re.findall(r'<b class="num w3big">(\d+)<small>%',S); en=re.findall(r'<b class="num w3big">(\d+)<small>%',E)
    if zh!=en: bad(10,f'英文版對戰卡勝率 {en} 和中文版 {zh} 不同')
    out=subprocess.run([sys.executable,'i18n.py','extract','en'],cwd=ROOT+'/i18n',capture_output=True,text=True).stdout
    m=re.search(r'缺 (\d+) 句',out)
    if not m or m.group(1)!='0': bad(10,f'英文版有未翻譯句：{out.strip()}')

# 11. 產生程式必填環境變數（12/20 事故：預設值讓舊期間偷偷被用上）
for f in os.listdir(ROOT+'/gen'):
    if f.endswith('.py') and re.search(r"os\.environ\.get\('(RAW|MV_TODAY|MV_GEND|INJ_TODAY|GM_PREV|MV_TEXT|ADV_TEXT|GM_TEXT|INJ_TEXT)',\s*'",open(ROOT+'/gen/'+f).read()): bad(11,f'gen/{f} 還有環境變數預設值')

# 12. 手機寬度（375px，1/2 事故 34：400px 沒事、375px 球隊卡撐出 8px，球員卡全部出界）把每個摺疊區塊展開後，頁面不能左右溢出（12/20 事故：九類熱度表撐到 879px）
try:
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw_:
        br=pw_.chromium.launch(); pg=br.new_page(viewport={'width':375,'height':900}); jserr=[]
        pg.on('pageerror',lambda e:jserr.append(str(e)))
        for PP in [P]+([ROOT+'/en/index.html'] if P.endswith('/index.html') else []):
          pg.goto('file://'+os.path.abspath(PP)); pg.wait_for_timeout(500)
          if pg.evaluate('document.documentElement.scrollWidth')>376: bad(12,f'{PP[-14:]} 375px 寬頁面就溢出')
          for i in range(pg.evaluate("document.querySelectorAll('details').length")):
            w=pg.evaluate(f"(()=>{{document.querySelectorAll('details').forEach(d=>d.open=false);const d=document.querySelectorAll('details')[{i}];d.open=true;return [document.documentElement.scrollWidth,(d.closest('section')||{{}}).id]}})()")
            if w[0]>376: bad(12,f'{PP[-14:]} 375px 寬展開 #{w[1]} 的摺疊區塊後頁面寬 {w[0]}px')
        if jserr: bad(12,f'JS 錯誤：{jserr[:2]}')
        br.close()
except ImportError: bad(12,'沒有 playwright，無法檢查版面')

# 13. 文字每版從資料重寫（fantasy-weekly-voice 規則）：每段至少 50% 的 4 字片段是上一版沒有的
#     比之前先去掉數字、隊名、英文球員名與標點；上一版＝VERIFY_PREV（預設 git HEAD）
def prose(H):
    out={}
    def sect(id_):
        a=H.find(f'id="{id_}"'); b=H.find('<section class="sec"',a+10); return H[a:b if b>0 else len(H)]
    for nm in ['week5','injuries']:
        u=re.search(r'<ul class="highlights">(.*?)</ul>',sect(nm),re.S)
        for i,li in enumerate(re.findall(r'<li>(.*?)</li>',u.group(1) if u else '',re.S)): out[f'{nm}/hl{i}']=txt(li)
    m=re.search(r'<aside class="bcast".*?<p>(.*?)</p>',H,re.S); out['bcast']=txt(m.group(1)) if m else ''
    for art in re.findall(r'<article class="adv">(.*?)</article>',H,re.S):
        tm=re.search(r'class="tm tm(\d+)"',art).group(1)
        for typ,sp in re.findall(r'<em class="atype (a-\w+)">.*?</em><span>(.*?)</span></li>',art,re.S): out[f'adv/{tm}/{typ}']=txt(sp)
    g=sect('gm')
    for tr in re.findall(r'<tr>(.*?)</tr>',g,re.S):
        tm=re.search(r'class="tm tm(\d+)"',tr); x=re.search(r'<span class="gmx">(.*?)</span>',tr,re.S)
        if tm and x: out[f'gm/{tm.group(1)}']=txt(x.group(1))
    mv=H[H.find('id="moves"'):]
    for rk in ['w1']:
        v=mv[mv.find(f'data-rng="{rk}">'):]; v=v[:v.find('data-rng="w2">')]
        for art in re.findall(r'<article class="mv (?!idle).*?</article>',v,re.S):
            tm=re.search(r'class="tm tm(\d+)"',art).group(1); t=re.search(r'<p class="mv-t">(.*?)</p>',art,re.S)
            if t: out[f'mv/{rk}/{tm}']=txt(t.group(1))
    return out
def g4(t):
    t=re.sub('|'.join(sorted(TN,key=len,reverse=True)),'',t)
    t=re.sub(r'三分|得分|籃板|助攻|抄截|阻攻|失誤|自由球員|清空|本季|勝率|前一版|近\s*\d+\s*天|剩\s*\d+\s*對\s*\d+\s*場|（第\s*\d+）|第\s*\d+\s*名?|分','',t)   # 必填格式詞
    t=re.sub(r"[A-Za-z][A-Za-z.'’\- ]*|[\d.,%+\-−–/]+|[\s，。；：、（）「」！？…·×]",'',t)
    return {t[i:i+4] for i in range(len(t)-3)}
cur=prose(S); prv=prose(old)
for k,v in cur.items():
    if k in prv and prv[k]:
        a,b=g4(v),g4(prv[k])
        if len(a)>=8 and len(a-b)/len(a)<0.5: bad(13,f'{k} 和上一版太像（新 4 字片段 {len(a-b)/len(a):.0%}）：{v[:40]}…')

# 14. 禁用詞（髒話、政治詞；新增就加在這裡）
BAN=['幹','靠北','白癡','智障','他媽','垃圾人','國民黨','民進黨','民眾黨','共產黨','台獨','統一']
for k,v in cur.items():
    for w in BAN:
        if w in v: bad(14,f'{k} 出現禁用詞「{w}」')

# 15. 球員卡與撿人模擬的近 7／14／30 天場次：頁面寫 0 場但逐日出賽紀錄有出賽＝漏抓（12/20 事故：Poole 近 7 天 4 場被寫成沒出賽）
import datetime as _dt
from mvlog import load_gamelog,period_from_gamelog
if os.environ.get('MV_TODAY'):
    TD=_dt.date.fromisoformat(os.environ['MV_TODAY']); last=(TD-_dt.timedelta(days=1)).isoformat()
    if not os.path.exists(ROOT+f'/data/gamelog/{last}.txt'): bad(15,f'逐日出賽紀錄缺 {last}，近 N 天場次無法核對')
    GL=load_gamelog(last)
    pm=re.search(r'<script[^>]*id="pldata"[^>]*>(.*?)</script>',S,re.S)
    PDv=json.loads(pm.group(1))['D'] if pm else {}
    for n,d in PDv.items():
        for key in ('L7','L14','L30'):
            g,_=period_from_gamelog(GL,n,TD,key)
            if d[key][0]==0 and g>0: bad(15,f'球員卡 {n} {key} 寫 0 場，出賽紀錄有 {g} 場')
            elif d.get('fa') and g and abs(d[key][0]-g)>1: bad(15,f'球員卡 {n} {key} 寫 {d[key][0]} 場，出賽紀錄 {g} 場')
    F=open(ROOT+'/fatool.html').read(); i=F.find('const D='); j=F.find(';\n',i); FDv=json.loads(F[i+8:j])
    for f in FDv['fa']:
        for gi,key in ((5,'L7'),(7,'L14')):
            g,_=period_from_gamelog(GL,f[0],TD,key)
            if f[gi]==0 and g>0: bad(15,f'撿人模擬 {f[0]} {key} 寫 0 場，出賽紀錄有 {g} 場')

# 16. 傷兵歸隊日不能早於讀取日（12/20：CBS 用「至少到 10/1」表示本季報銷，舊的日期換算會算成已經過去的 2026/10/1）
if os.environ.get('INJ_TODAY'):
    _it=_dt.date.fromisoformat(os.environ['INJ_TODAY']); _w0=8+(_it-_dt.date(2026,12,14)).days//7
    _inj=sec('injuries')
    for _n,_w in re.findall(r'class="pn">([^<]+)<em.*?<span class="wk">第 (-?\d+) 週</span>',_inj,re.S):
        if int(_w)<_w0: bad(16,f'傷兵 {html.unescape(_n)} 歸隊排在第 {_w} 週，早於讀取日（第 {_w0} 週）')

# 17. 分頁標題日期＝讀取日（12/21：標題停在 12/19 週報），中英文都要
if rd:
    for _p in [P, ROOT+'/en/index.html'] if P==ROOT+'/index.html' else [P]:
        _t=re.search(r'<title>(\d{4}/\d\d/\d\d)',open(_p).read())
        if not _t or _t.group(1)!=rd[:10]: bad(17,f'{os.path.relpath(_p,ROOT)} 標題日期 {_t and _t.group(1)}，應為 {rd[:10]}')

# 18. 最佳 GM 點評裡「戰績／實力／陣容／異動／紀律 N（分）排第 K」的名次要等於表格裡該分項的排名（12/21：功夫實力 61 第 3 被寫成第 4、CBC 戰績 60 第 3 被寫成第 4）
_gm=re.findall(r'<tr><td class="num">\d+</td>.*?</tr>',S[S.find('class="gmtab"'):],re.S)
_rows=[]
for _r in _gm:
    _v=[int(x) for x in re.findall(r'<td class="num hm"[^>]*>(\d+)</td>',_r)]
    _x=re.search(r'<span class="gmx">(.*?)</span></td>',_r,re.S)
    if len(_v)==5 and _x: _rows.append((_v,txt(_x.group(1))))
_K=['戰績','實力','陣容','異動','紀律']
for _v,_t in _rows:
    for _k,_n,_rk in re.findall(r'(戰績|實力|陣容|異動|紀律) (\d+)(?: ?分)? ?排第 (\d+)',_t):
        _i=_K.index(_k); _real=1+sum(1 for w,_ in _rows if w[_i]>_v[_i])
        if int(_n)!=_v[_i] or int(_rk)!=_real: bad(18,f'GM 點評「{_k} {_n} 排第 {_rk}」，表格是 {_v[_i]} 分、第 {_real}')

# 19. 今日前 10 的表格＝data/live_today.json；h1、og:title 日期＝讀取日（12/21：今日前 10、h1、og:title、lede 從 12/19 起都沒有在 render 裡更新）
_td=json.load(open(ROOT+'/data/live_today.json'))
_tb=re.search(r'<tbody>(.*?)</tbody>',sec('today'),re.S)
if not _tb or _tb.group(1).strip()!=_td['rows'].strip(): bad(19,'今日前 10 表格和 data/live_today.json 不同（停在舊的一天）')
if rd:
    for _pat,_nm in [(r'<h1>(\d{4}/\d\d/\d\d) 週報</h1>','h1'),(r'<meta property="og:title" content="[^"]*?(\d{4}/\d\d/\d\d) 週報">','og:title')]:
        _m=re.search(_pat,S)
        if not _m or _m.group(1)!=rd[:10]: bad(19,f'{_nm} 日期 {_m and _m.group(1)}，應為 {rd[:10]}')

# 20. 本版手寫文字每一段都要出現在頁面上（12/21：today_intro、lede 寫了卻沒套上去）
def _flat(x):
    if isinstance(x,str): yield x
    elif isinstance(x,dict):
        for v in x.values(): yield from _flat(v)
    elif isinstance(x,list):
        for v in x: yield from _flat(v)
_pg=re.sub(r'\s+','',txt(S))
for _f in [os.environ.get('LIVE_TEXT')]+[ROOT+'/gen/'+os.environ[k] for k in ['MV_TEXT','ADV_TEXT','GM_TEXT','INJ_TEXT','WK_TEXT'] if os.environ.get(k)]:
    if not _f or not os.path.exists(_f if os.path.isabs(_f) else os.path.join(ROOT,_f)): continue
    _j=json.load(open(_f if os.path.isabs(_f) else os.path.join(ROOT,_f)))
    for _k,_v in (_j.items() if isinstance(_j,dict) else []):
        if _k=='bcast': continue
        for _x in _flat(_v):
            _c=re.sub(r'\s+','',txt(_x))
            if len(_c)>=8 and _c not in _pg: bad(20,f'{os.path.basename(_f)} 的 {_k} 沒有出現在頁面：{_c[:40]}…')

# 21. 即時區塊（即時戰況、傷兵、建議、陣容、GM）裡不能出現「第 N 週對戰」等週次早於本週的即時用語（12/21：建議說明停在「第 8 週對戰」）
if os.environ.get('WEEK'):
    _W=int(os.environ['WEEK'])
    for _id in ['week5','injuries','advice']:
        for _w in re.findall(r'第 (\d+) 週(?:對戰|對 |即時)',txt(sec(_id))):
            if int(_w)!=_W: bad(21,f'{_id} 出現「第 {_w} 週對戰／即時」，本週是第 {_W} 週')

# 22. 轉播一定要有本版的新梗（12/21：使用者第 N 次抱怨轉播沒有嘴賤＋流行梗）。gen/memes.json：edition 是本版梗，used 是之前用過的；
#     中文轉播要含 edition.zh 至少一個、英文轉播要含 edition.en 至少一個，而且本版梗不能出現在 used 清單。發布後把本版梗併入 used。
_mm=json.load(open(ROOT+'/gen/memes.json'))
_bz=re.search(r'<aside class="bcast".*?<p>(.*?)</p>',S,re.S)
_bz=txt(_bz.group(1)) if _bz else ''
if not any(m in _bz for m in _mm['edition']['zh']): bad(22,'中文轉播沒有本版梗（gen/memes.json edition.zh）')
for m in _mm['edition']['zh']+_mm['edition']['en']:
    if m in _mm['used_zh']+_mm['used_en']: bad(22,f'本版梗「{m}」之前用過')
if P==ROOT+'/index.html' and os.path.exists(ROOT+'/en/index.html'):
    _be=re.search(r'<aside class="bcast".*?<p>(.*?)</p>',open(ROOT+'/en/index.html').read(),re.S)
    if not _be or not any(m.lower() in txt(_be.group(1)).lower() for m in _mm['edition']['en']): bad(22,'英文轉播沒有本版梗（gen/memes.json edition.en）')

# 23. 歷史區塊（熱度表、矩陣、分級、各隊點評、聯盟觀察）要算到第 WEEK-1 週（12/21：這幾區停在第 1–7 週一個多星期）
if os.environ.get('WEEK'):
    _L=int(os.environ['WEEK'])-1; _hj=json.load(open(ROOT+'/data/live_hist.json'))
    if _hj['last']!=_L: bad(23,f'data/live_hist.json 算到第 {_hj["last"]} 週，應為第 {_L} 週')
    for _id in ['heat','matrix','tiers','teams','notes']:
        _sx=S[S.find(f'id="{_id}"'):]; _sx=_sx[:_sx.find('</details>') if _id in ('heat','matrix','tiers') else _sx.find('<section class="sec',10)]
        if 'class="stale"' in _sx: bad(23,f'{_id} 還有「停在…」標註')
        if _id in ('heat','matrix','tiers') and not re.search(rf'<span class="rngv on" data-rng="all">第 1–{_L} 週',_sx): bad(23,f'{_id} 季初至今標籤不是第 1–{_L} 週')
    for _rk,_key,_id in [(r,k,i) for r in ['w1','w2','w4','all'] for k,i in [('heat','heat'),('mat','matrix')]]:
        if _hj['per'][_rk][_key] not in S: bad(23,f'{_id} {_rk} 表格和 data/live_hist.json 不同')
    _tk=re.findall(r'<p class="take">(\d+) 週戰績',S)
    if len(_tk)!=12 or any(int(x)!=_L for x in _tk): bad(23,f'各隊點評 {len(_tk)} 張、週數 {set(_tk)}，應為 12 張第 {_L} 週')

# 24. 近期表現（冷熱）：本段要有自己的期間按鈕，近 7／14／30 天的最熱、最冷清單都不能是空的（12/21：使用者切下方按鈕，冷熱一直停在「季初至今」）
_l7=S[S.find('<h3 class="l7h">'):S.find('<div class="histdiv"')]
if '<div class="rrbar"' not in _l7[:_l7.find('<div class="rrv"')]: bad(24,'近期表現沒有自己的期間按鈕')
for _rk,_lb in [('w1','近 7 天'),('w2','近 14 天'),('w4','近 30 天')]:
    for _hc in ['最熱','最冷']:
        _m=re.search(rf'<h3>{_lb}{_hc}</h3>.*?<tbody>(.*?)</tbody>',_l7,re.S); _rw=re.findall(r'<tr>(.*?)</tr>',_m.group(1),re.S) if _m else []
        if len(_rw)<3: bad(24,f'近期表現 {_lb}{_hc} 清單少於 3 人'); continue
        _ky={'w1':'L7','w2':'L14','w4':'L30'}[_rk]; _pp=json.loads(re.search(r'<script[^>]*id="pldata"[^>]*>(.*?)</script>',S,re.S).group(1))['D']; _pv=None
        for _r in _rw:   # 12/26：完整 18 欄，數字要等於球員卡同期間
            _c=[re.sub(r'<small>.*?</small>|<span class="nba">.*?</span>|<[^>]+>','',x).replace('−','-') for x in re.findall(r'<t[dh][^>]*>(.*?)</t[dh]>',_r,re.S)]
            if len(_c)!=18: bad(24,f'近期表現 {_lb}{_hc} 只有 {len(_c)} 欄，應為 18'); break
            if '—' in (_c[6],_c[8]): bad(24,f'{_c[1]} {_lb}{_hc} 缺 Yahoo 排名或分鐘（重抓 pown.txt）')
            _d=_pp[html.unescape(_c[1])]; _q=_d[_ky]
            if [float(x) for x in _c[11:]]!=[float(f'{v:.1f}') for v in _q[1][4:]] or int(_c[7])!=_q[0]: bad(24,f'{_c[1]} {_lb}{_hc} 數據和球員卡不同')
            if abs(float(_c[3])-(_q[2]-_d['S'][2]))>0.06: bad(24,f'{_c[1]} {_lb}{_hc} 比本季算錯')

if '表現最好的 10 位' in _l7: bad(24,'近期表現又出現和前 20 名重複的前 10 名表')

# 25. 最佳 GM 每週走勢：兩張圖（名次、總分）各 12 條線、每條 WEEK-1 個點，最後一週名次＝data/live_gmhist.json（12/21 新增）
if os.environ.get('WEEK'):
    _L=int(os.environ['WEEK'])-1; _gh=json.load(open(ROOT+'/data/live_gmhist.json'))
    _gs=S[S.find('<section class="sec" id="gmtrend">'):]; _gs=_gs[:_gs.find('</section>')]
    if not _gs: bad(25,'沒有「最佳 GM 每週走勢」區')
    else:
        if _gh['weeks'][-1]!=_L: bad(25,f'GM 走勢算到第 {_gh["weeks"][-1]} 週，應為第 {_L} 週')
        for _k in ['rank','tot']:
            _sv=re.search(rf'<svg[^>]*class="gmtsvg" data-k="{_k}".*?</svg>',_gs,re.S)
            if not _sv: bad(25,f'GM 走勢少了 {_k} 圖'); continue
            _pl=re.findall(r'<polyline class="ln tm(\d+)" data-t="\d+" points="([^"]+)"',_sv.group(0))
            if len(_pl)!=12 or any(len(p.split())!=_L for _,p in _pl): bad(25,f'GM 走勢 {_k} 圖線條數 {len(_pl)}，或點數不是 {_L}')
        # 12/21：樣式區塊只在第一次插入、之後不更新，透明感應線被畫成黑色色塊 → 檢查目前的樣式有滑過突顯和感應線
        if '#gmtrend .hit{fill:none' not in S or '#gmtrend.hover .ln' not in S: bad(25,'GM 走勢樣式不是最新版（缺感應線或滑過突顯）')
        if 'mouseenter' not in _gs: bad(25,'GM 走勢沒有滑過突顯')
        for _t,_d in _gh['teams'].items():
            if f'{_d["n"]} 第 {_L} 週：第 {_d["rank"][-1]} 名' not in _gs: bad(25,f'GM 走勢 {_d["n"]} 第 {_L} 週名次和資料不同')

# 26. 每個互動功能都要有 GoatCounter 事件，而且分析頁要有對應指標（使用者 12/18 規則；12/21 新功能又漏加）。登記在 gen/gc_events.json
_ge=json.load(open(ROOT+'/gen/gc_events.json'))['events']; _bd=open(ROOT+'/gcdash/build_data.py').read()
for _e in _ge:
    if _e['page'] not in S: bad(26,f'頁面沒有「{_e["feature"]}」的 GoatCounter 事件（{_e["page"]}）')
    if _e['dash'] not in _bd: bad(26,f'gcdash/build_data.py 沒有「{_e["feature"]}」的指標（{_e["dash"]}）')
if 'id="gmtrend"' in S and not re.search(r"ev\('gmtrend/axis/'",S): bad(26,'GM 走勢縱軸按鈕沒有 GoatCounter 事件')

# 27. 傷兵來源要是當天抓的：CBS 版本日期（UTC）不能早於讀取日前一天、不能是「和上一版同一份」，每列都要有當天官方報告欄（12/21：CBS 沿用前一版那份，Edwards 歸隊日、Herro／Holiday 傷因都過期）
if os.environ.get('INJ_TODAY'):
    _src=open(ROOT+'/data/raw/'+os.environ['RAW']+'/inj_src.tsv').read().splitlines()
    _m=re.search(r'CBS（stored (\d+)/(\d+) ',_src[0]); _it=_dt.date.fromisoformat(os.environ['INJ_TODAY'])
    if not _m or '和上一版同一份' in _src[0] or _dt.date(_it.year,int(_m.group(1)),int(_m.group(2)))<_it-_dt.timedelta(days=1): bad(27,f'傷兵 CBS 來源不是當天抓的：{_src[0][:60]}')
    _old=subprocess.run(['git','-C',ROOT,'grep','-hF',_src[0],os.environ['VERIFY_PREV'],'--','data/raw/*/inj_src.tsv'],capture_output=True,text=True).stdout
    if _old.strip(): bad(27,'傷兵來源標頭和上一個發布版完全相同，沒有重抓')   # 12/22
    if any(len(l.split('\t'))<8 for l in _src[1:] if l.strip()): bad(27,'傷兵來源缺當天官方傷病報告欄（第 8 欄）')

# 28. 異動紀錄不能有同隊同球員連續兩筆同向（加入後又加入）；加入－釋出要在 0–4 之間（12/22：瑰骰 12/4 Poole、Cissoko 各重複一筆，算進淨效益和加入次數）
_ev=json.load(open(ROOT+'/data/mv_events.json'))
for _t,_l in _ev.items():
    _p={}
    for _d,_a,_n,_h,*_u in _l:
        if _p.get(_n)==_a: bad(28,f'異動紀錄重複：隊 {_t} {_d} {_a} {_n}')
        _p[_n]=_a
# 29. 陣容強度含傷停，標題不能寫「健康前 13 人」；兩頁都要支援 ?nogc=1（12/22）
if '健康前 13 人' in S or '健康陣容前 13 人' in S: bad(29,'頁面還寫「健康前 13 人」，實際算法含傷停')
for _f in ('index.html','fatool.html','en/index.html','en/fatool.html'):
    if 'nogc=1' not in (S if _f=='index.html' else open(ROOT+'/'+_f).read()): bad(29,f'{_f} 沒有 ?nogc=1 開關')
# 30. 即時戰況說明要寫明 Yahoo 剩餘場次用今天先發推整週的限制（12/22 使用者選擇維持 Yahoo 數字並加註）
if '今天排的先發名單推到整週' not in txt(sec('week5')): bad(30,'即時戰況沒有註明 Yahoo 剩餘場次的限制')

# 31. 單日名單完整：每支 NBA 球隊上場分鐘合計 ≥236、沒有重複列（12/22 事故 14：翻頁位移漏了 3 人）
from daycheck import check as _dc
for _e in _dc(ROOT+'/data/raw/'+os.environ['RAW']+'/dayraw.txt')[0]: bad(31,_e)

import html as _html
# 32. 可撿建議不含傷停（O、OFS 等）：可撿名單表、各隊「可撿」、撿人模擬名單、球員卡試撿連結（12/22 使用者指定）
from mvlog import FAOUT as _FO
_pd=json.loads(re.search(r'<script[^>]*id="pldata"[^>]*>(.*?)</script>',S,re.S).group(1))['D']; _sec=sec('advice')
for _n in re.findall(r'<th scope="row" class="pn">([^<]+)<span',_sec):
    if _pd.get(_html.unescape(_n),{}).get('st') in _FO: bad(32,f'可撿名單有傷停球員 {_n}')
for _x in re.findall(r'<em class="atype a-pick">可撿</em><span>(.*?)</span></li>',_sec,re.S):
    for _n,_d in _pd.items():
        if _d.get('fa') and _d['st'] in _FO and _n in _html.unescape(txt(_x)): bad(32,f'「可撿」建議有傷停球員 {_n}')
_fs=open(ROOT+'/fatool.html').read(); _fi=_fs.find('const D=')+8
for _f in json.loads(_fs[_fi:_fs.find(';\n',_fi)])['fa']:
    if _f[3] in _FO: bad(32,f'撿人模擬名單有傷停球員 {_f[0]}（{_f[3]}）')
for _n,_d in _pd.items():
    if _d.get('sim') and _d['st'] in _FO: bad(32,f'傷停球員 {_n} 的球員卡還有試撿連結')

# 33. 異動生效日用美東日期（12/22 事故 18：McConnell 開賽前 7 分鐘被撿、當晚先發，表格卻寫 0 場）：
#   (a) 對 Yahoo 當天陣容標準答案（data/check/eff_rosters.txt）：美東生效日當天，加入的人要在隊上、釋出的人不在隊上；
#   (b) 每隊每週加入不超過 4 人（Yahoo 上限），超過代表日期歸錯週。
_er={}
for _l in open(ROOT+'/data/check/eff_rosters.txt'):
    _a=_l.rstrip('\n').split('|',2)
    if len(_a)==3: _er[(_a[0],_a[1])]={x.split(':',1)[1] for x in _a[2].strip().split(';') if ':' in x}
_nchk=0
for _t,_l in _ev.items():
    for _i,_e in enumerate(_l):
        _k=(_t,_e[4])
        if _k not in _er or _e[0]==_e[4]: continue
        if any(x[2]==_e[2] and x[4]==_e[4] for x in _l[_i+1:]): continue   # 同一天又有反向異動，看最後一筆
        _nchk+=1
        if (_e[2] in _er[_k])!=(_e[1]=='add'): bad(33,f'異動生效日和 Yahoo 當天陣容不符：隊 {_t} 台灣 {_e[0]} {_e[1]} {_e[2]}')
if _nchk<80: bad(33,f'生效日只核對到 {_nchk} 筆，標準答案或事件格式有誤')
for _t,_s in json.load(open(ROOT+'/data/live_gm.json'))['ST'].items():
    if max(_s['wk'])>4: bad(33,f'隊 {_t} 單週加入 {max(_s["wk"])} 人，超過 Yahoo 上限 4 人')

# 34. 場數核對（12/22 使用者要求全面檢查；事故 20：逐日紀錄漏 61 列、多 2 列）：逐日出賽紀錄算出的場數＝Yahoo 近 7／14／30 天與本季場數（875 筆逐一比）
from mvlog import load_gamelog as _lg,NAMEFIX as _NF
_GL=_lg('2099-12-31'); _T0=_dt.date.fromisoformat(os.environ['MV_TODAY']); _cnt=0
for _f in ('rkraw.txt','rkraw2.txt'):
    for _l in open(ROOT+'/data/raw/'+os.environ['RAW']+'/'+_f):
        _p=_l.rstrip('\n').split('|'); _d={'S_AL7':7,'S_AL14':14,'S_AL30':30,'S_AS_2026':999}.get(_p[0])
        if not _d: continue
        _n=_NF.get(_p[1],_p[1]); _a=(_T0-_dt.timedelta(days=_d)).isoformat(); _m=sum(1 for u in _GL.get(_n,{}) if _a<=u<_T0.isoformat()); _cnt+=1
        if _m!=int(_p[5]): bad(34,f'{_n} {_p[0]} 場數：Yahoo {_p[5]}、逐日紀錄 {_m}')
if _cnt<800: bad(34,f'只核對到 {_cnt} 筆場數')
_sfx={}
for _n in _GL: _sfx.setdefault(re.sub(r' (Jr\.|Sr\.|II|III|IV)$','',_n),set()).add(_n)
for _k,_v in _sfx.items():
    if len(_v)>1: bad(34,f'同一人可能有兩種寫法：{sorted(_v)}')

# 35. 撿人模擬和球員卡同一份資料（12/22 使用者要求；事故 21：模擬頁的球員卡停在 12/17 前）
_fpd=json.loads(re.search(r'<script[^>]*id="pldata"[^>]*>(.*?)</script>',_fs,re.S).group(1))['D']
if _fpd!=_pd: bad(35,'撿人模擬頁的球員卡和週報頁不同（舊資料）')
_fd=json.loads(_fs[_fi:_fs.find(';\n',_fi)]); _c35=0
for _nm,_nb,_s,_ow,_sl,_g7,_s7,_g14,_s14 in [(x[0],x[1],x[3],t['id'],x[2],x[5],x[6],x[7],x[8]) for t in _fd['teams'] for x in t['p']]+[(f[0],f[1],f[3],None,None,f[5],f[6],f[7],f[8]) for f in _fd['fa']]:
    _c=_fpd.get(_nm)
    if not _c or _c['t']!=_nb or _c['st']!=_s or _c.get('oc')!=_ow or (_ow and _c['sl']!=_sl): bad(35,f'{_nm} 球員卡的隊伍／狀態／持有和模擬不同'); continue
    for _k,_g,_v in (('L7',_g7,_s7),('L14',_g14,_s14)):
        _c35+=1
        if (_c[_k][0] or 0)!=(_g or 0) or (_g and _v and max(abs(a-b) for a,b in zip(_c[_k][1],_v))>.051): bad(35,f'{_nm} {_k} 球員卡和模擬不同')
if _c35<400: bad(35,f'只比對到 {_c35} 筆')
for _t in _fd['teams']:
    for _x in _t['p']:
        if len(_x)<11: bad(35,f'{_x[0]} 缺歸隊日／排名欄'); break
        if _x[3]=='O' and _x[2] not in('IL','IL+') and not 0<_x[9]<900: bad(35,f'{_x[0]} 標 O 但沒有預估歸隊日')
if {int(k):v for k,v in _fd.get('adds',{}).items()}!={int(k):v['wk'][-1] for k,v in json.load(open(ROOT+'/data/live_gm.json'))['ST'].items()}: bad(35,'撿人模擬的本週加入次數和 GM 不同')

# 36. 可放／建議放掉不含本季 Yahoo 排名前 100 的人（12/22–23 使用者同意，週報和撿人模擬一致）
for _x in re.findall(r'<em class="atype a-drop">可放</em><span>(.*?)</span></li>',_sec,re.S):
    for _n,_d in _pd.items():
        if isinstance(_d.get('rk'),int) and 0<_d['rk']<=100 and _d.get('oc') and _n in _html.unescape(txt(_x)): bad(36,f'「可放」有前 100 名球員 {_n}（第 {_d["rk"]}）')
if '!prot(p)' not in _fs or 'p.rk<=100' not in _fs: bad(36,'撿人模擬少了前 100 名保護')

# 37. 傷兵榜每人至少有一個來源列出（12/23 事故 22：重音字對不到，Diabaté 變成「未說明」）
for _l in open(ROOT+'/data/raw/'+os.environ['RAW']+'/inj_src.tsv'):
    _p=_l.rstrip('\n').split('\t')
    if not _l.startswith('#') and _p[3]=='-' and _p[6]=='-':
        _b=re.sub(r'[^a-z]','',''.join(c for c in __import__('unicodedata').normalize('NFD',_p[0].split()[-1].lower()) if ord(c)<128)); _t=(open(ROOT+'/data/raw/'+os.environ['RAW']+'/cbs_inj.txt').read()+open(ROOT+'/data/raw/'+os.environ['RAW']+'/espn_inj.txt').read()).lower()
        if _b in _t: bad(37,f'{_p[0]} 在 CBS／ESPN 有列出，但名字沒對到')

# 38. 頁面剩餘場次＝原始對戰頁；同一頁的陣容和場次要一起讀（12/23 事故 23：23:16 讀到還沒排好的先發，場次少 3）
_mw={}
for _l in open(ROOT+'/data/raw/'+os.environ['RAW']+'/r17_w7.txt'):
    if '|' in _l: _p=_l.split('|'); _a,_b=_p[0].split(','); _g=_p[1].split(','); _mw[_a]=int(_g[0]); _mw[_b]=int(_g[5])
_dt=json.load(open(ROOT+'/data/live_D.json'))['t']
for _t,_v in _mw.items():
    if _dt[_t]['rem']!=_v: bad(38,f"{_dt[_t]['n']} 剩餘場次 {_dt[_t]['rem']}，對戰頁是 {_v}")

# 39. 球員卡近 14 天逐場（12/25）：場數、平均要等於同卡的「近 14 天」；日期新到舊不重複且在期間內；對手查得到；兩頁相同
_w=[(datetime.date.fromisoformat(os.environ['MV_TODAY'])-datetime.timedelta(days=i)) for i in range(14)]; _w=[f'{x.month}/{x.day}' for x in _w]
if 'd.g14.map(' not in S or 'd.g14.map(' not in _fs: bad(39,'球員卡少了近 14 天逐場表')
_lag={tuple(l.split('|')[:2]) for l in open(ROOT+'/data/check/l14_lag.txt') if l[:1]!='#' and '|' in l}   # 12/29：Yahoo 期間平均還沒跟上單日更正，查證過才登記，只在當天有效
for _n,_d in _pd.items():
    _g=_d.get('g14',[]); _q=[x for x in _g if len(x)>2]; _x=[_w.index(x[0]) if x[0] in _w else -1 for x in _g]
    if -1 in _x or _x!=sorted(set(_x)): bad(39,f'{_n} 逐場日期順序或期間不對')
    if len(_q)!=_d['L14'][0]: bad(39,f"{_n} 逐場 {len(_q)} 場，近 14 天是 {_d['L14'][0]} 場"); continue
    if any(not x[1] for x in _g): bad(39,f'{_n} 逐場查不到對手')
    if _q and max(abs(sum(x[3+i] for x in _q)/len(_q)-_d['L14'][1][i])*(len(_q) if (os.environ['MV_TODAY'],_n) in _lag else 1) for i in range(11))>(1.5 if (os.environ['MV_TODAY'],_n) in _lag else 0.06): bad(39,f'{_n} 逐場平均和近 14 天不同（官方事後更正？用 basketball-reference 重抓那幾天）')
    if _fpd.get(_n,{}).get('g14',[])!=_g: bad(39,f'{_n} 逐場兩頁不同')

for _nm,_h in(('週報',S),('撿人模擬',_fs)):
    if 'overscroll-behavior:contain;box-sizing:border-box}' not in _h: bad(39,_nm+'球員卡少了 border-box，手機版左邊會被切掉')

# 40. 頁面上出現的球員都要有球員卡（12/29 使用者發現今日前 10 的 Herbert Jones、Brandon Williams 沒有卡）
import glob as _gl
_all={l.split('|')[0] for f in _gl.glob(ROOT+'/data/gamelog/*.txt') for l in open(f)}|set(_pd)
_bd=_html.unescape(re.sub(r'<script.*?</script>','',S,flags=re.S)); _rx=re.compile(r'(?<![A-Za-zÀ-ž])('+'|'.join(re.escape(x) for x in sorted(_all,key=len,reverse=True))+r')(?![A-Za-zÀ-ž])')
_no=sorted(set(_rx.findall(_bd))-set(_pd))
if _no: bad(40,f'{len(_no)} 個球員在頁面上卻沒有球員卡：'+'、'.join(_no[:5]))
_tp=re.findall(r'<th scope="row" class="pn">([^<]+)<span',sec('today'))
if len(_tp)!=10: bad(40,f'今日前 10 只讀到 {len(_tp)} 人')
for _n in _tp:
    if _html.unescape(_n) not in _pd: bad(40,f'今日前 10 的 {_n} 沒有球員卡')
for _n,_d in _pd.items():
    if _d.get('x') and (_d.get('oc') or not _d['S'][0] or not _d.get('id')): bad(40,f'{_n} 補卡資料不完整')

# 41. 跨年日期（12/30 事故 32）：不准印出 Yahoo 原文「W (Jan 2)」或 12/34；球員卡的 waiver 清空日＝Yahoo
from mvlog import wdate as _wd
for _nm,_t in (('週報',S),('撿人模擬',_fs)):
    _x=re.search(r'W \([A-Z][a-z]{2} \d+\)|(?:–|剩 |waiver（)12/(?:3[2-9]|[4-9]\d)(?!\d)',re.sub(r'https?://\S+','',_t))
    if _x: bad(41,f'{_nm}頁有錯誤日期 {_x[0]}')
_own={l.split('|')[1]:l.split('|')[4] for l in open(ROOT+'/data/raw/'+os.environ['RAW']+'/fa.txt') if l.count('|')>=8}
for _n,_d in _pd.items():
    _w=_wd(_own.get(_n,''))
    if _w and _d['o']!=f'waiver（{_w} 清空）': bad(41,f'{_n} waiver 清空日 {_d["o"]}，Yahoo 是 {_w}')

# 42. 異動評等＝淨效益門檻（12/30 使用者指定：−3 或更差為 Z、黑底）
_gn=0
for _g,_net in re.findall(r'<span class="grade g-(\w)" title="[^"]*">\w</span><span class="mv-net">淨效益 <b class="num">([+\-−\d.]+)</b>',S):
    _v=float(_net.replace('−','-')); _gn+=1
    _w=next((g for g,t in (('S',3),('A',1.5),('B',.5),('C',-.5),('D',-1.5)) if _v>=t-1e-9),'Z' if _v<=-3+1e-9 else 'F')
    if _g!=_w: bad(42,f'異動評等：淨效益 {_net} 應為 {_w}，頁面是 {_g}')
if _gn<30: bad(42,f'異動評等只讀到 {_gn} 張卡')
if not re.search(r'\.grade\.g-Z \{ background: #000;',S): bad(42,'Z 評等沒有黑底樣式')

if ERR:
    print('\n'.join(ERR)); print(f'FAIL {len(ERR)} 項'); sys.exit(1)
print('verify OK（42 項全部通過）')
