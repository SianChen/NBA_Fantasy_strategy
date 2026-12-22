# 異動評比表格與卡片（12/17 重建）。事件＝12/16 版整季明細＋之後的 Yahoo 交易紀錄
import json,os,re,sys,html,math,datetime as dt,collections
sys.path.insert(0,os.path.dirname(__file__))
from mvlog import load_gamelog,player_val,md,zs
ROOT=os.path.join(os.path.dirname(__file__),'..'); RAW=ROOT+'/data/raw/'+os.environ['RAW']+'/'
SN={1:'叫爸爸',2:'功夫',3:'YUMA',4:'OH',5:'CBC',6:'啞唬',7:'唐粉',8:'TWCA',9:'金融',10:'閃身步',11:'波波',12:'瑰骰'}
FULL={'叫爸爸🥵':1,'功夫肯尼':2,'YUMA':3,'OH MY GAWD 💅':4,'CBC':5,'啞唬奇摩管理員':6,'唐粉俱樂部':7,'TWCA Paladin':8,'金融監督管理委員會主委':9,'閃身步 蝦嘎啦嘎嘣':10,'波波維奇娶徒弟前妻':11,'瑰骰狠大':12}
CS=['FG%','FT%','三分','得分','籃板','助攻','抄截','阻攻','失誤']
TODAY=dt.date.fromisoformat(os.environ['MV_TODAY']); GEND=dt.date.fromisoformat(os.environ['MV_GEND']); SEASON0=dt.date(2026,10,20)
ref=json.load(open(ROOT+'/data/moves_1216_ref.json'))
EV={t:[] for t in SN}
for t in ref['all']:
    for r in reversed(t['rows']): EV[t['tm']].append([md(r[0]),'add' if r[1]=='加入' else 'drop',r[2],''])
MON={'Dec':12,'Nov':11,'Oct':10}
new=[]
import glob
TXL=[]
for f in sorted(glob.glob(ROOT+'/data/raw/2026-12-*/txraw.txt')):
    for x in open(f):
        x=re.sub(r'[\ue000-\uf8ff]','',x).rstrip('\n')
        if x.strip() and x not in TXL: TXL.append(x)
for ln in TXL:
    m=re.search(r'(\w{3}) (\d+), (\d+):(\d+) (am|pm)\s*$',ln); d=dt.date(2026,MON[m.group(1)],int(m.group(2)))
    hh=int(m.group(3))%12+(12 if m.group(5)=='pm' else 0); ts=(d,hh*60+int(m.group(4)))
    if ts<=(dt.date(2026,12,16),19*60+54): continue
    body=ln[:m.start()].strip()
    if 'Traded to' in body:
        p=re.match(r'(.+?) [A-Z]{2,3} - .*Traded to (.+)$',body); new.append((ts,'trade',p.group(1),p.group(2).strip())); continue
    own=[k for k in FULL if body.endswith(k)][0]; tid=FULL[own]; body=body[:-len(own)].strip()
    for seg in re.finditer(r'(.+?) [A-Z]{2,3} - [A-Z,]+(?: [A-Z]+)? (Free Agent|Waiver|To Waivers|To Free Agent)',body):
        nm=seg.group(1).strip(); act='drop' if seg.group(2).startswith('To ') else 'add'
        new.append((ts,act,nm,tid))
new=sorted(set(new),key=lambda x:x[0])   # 不同天抓的 txraw 同一筆可能字面不同（狀態 O/Q 變了），以 (時間, 動作, 球員, 隊) 去重
# 交易：對方隊伍由 12/16 版之後的陣容判斷（換出者＝原持有隊）
OWN_OLD={}
for t in ref['all']:
    for r in t['rows']:
        if r[5]=='還在隊上' and r[1]=='加入': OWN_OLD.setdefault(r[2],t['tm'])
TRADE_FROM={'Anthony Black':3,'Saddiq Bey':9}   # 12/17 金融 ↔ YUMA（Yahoo 交易紀錄只寫換入方）
for ts,act,nm,tid in new:
    if act=='trade':
        to=FULL[tid]; fr=TRADE_FROM[nm]
        EV[fr].append([ts[0],'drop',nm,'trade']); EV[to].append([ts[0],'add',nm,'trade'])
    else: EV[tid].append([ts[0],act,nm,''])
# 12/22：同隊同球員連續兩筆同向（加入後又加入、釋出後又釋出）不可能發生，是舊資料重複記錄（瑰骰 12/4 Poole 加入、Cissoko 釋出各兩筆），只留第一筆
for t_ in EV:
    _last={}; _keep=[]
    for e in EV[t_]:
        if _last.get(e[2])==e[1]: continue
        _last[e[2]]=e[1]; _keep.append(e)
    EV[t_]=_keep
json.dump({k:[[str(e[0]),e[1],e[2],e[3]] for e in v] for k,v in EV.items()},open(ROOT+'/data/mv_events.json','w'),ensure_ascii=False,indent=0)
# 目前持有者
NOW={}
for ln in open(RAW+'rkraw.txt').read().splitlines()+open(RAW+'rkraw2.txt').read().splitlines()+open(RAW+'fa.txt').read().splitlines():
    p=ln.split('|')
    if len(p)>5 and p[0].startswith('S_'): NOW.setdefault(p[1],p[4])
cur=None; ROST={}
for ln in open(RAW+'r23_rost.txt'):
    ln=ln.rstrip('\n')
    if re.fullmatch(r'T\d+',ln): cur=int(ln[1:]); continue
    if re.fullmatch(r'L\d+',ln): cur=None; continue
    if cur and '|' in ln: ROST[ln.split('|')[1]]=cur
for ln in open(RAW+'fa.txt'):
    p=ln.split('|')
    if len(p)>4: NOW[p[1]]='FA' if p[4]=='FA' else 'W'
def now_of(p):
    if p in ROST: return ROST[p]
    o=NOW.get(p,'FA')
    if o in FULL: return FULL[o]
    return 'W' if o.startswith('W') else 'FA'
G=load_gamelog(str(GEND))
def tmh(t): return f'<span class="tm tm{t}">{SN[t]}</span>'
def fx(d): return f'{d.month}/{d.day}'
def sg(v): return f'{v:+.1f}'.replace('-','−') if v is not None else '—'
def sgt(v): return f'{v:+.1f}'   # 表格用（與 12/16 版相同的 ASCII 負號）
RNG=[('w1','最近 7 天',7),('w2','最近 14 天',14),('w4','最近 30 天',30),('all','整季',None)]
def grade(net,days):   # 12/18：固定門檻，不隨期間放大
    for g,th in [('S',3),('A',1.5),('B',0.5),('C',-0.5),('D',-1.5)]:
        if net>=th-1e-9: return g
    return 'F'
RES={}
for rk,lab,days in RNG:
    st=TODAY-dt.timedelta(days=days-1) if days else SEASON0
    ndays=days or (TODAY-SEASON0).days+1
    gst=st  # 期間內比賽：US 日期 ≥ 期間第一天
    teams=[]
    for t,ev in EV.items():
        rows=[]; plus=[]; minus=[]
        for i,(d,act,p,how) in enumerate(ev):
            if not (st<=d<=TODAY): continue
            later=[e for e in ev[i+1:] if e[2]==p]
            if act=='add':
                dr=next((e for e in later if e[1]=='drop'),None)
                a,b=d,(dr[0]-dt.timedelta(days=1) if dr else GEND)
                if dr and b<a: b=dr[0]
                cnt='＋'   # 12/18：撿了又放的也算（在隊期間），放掉之後另算一筆釋出
                if dr:
                    o=now_of(p); nowt=f'{fx(dr[0])} 又放掉'+(f'，現在在 {tmh(o)}' if isinstance(o,int) else '')
                else: nowt='還在隊上'
            else:
                readd=next((e for e in later if e[1]=='add'),None)
                a,b=d,(readd[0]-dt.timedelta(days=1) if readd else GEND)   # 12/18：算到被同隊撿回來前
                cnt='−'
                o=now_of(p)
                nowt='又撿回來' if readd else (f'被 {tmh(o)} 撿走' if isinstance(o,int) else ('在 waiver' if o=='W' else '自由球員'))
            a=max(a,gst)
            v,n,z=player_val(G,p,a,b,'val_of_mean') if a<=b else (None,0,None)
            if v is not None: v=round(v,1)   # 12/18：每人價值取到小數第一位再加權
            rows.append(dict(d=d,act=act,p=p,how=how,v=v,n=n,z=z,cnt=cnt,now=nowt))
            if cnt=='＋': plus.append(rows[-1])
            if cnt=='−': minus.append(rows[-1])
        # 12/18 使用者指定：加入、釋出各自用「每場價值×場數」加權平均（÷總場數），再相減；0 場的人不影響
        def wavg(rs,f):
            n=sum(r['n'] for r in rs if r['v'] is not None)
            return sum(f(r)*r['n'] for r in rs if r['v'] is not None)/n if n else 0.0
        net=wavg(plus,lambda r:r['v'])-wavg(minus,lambda r:r['v'])
        cz=[wavg(plus,lambda r,k=k:r['z'][k])-wavg(minus,lambda r,k=k:r['z'][k]) for k in range(9)]
        teams.append(dict(t=t,rows=rows,plus=plus,minus=minus,net=round(net+1e-9,1),cz=cz,na=sum(r['act']=='add' for r in rows),nd=sum(r['act']=='drop' for r in rows),g=grade(round(net,1),ndays) if rows else None))
    teams.sort(key=lambda x:(x['g'] is None,-x['net'],x['t']))
    RES[rk]=dict(lab=lab,st=st,teams=teams,days=ndays)
def dump():
    out={}
    for rk,R in RES.items():
        out[rk]=[dict(t=x['t'],net=x['net'],g=x['g'],na=x['na'],nd=x['nd'],cz=[round(c,1) for c in x['cz']],rows=[[fx(r['d']),r['act'],r['p'],r['how'],r['v'] and round(r['v'],1),r['n'],r['cnt'],re.sub('<[^>]+>','',r['now'])] for r in reversed(x['rows'])]) for x in R['teams']]
    json.dump(out,open(ROOT+'/data/live_moves.json','w'),ensure_ascii=False,indent=0)
dump()
if __name__=='__main__':
    for rk,R in RES.items():
        print(rk,R['lab'],fx(R['st']),[(SN[x['t']],x['net'],x['g'],x['na'],x['nd']) for x in R['teams']])
# ---------- 卡片 ----------
def ln_(p): return p.split()[-1] if not p.endswith(('Jr.','III','II')) else p.split()[-2]
def style(x):
    if not x['rows']: return ''
    gs=[r for r in x['rows'] if r['act']=='add' and '又放掉' in r['now']]
    good_add=max((r for r in x['plus'] if r['v'] is not None),key=lambda r:r['v'],default=None)
    bad_drop=max((r for r in x['minus'] if r['v'] is not None),key=lambda r:r['v'],default=None)
    good_drop=min((r for r in x['minus'] if r['v'] is not None),key=lambda r:r['v'],default=None)
    if x['na']==0: return '只丟不撿'
    if len(gs)>=4: return f'{len(gs)} 個過客'
    if good_add and good_add['v']>=2: return f'撿到 {ln_(good_add["p"])}'
    if bad_drop and bad_drop['v']>=2: return f'送走 {ln_(bad_drop["p"])} 的代價'
    if good_drop and good_drop['v']<=-5: return f'送走 {ln_(good_drop["p"])} 送對'
    if any(r['how']=='trade' for r in x['rows']): return '交易還沒開打'
    if all(r['v'] is None for r in x['rows']): return '還沒上場'
    return '小賺' if x['net']>0 else '小虧' if x['net']<0 else '打平'
def imp(cz):
    up=sorted([(c,k) for k,c in enumerate(cz) if c>=0.05],reverse=True)[:2]; dn=sorted([(c,k) for k,c in enumerate(cz) if c<=-0.05])[:2]
    s='<p class="mvimp">'
    if up: s+='<span class="mvup">變強：'+'、'.join(f'{CS[k]} {sg(c)}' for c,k in up)+'</span>'
    if dn: s+='<span class="mvdn">變弱：'+'、'.join(f'{CS[k]} {sg(c)}' for c,k in dn)+'</span>'
    return s+'</p>'
def auto_text(x,rk,rank,n):
    def lst(rs): return '、'.join(f'{r["p"]} {sg(r["v"])}' if r['v'] is not None else f'{r["p"]}（還沒上場）' for r in rs)
    pl=sorted(x['plus'],key=lambda r:-(r['v'] if r['v'] is not None else -99)); mi=sorted(x['minus'],key=lambda r:(r['v'] if r['v'] is not None else 99))
    gs=0
    def wv(rs):
        n=sum(r['n'] for r in rs if r['v'] is not None); return (sum(r['v']*r['n'] for r in rs if r['v'] is not None)/n if n else None),n
    up=max(range(9),key=lambda k:x['cz'][k]); dn=min(range(9),key=lambda k:x['cz'][k])
    parts=[]
    if pl: parts.append(f'撿進來的：{lst(pl[:4])}'+('等' if len(pl)>4 else ''))
    if mi: parts.append(f'送走的：{lst(mi[:4])}'+('等' if len(mi)>4 else ''))
    wa,na=wv(pl); wd,nd=wv(mi)
    parts.append(f'補進 {na} 場加權平均 {sg(wa)}' if na else '補進異動後都還沒上場')
    parts.append(f'送走的 {nd} 場加權平均 {sg(wd)}' if nd else '送走的人之後都沒出賽')
    if x['cz'][up]>=0.05 or x['cz'][dn]<=-0.05: parts.append(f'{CS[up]} {sg(x["cz"][up])}、{CS[dn]} {sg(x["cz"][dn])}')
    tail=f'淨效益 {sg(x["net"])}'+('，這段期間最高。' if rank==1 else '，這段期間最低。' if rank==n else '。')
    g=x['g']; best=pl[0] if pl and pl[0]['v'] is not None else None; worst=mi[-1] if mi and mi[-1]['v'] is not None else None
    if g in('S','A'): title=f'{ln_(best["p"])} 撐起 {sg(x["net"])}' if best and best['v']>=2 else f'送得比撿得好，{sg(x["net"])}'
    elif g=='B': title='小賺也是賺'
    elif g=='C': title='忙了一圈，原地踏步' if x['na']+x['nd']>=6 else '沒什麼動，也沒什麼差'
    elif g=='D': title=f'送走 {ln_(worst["p"])} 送出問題' if worst and worst['v']>0 else '撿來的還沒開機'
    else: title=f'{x["na"]} 次加入換來 {sg(x["net"])}'
    return title,'；'.join(parts)+'。'+tail
def card(x,rk,rank,n,TXT):
    t=x['t']
    if not x['rows']: return f'<article class="mv idle"><header><h4>{tmh(t)}</h4></header><p class="mv-t">這段期間沒有任何加入或釋出。</p></article>'
    cls='good' if x['g'] in 'SAB' else 'mid' if x['g']=='C' else 'bad'
    trs=''
    for r in reversed(x['rows']):
        act=('交易換入' if r['act']=='add' else '交易換出') if r['how']=='trade' else ('加入' if r['act']=='add' else '釋出')
        nowt=r['now'].replace(f'，現在在 {tmh(t)}','')
        if r['how']=='trade' and r['act']=='drop': nowt=re.sub(r'被 (.*) 撿走',r'換到 \1',nowt)
        trs+=f'<tr class="{"ad" if r["act"]=="add" else "dr"}"><td class="num">{fx(r["d"])}</td><td class="mva">{act}</td><th scope="row" class="pn">{html.escape(r["p"])}</th><td class="num">{sgt(r["v"]) if r["v"] is not None else "—"}</td><td class="num">{r["n"]}</td><td class="mvcnt">{r["cnt"]}</td><td class="mvnow">{nowt}</td></tr>'
    title,txt=TXT.get(rk,{}).get(SN[t]) or auto_text(x,rk,rank,n)
    title=TXT.get('titles',{}).get(rk,{}).get(SN[t],title)   # 12/18：小標每版手寫，要有梗、彼此不同
    if not (TXT.get(rk,{}).get(SN[t]) or TXT.get('titles',{}).get(rk,{}).get(SN[t])): raise SystemExit(f'異動卡 {rk} {SN[t]} 缺手寫小標（12/20 規則：不准用自動模板）')
    return (f'<article class="mv {cls}"><header><h4><span class="mv-r num">{rank}</span>{tmh(t)}</h4><span class="grade g-{x["g"]}" title="淨效益 {sgt(x["net"])}">{x["g"]}</span><span class="mv-net">淨效益 <b class="num">{sgt(x["net"])}</b></span><span class="mv-n num">+{x["na"]} / −{x["nd"]}</span><span class="mvbr"></span><span class="mvsty">{html.escape(title)}</span></header>'
            f'{imp(x["cz"])}<div class="scroll mvsc"><table class="ptab mvct"><thead><tr><th>日期</th><th>動作</th><th>球員</th><th>異動後每場價值</th><th>場數</th><th>計入</th><th>現在</th></tr></thead><tbody>{trs}</tbody></table></div><p class="mv-t">{txt}</p></article>')
def render(TXT):
    h=''
    for k,(rk,lab,days) in enumerate(RNG):
        R=RES[rk]; act=[x for x in R['teams'] if x['rows']]; n=len(act)
        rng=f'{lab}（{fx(R["st"])}–{fx(TODAY)}）' if days else f'整季（開季至 {fx(TODAY)}）'
        h+=f'<div class="rngv{" on" if k==0 else ""}" data-rng="{rk}"><h4 class="mvh">{rng}</h4><div class="mvgrid">'
        h+=''.join(card(x,rk,i+1,n,TXT) for i,x in enumerate(R['teams']))+'</div></div>'
    return h
