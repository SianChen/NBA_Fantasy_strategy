# 歷史分析重建（12/21）：九類熱度表、H2H 對戰矩陣、戰力分級、各隊點評的數據部分，全部從 data/weeks.txt 算到第 WEEK-1 週。
# 12/17 舊程式遺失後這幾區一直停在第 1–7 週；這支取代它。用 HIST_LAST=7 可以重算第 1–7 週，和舊版逐格比對（gen/history_check.py）。
# 產出 data/live_hist.json；文字（分級說明、聯盟觀察）由 render 階段 patch_hist.py 從 WK_TEXT 套用。
import os,json,html,sys,statistics,re
ROOT=os.path.join(os.path.dirname(__file__),'..')
WEEK=int(os.environ['WEEK']); LAST=int(os.environ.get('HIST_LAST',WEEK-1))
SN={1:'叫爸爸',2:'功夫',3:'YUMA',4:'OH',5:'CBC',6:'啞唬',7:'唐粉',8:'TWCA',9:'金融',10:'閃身步',11:'波波',12:'瑰骰'}
FULL={1:'叫爸爸🥵',2:'功夫肯尼',3:'YUMA',4:'OH MY GAWD',5:'CBC',6:'啞唬奇摩管理員',7:'唐粉俱樂部',8:'TWCA Paladin',9:'金融監督管理委員會主委',10:'閃身步 蝦嘎啦嘎嘣',11:'波波維奇娶徒弟前妻',12:'瑰骰狠大'}
WB={1:('10/20','10/25'),2:('10/26','11/1'),3:('11/2','11/8'),4:('11/9','11/15'),5:('11/16','11/22'),6:('11/23','11/29'),7:('11/30','12/13'),8:('12/14','12/20'),9:('12/21','12/27'),10:('12/28','1/3'),11:('1/4','1/10'),12:('1/11','1/17')}
DOUBLE={7}
CATS=['FG%','FT%','3PTM','PTS','REB','AST','ST','BLK','TO']
def tm(t,full=False): return f'<span class="tm tm{t}">{FULL[t] if full else SN[t]}</span>'
def nums(s): return [float(x) for x in s.replace('/',' ').split()]
W={}
for ln in open(ROOT+'/data/weeks.txt'):
    ln=ln.strip()
    if not ln or ln.startswith('#'): continue
    wk,ab,g,sa,sb,res=ln.split('|')[:6]; w=int(wk[1:]); a,b=map(int,ab.split(','))
    wa,wb=map(int,res.split('-'))
    W.setdefault(w,{}); W[w][a]=dict(s=nums(sa),w=wa,l=wb,t=9-wa-wb); W[w][b]=dict(s=nums(sb),w=wb,l=wa,t=9-wa-wb)
for w in range(1,LAST+1): assert w in W and len(W[w])==12,f'第 {w} 週資料不完整'
def cv(x): return [x[0]/x[1] if x[1] else 0,x[2]/x[3] if x[3] else 0]+x[4:11]
def lab(a,b):
    d=f'{WB[a][0]}–{WB[b][1]}'; dbl=[x for x in DOUBLE if a<=x<=b]
    if a==b: return f'第 {a} 週（{d}{"，兩週一輪" if dbl else ""}）'
    return f'第 {a}–{b} 週（{d}{"，第 "+str(dbl[0])+" 週兩週一輪" if dbl and a>1 else ""}）'
PER={'w1':(LAST,LAST),'w2':(max(1,LAST-1),LAST),'w4':(max(1,LAST-3),LAST),'all':(1,LAST)}
def tot(a,b):
    T={}
    for t in SN:
        s=[0.]*11
        for w in range(a,b+1):
            for i,v in enumerate(W[w][t]['s']): s[i]+=v
        T[t]=s
    return T
def ranks(V):
    # V[t]=9 類數值；回傳 avg 名次（並列取平均）與標籤（並列顯示 T+最小名次）
    R={t:[0]*9 for t in V}; L={t:['']*9 for t in V}
    for i in range(9):
        key=lambda t:(V[t][i] if i==8 else -V[t][i])
        srt=sorted(V,key=key); k=0
        while k<len(srt):
            j=k
            while j+1<len(srt) and abs(V[srt[j+1]][i]-V[srt[k]][i])<1e-12: j+=1
            av=(k+1+j+1)/2
            for x in srt[k:j+1]: R[x][i]=av; L[x][i]=(f'T{int(av)}' if j>k else f'{k+1}')   # 並列標平均名次取整（三隊並列 3–5 名標 T4）
            k=j+1
    return R,L
def pfmt(r): return f'{abs(6.5-r)*10:.0f}%'
def cell_cls(r): return 'g' if r<6.5 else 'b'
def fmtc(i,v): return (f'{v:.3f}'.lstrip('0') if v<1 else f'{v:.3f}') if i<2 else f'{int(round(v)):,}'
def roto_str(x): return f'{x:g}'
def h2h(V,a,b):
    w=l=t=0
    for i in range(9):
        d=(V[a][i]-V[b][i])*(-1 if i==8 else 1)
        if abs(d)<1e-12: t+=1
        elif d>0: w+=1
        else: l+=1
    return w,l,t
def rec_s(w,l,t): return f'{w}-{l}'+(f'-{t}' if t else '')
# 同 Roto 時依第 1–LAST 週實際戰績（類別勝率）排，和舊版一致
ACT={t:sum(W[w][t]['w']+.5*W[w][t]['t'] for w in range(1,LAST+1)) for t in SN}
OUT={'labs':{rk:lab(*PER[rk]) for rk in PER},'last':LAST,'per':{}}
for rk,(a,b) in PER.items():
    T=tot(a,b); V={t:cv(T[t]) for t in SN}
    R,L=ranks(V); roto={t:sum(13-r for r in R[t]) for t in SN}
    order=sorted(SN,key=lambda t:(-roto[t],-ACT[t]))
    # 熱度表
    rows=''
    for i,t in enumerate(order):
        rows+=f'<tr><th scope="row" class="stk"><span class="rk num">{i+1}</span>{tm(t)}</th>'+''.join(f'<td class="hc {cell_cls(R[t][k])}" style="--p:{pfmt(R[t][k])}"><span class="v num">{fmtc(k,V[t][k])}</span><span class="r num">{L[t][k]}</span></td>' for k in range(9))+f'<td class="tot num">{roto_str(roto[t])}</td></tr>\n'
    heat=f'<div class="rngv{" on" if rk=="all" else ""}" data-rng="{rk}"><table><thead><tr><th scope="col" class="stk">隊伍</th>'+''.join(f'<th scope="col" class="num">{c}</th>' for c in CATS)+'<th scope="col">Roto</th></tr></thead>\n<tbody>\n'+rows+'</tbody></table></div>'
    # 矩陣
    sim={t:[0,0,0] for t in SN}; cat={t:[0,0,0] for t in SN}; depth={t:[0,0,0,0] for t in SN}
    mrows=''
    for t in order:
        tds=''
        for u in order:
            if u==t: tds+='<td class="mx self" aria-hidden="true">·</td>'; continue
            w,l,tt=h2h(V,t,u); s=rec_s(w,l,tt)
            for k,v in enumerate((w,l,tt)): cat[t][k]+=v
            if w>l: sim[t][0]+=1; depth[t][0 if w-l>=3 else 1]+=1
            elif w<l: sim[t][1]+=1; depth[t][3 if l-w>=3 else 2]+=1
            else: sim[t][2]+=1
            cls='g' if w>l else 'b' if w<l else 'e'; st='' if cls=='e' else f' style="--p:{min(55,7+11*abs(w-l))}%"'
            tds+=f'<td class="mx {cls}"{st}><button type="button" class="num" data-a="{t-1}" data-b="{u-1}" aria-label="{SN[t]} 對 {SN[u]} {s}">{s}</button></td>'
        mrows+=f'<tr><th scope="row" class="stk">{tm(t)}</th>{tds}<td class="mrec num">{rec_s(*sim[t])}</td></tr>\n'
    mat=f'<div class="rngv{" on" if rk=="all" else ""}" data-rng="{rk}"><table><thead><tr><th scope="col" class="stk">本隊 ＼ 對手</th>'+''.join(f'<th scope="col">{tm(u)}</th>' for u in order)+'<th scope="col">戰績</th></tr></thead><tbody>\n'+mrows+'</tbody></table></div>'
    sd=[statistics.pstdev([V[t][k] for t in SN]) for k in range(9)]
    mxr=dict(v=[V[t] for t in sorted(SN)],sd=sd,init=[order[0]-1,order[1]-1])
    def trow(i,t): return (f'<li class="trow">\n  <span class="rk num">{i}</span>\n  <span class="tn"><span class="nm">{tm(t,True)}</span></span>\n  <span class="bar"><span class="trk"><i style="width:{roto[t]/108*100:.1f}%"></i></span><b class="num">{roto_str(roto[t])}</b></span>\n'
                           f'  <span class="rec num">{rec_s(*sim[t])}</span>\n  <span class="depth"><i class="d sw num">{depth[t][0]}</i><i class="d nw num">{depth[t][1]}</i><i class="d nl num">{depth[t][2]}</i><i class="d sl num">{depth[t][3]}</i></span>\n</li>')
    OUT['per'][rk]=dict(heat=heat,mat=mat,mxr=mxr,order=order,roto=roto,ranks=R,labels=L,V=V,sim=sim,cat=cat,depth=depth,
                        trows={t:trow(i+1,t) for i,t in enumerate(order)})
# 分級（季初至今）：依 Roto 由高到低，在三個最大的分數落差切成四段
al=OUT['per']['all']; o=al['order']; rt=al['roto']
gaps=sorted(range(len(o)-1),key=lambda i:-(rt[o[i]]-rt[o[i+1]]))[:3]; cuts=sorted(g+1 for g in gaps)
groups=[o[a:b] for a,b in zip([0]+cuts,cuts+[len(o)])]
OUT['tiers']=[dict(teams=g,lo=rt[g[-1]],hi=rt[g[0]]) for g in groups]
OUT['V_all']={t:al['V'][t] for t in SN}
json.dump(OUT,open(ROOT+('/data/live_hist_check.json' if os.environ.get('HIST_LAST') else '/data/live_hist.json'),'w'),ensure_ascii=False)
print('hist',LAST,[(SN[t],roto_str(rt[t]),rec_s(*al['sim'][t])) for t in o],[[SN[t] for t in g] for g in groups])

# ---------- 各隊點評卡（季初至今；需要 pldata／roster／gm／advice，所以 data 階段排在它們之後） ----------
if os.environ.get('HIST_LAST'): sys.exit(0)
def beat(x,y,i):
    if abs(x-y)<1e-12: return .5
    return 1. if ((x<y) if i==8 else (x>y)) else 0.
for w in W:
    C={t:cv(W[w][t]['s']) for t in W[w]}
    for t in W[w]: W[w][t]['e']=sum(beat(C[t][i],C[u][i],i) for u in W[w] if u!=t for i in range(9))/11
H=open(ROOT+'/index.html').read()
PD=json.loads(re.search(r'<script[^>]*id="pldata"[^>]*>(.*?)</script>',H,re.S).group(1))['D']
RO=json.load(open(ROOT+'/data/live_roster.json')); GM=json.load(open(ROOT+'/data/live_gm.json')); AD=json.load(open(ROOT+'/data/live_advice.json'))
TID={v:k for k,v in SN.items()}
ros={TID[r[0]]:r for r in RO['w2']['rows']}; rosrk={t:i+1 for i,t in enumerate(sorted(ros,key=lambda t:-ros[t][1]))}
TAG={TID[k]:re.search(r'class="tag">([^<]+)<',v['hdr']).group(1) for k,v in AD['info'].items()}
st={}
for t in SN:
    ws=[W[w][t] for w in range(1,LAST+1)]
    st[t]=dict(w=sum(x['w'] for x in ws),l=sum(x['l'] for x in ws),t=sum(x['t'] for x in ws),e=sum(x['e'] for x in ws),sp=[x['e'] for x in ws])
    st[t]['act']=st[t]['w']+.5*st[t]['t']; st[t]['luck']=st[t]['act']-st[t]['e']
stand=sorted(SN,key=lambda t:(-st[t]['act'],-st[t]['e']))
rotork={t:i+1 for i,t in enumerate(al['order'])}
def strip(rr,lab):
    return '<div class="strip">'+''.join(f'<span class="sc {cell_cls(r)}" style="--p:{pfmt(r)}"><em>{CATS[k]}</em><b class="num">{l}</b></span>' for k,(r,l) in enumerate(zip(rr,lab)))+'</div>'
def sgn(v): return f'{v:+.1f}'.replace('-','−')
cards=''; CARD={}
for i,t in enumerate(stand):
    R_,L_=al['ranks'][t],al['labels'][t]
    idx=sorted(range(9),key=lambda k:R_[k]); best=idx[:3]; worst=idx[::-1][:2]
    s_=st[t]; d=s_['act']-s_['e']
    take=(f'{LAST} 週戰績 {s_["w"]}-{s_["l"]}-{s_["t"]} 第 {i+1}，{LAST} 週預期勝類 {s_["e"]:.1f}，{"多" if d>=0 else "少"} {abs(d):.1f} 類。'
          f'累計實力 Roto 第 {rotork[t]}，最強 '+'、'.join(f'{CATS[k]}（第 {L_[k]}）' for k in best)+'，最弱 '+'、'.join(f'{CATS[k]}（第 {L_[k]}）' for k in worst)+
          '。每週對全聯盟勝類 '+'→'.join(f'{x:.1f}' for x in s_['sp'])+'。')
    cr=ros[t][5]; crl=[str(x) for x in cr]
    own=[(n,p) for n,p in PD.items() if p.get('oc')==t]
    core=sorted([x for x in own if x[1]['S'][2] is not None],key=lambda x:-x[1]['S'][2])[:3]
    inj=[(n,p) for n,p in own if p.get('st') in ('O','Q','D','OFS','P')]
    dl=[(n,p['L14'][2]-p['S'][2]) for n,p in own if p['L14'] and p['L14'][0]>=4 and p['L14'][2] is not None and p['S'][0]>=5 and p['S'][2] is not None]
    up=max(dl,key=lambda x:x[1]) if dl else None; dn=min(dl,key=lambda x:x[1]) if dl else None
    def rkn(p): return f'（第 <span class="num">{p["rk"]}</span>）' if p.get('rk') else ''
    kv=(f'    <div><dt>模擬戰績</dt><dd><span class="num">{rec_s(*al["sim"][t])}</span>　類別 <span class="num">{"-".join(str(x) for x in al["cat"][t])}</span>　Roto <span class="num">{roto_str(al["roto"][t])}</span></dd></div>\n'
        f'    <div><dt>陣容強度</dt><dd>第 <span class="num">{rosrk[t]}</span>（前 13 人近 14 天 <span class="num">{sgn(ros[t][1])}</span>），前 25 名 <span class="num">{ros[t][3]}</span> 位</dd></div>\n'
        f'    <div><dt>核心球員</dt><dd>'+'、'.join(f'{html.escape(n)}{rkn(p)}' for n,p in core)+'</dd></div>\n'
        f'    <div><dt>傷停與存疑</dt><dd>'+('、'.join(f'{html.escape(n)} {p["st"]}{rkn(p)}' for n,p in inj) or '無')+'</dd></div>\n'
        f'    <div><dt>近 14 天</dt><dd>'+(f'↑ {html.escape(up[0])} <span class="num">{sgn(up[1])}</span>　↓ {html.escape(dn[0])} <span class="num">{sgn(dn[1])}</span>' if up else '—')+'</dd></div>\n'
        f'    <div><dt>異動</dt><dd><span class="num">{GM["ST"][str(t)]["n"]}</span> 次</dd></div>\n')
    cards+=(f'<article class="card">\n  <header class="card-h"><span class="crk num">{i+1}</span><div class="ct"><h3>{tm(t,True)}</h3></div><span class="tag">{TAG[t]}</span></header>\n'
            f'  <p class="strip-l">{LAST} 週累計九類名次</p>{strip(R_,L_)}\n'
            f'  <p class="strip-l">目前陣容九類名次（前 13 人近 14 天場均，含傷停）</p>{strip([float(x) for x in cr],crl)}\n'
            f'  <p class="take">{take}</p>\n  <dl class="kv">\n{kv}  </dl>\n</article>\n')
    CARD[SN[t]]=dict(rank=i+1,rec=[s_['w'],s_['l'],s_['t']],e=round(s_['e'],1),luck=round(s_['luck'],1),roto=al['roto'][t],rotork=rotork[t],sim=rec_s(*al['sim'][t]),best=[(CATS[k],L_[k]) for k in best],worst=[(CATS[k],L_[k]) for k in worst],sp=[round(x,2) for x in s_['sp']])
OUT['cards']=cards; OUT['card_facts']=CARD
OUT['tier_facts']=[[(SN[t],roto_str(al['roto'][t]),rec_s(*al['sim'][t]),CARD[SN[t]]['rank'],CARD[SN[t]]['luck']) for t in g['teams']] for g in OUT['tiers']]
json.dump(OUT,open(ROOT+'/data/live_hist.json','w'),ensure_ascii=False)
print('cards ok'); print(json.dumps(OUT['tier_facts'],ensure_ascii=False))
for k,v in CARD.items(): print(k,v)
