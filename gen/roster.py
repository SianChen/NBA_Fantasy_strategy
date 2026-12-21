# 陣容與球員（12/17 重建）：各隊每場價值前 13 人（含傷停，達期間門檻者）＋聯盟前 20 名
import json,os,re,sys,html
sys.path.insert(0,os.path.dirname(__file__)); from mvlog import val
ROOT=os.path.join(os.path.dirname(__file__),'..'); RAW=ROOT+'/data/raw/'+os.environ['RAW']+'/'
SN={1:'叫爸爸',2:'功夫',3:'YUMA',4:'OH',5:'CBC',6:'啞唬',7:'唐粉',8:'TWCA',9:'金融',10:'閃身步',11:'波波',12:'瑰骰'}
FULL={'叫爸爸🥵':1,'功夫肯尼':2,'YUMA':3,'OH MY GAWD 💅':4,'CBC':5,'啞唬奇摩管理員':6,'唐粉俱樂部':7,'TWCA Paladin':8,'金融監督管理委員會主委':9,'閃身步 蝦嘎啦嘎嘣':10,'波波維奇娶徒弟前妻':11,'瑰骰狠大':12}
import wkstand; STAND=wkstand.stand()   # 季初至今戰績名次（12/21 起由 data/weeks.txt 算）
RNG=[('w1','L7',2,'S_AL7'),('w2','L14',4,'S_AL14'),('w4','L30',7,'S_AL30'),('all','S',10,'S_AS_2026')]
H=open(ROOT+'/index.html').read()
PD=json.loads(re.search(r'<script[^>]*id="pldata"[^>]*>(.*?)</script>',H,re.S).group(1))['D']
def st(x): a=x.replace('/',' ').split(); return [float(v) for v in a] if len(a)==11 else None
POOL={k:{} for _,_,_,k in RNG}
for ln in open(RAW+'rkraw.txt').read().splitlines()+open(RAW+'rkraw2.txt').read().splitlines():
    p=ln.split('|')
    if p[0] not in POOL: continue
    s=st(p[8]); nb,ps=p[2].split(' - ')
    POOL[p[0]][p[1]]=dict(n=p[1],t=nb,ps=ps,st=p[3],own=FULL.get(p[4]),g=int(p[5]),yr=int(p[6]),mn=p[7],s=s,v=val(s) if s else None)
def sg(v): return f'{v:+.1f}'.replace('-','−')
def fg(m,a): return (f'{m/a:.3f}'.lstrip('0') if m<a else f'{m/a:.3f}') if a else '—'
def tmh(t): return f'<span class="tm tm{t}">{SN[t]}</span>'
OUT={}
outs={t:'、'.join(f'{html.escape(n)}<em class="st st-{d["st"].lower()}">{d["st"]}</em>' for n,d in PD.items() if d.get('oc')==t and d['st'] in('O','Q')) for t in SN}
for rk,key,TH,pk in RNG:
    rows=[]
    for t in SN:
        ps=[(n,d[key]) for n,d in PD.items() if d.get('oc')==t and d[key] and d[key][0]>=TH and d[key][1]]
        ps.sort(key=lambda x:-x[1][2]); top=ps[:13]
        tot=[sum(x[1][1][k] for x in top) for k in range(11)]
        rows.append(dict(t=t,n=len(ps),v=round(sum(x[1][2] for x in top),1),tot=tot,names={x[0] for x in top}))
    # 聯盟前 25／50（同期間、同門檻）
    pool={n:x for n,x in POOL[pk].items()}
    for n,d in PD.items():
        if n not in pool and d[key] and d[key][1]: pool[n]=dict(n=n,t=d['t'],ps=d['ps'],st=d['st'],own=d.get('oc'),g=d[key][0],yr=None,mn='—',s=d[key][1],v=d[key][2])
    for n,x in pool.items():
        if n in PD and PD[n].get('oc'): x['own']=PD[n]['oc']
    q=sorted([x for x in pool.values() if x['g']>=TH and x['v'] is not None],key=lambda x:-x['v'])
    t25={x['n'] for x in q[:25]}; t50={x['n'] for x in q[:50]}
    for r in rows:
        r['t25']=sum(1 for n,d in PD.items() if d.get('oc')==r['t'] and n in t25); r['t50']=sum(1 for n,d in PD.items() if d.get('oc')==r['t'] and n in t50)
    # 九類名次
    def catv(r,k):
        T=r['tot']
        return [T[0]/T[1] if T[1] else 0,T[2]/T[3] if T[3] else 0,T[4],T[5],T[6],T[7],T[8],T[9],-T[10]][k]
    for k in range(9):
        srt=sorted(rows,key=lambda r:-catv(r,k))
        for i,r in enumerate(srt): r.setdefault('cr',[0]*9)[k]=i+1
    rows.sort(key=lambda r:-r['v'])
    lo=min(min(r['v'] for r in rows),0); hi=max(max(r['v'] for r in rows),0); kk=90/(hi-lo) if hi>lo else 1; z0=5+(-lo)*kk
    tr=''
    for i,r in enumerate(rows):
        w=abs(r['v'])*kk
        bar=f'<i class="pos" style="left:{z0:.1f}%;width:{w:.1f}%"></i>' if r['v']>=0 else f'<i class="neg" style="left:{z0-w:.1f}%;width:{w:.1f}%"></i>'
        mini=''.join(f'<span class="mc {"g" if c<=6 else "b"}" style="--p:{abs(c-6.5)*10:.0f}%">{c}</span>' for c in r['cr'])
        sh=f'<small class="rshort">期間內只有 {r["n"]} 人達場數門檻</small>' if r['n']<13 else ''
        tr+=f'<tr><th scope="row" class="stk"><span class="rk num">{i+1}</span>{tmh(r["t"])}{sh}</th><td class="rv"><span class="rvtrk" style="--z0:{z0:.1f}%">{bar}</span><b class="num">{sg(r["v"])}</b></td><td class="num">{r["t25"]}</td><td class="num">{r["t50"]}</td><td class="num">{STAND[r["t"]]}</td><td><span class="mini">{mini}</span></td><td class="outs">{outs[r["t"]]}</td></tr>\n'
    # 聯盟前 20
    top=q[:20]; cut=top[-1]['v']
    exc=sorted([x for x in pool.values() if 0<x['g']<TH and x['v'] is not None and x['v']>=cut],key=lambda x:-x['v'])
    pr=''
    for i,x in enumerate(top):
        s=x['s']; own=tmh(x['own']) if x['own'] else ('自由球員' if x['n'] not in PD or PD[x['n']].get('fa') else '')
        pr+=(f'<tr><td class="num">{i+1}</td><th scope="row" class="pn">{html.escape(x["n"])}<span class="nba">{x["t"]} · {x["ps"]}</span></th><td>{own}</td><td class="num val">{sg(x["v"])}</td><td class="num yr">{x["yr"] or "—"}</td><td class="num">{x["g"]}</td><td class="num">{x["mn"]}</td>'
             f'<td class="num fgc">{fg(s[0],s[1])}<small>{s[0]:.1f}/{s[1]:.1f}</small></td><td class="num fgc">{fg(s[2],s[3])}<small>{s[2]:.1f}/{s[3]:.1f}</small></td>'+''.join(f'<td class="num">{s[k]:.1f}</td>' for k in range(4,11))+'</tr>\n')
    OUT[rk]=dict(team=tr,top=pr,exc='、'.join(f'{html.escape(x["n"])}（{x["g"]} 場）' for x in exc),rows=[(SN[r['t']],r['v'],r['n'],r['t25'],r['t50'],r['cr']) for r in rows],top20=[(x['n'],round(x['v'],1),x['g']) for x in top])
json.dump(OUT,open(ROOT+'/data/live_roster.json','w'),ensure_ascii=False)
for rk in OUT: print(rk,OUT[rk]['rows'][:4],OUT[rk]['top20'][:3],OUT[rk]['exc'])
# ---------- 近期表現 ----------
LAB={'w1':'近 7 天','w2':'近 14 天','w4':'近 30 天','all':'本季'}
def pn(n,d,extra): return f'<span class="pn">{html.escape(n)}<span class="nba">{tmh(d["oc"])} · {extra}</span></span>'
# 12/21：近期表現自己也放一排期間按鈕（和本區最上面那排同步）。之前只有區塊最上面有，使用者在下方切的是「聯盟前 20」那排，近期表現的冷熱一直停在「季初至今」
blk='\n<div class="rrbar" data-gc="l7" role="group" aria-label="近期表現統計期間">'+''.join(f'<button type="button" data-rng="{k}" aria-pressed="{"true" if k=="w2" else "false"}">{t}</button>' for k,t in [('w1','最近一週'),('w2','最近兩週'),('w4','最近一個月'),('all','季初至今')])+'</div>\n'
for rk,key,TH,pk in RNG:
    own=[(n,d) for n,d in PD.items() if d.get('oc') and d[key] and d[key][0]>=TH and d[key][1]]
    own.sort(key=lambda x:-x[1][key][2])
    tb=''.join(f'<tr><td class="num">{i+1}</td><th scope="row" class="pn">{html.escape(n)}<span class="nba">{d["t"]} · {tmh(d["oc"])}</span></th><td class="num">{d[key][0]}</td><td class="num">{d[key][1][5]:.1f}</td><td class="num">{d[key][1][6]:.1f}</td><td class="num">{d[key][1][7]:.1f}</td><td class="num">{sg(d[key][2])}</td></tr>' for i,(n,d) in enumerate(own[:10]))
    on=' on' if rk=='w2' else ''
    blk+=f'<div class="rrv{on}" data-rng="{rk}">\n  <div class="pgrid3">\n    <section class="ptop">\n      <h3>{LAB[rk]}表現最好的 10 位</h3>\n      <div class="scroll">\n        <table class="ptab">\n          <thead><tr><th scope="col">#</th><th scope="col">球員</th><th scope="col">場</th><th scope="col">PTS</th><th scope="col">REB</th><th scope="col">AST</th><th scope="col">價值</th></tr></thead>\n          <tbody>{tb}</tbody>\n        </table>\n      </div>\n    </section>\n'
    if rk=='all':
        blk+='    <section class="plist"><h3>冷熱比較</h3><p>冷熱是拿期間數據和本季比，「季初至今」本身就是本季，請切換到最近一週／兩週／一個月查看。</p>\n    </section>\n  </div></div>\n'
        continue
    dl=[(n,d,d[key][2]-d['S'][2]) for n,d in own if d['S'][0]>=5 and d['S'][2] is not None]
    hot=sorted(dl,key=lambda x:-x[2])[:8]; cold=sorted(dl,key=lambda x:x[2])[:8]
    blk+=f'    <section class="plist"><h3>{LAB[rk]}最熱</h3><p>{LAB[rk]}每場價值比本季多最多（本季至少 5 場、{LAB[rk]}至少 {TH} 場）。</p><ol>\n'+''.join(f'<li>{pn(n,d,str(d[key][0])+" 場")}<b class="num pos">{sg(x)}</b></li>\n' for n,d,x in hot)+'</ol>\n    </section>\n'
    blk+=f'    <section class="plist"><h3>{LAB[rk]}最冷</h3><p>{LAB[rk]}每場價值比本季少最多。</p><ol>\n'+''.join(f'<li>{pn(n,d,str(d[key][0])+" 場")}<b class="num neg">{sg(x)}</b></li>\n' for n,d,x in cold)+'</ol>\n    </section>\n  </div>\n</div>\n'
OUT['l7']=blk
json.dump(OUT,open(ROOT+'/data/live_roster.json','w'),ensure_ascii=False)
