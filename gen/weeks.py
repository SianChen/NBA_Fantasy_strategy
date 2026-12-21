# 歷週終局（12/21 重建）：讀 data/weeks.txt（Yahoo matchup?week=N 六組終局），算每週戰績、出賽、對全聯盟勝類；
# 產出：實際戰績與運氣（四個期間）、第 N 週戰況回顧（卡片＋實力排行）、GM 戰績／實力分項、戰績名次。
# 用法：WEEK=<本週> python3 gen/weeks.py   （回顧的是 WEEK-1）
import os,re,json,html,sys
sys.path.insert(0,os.path.dirname(__file__))
ROOT=os.path.join(os.path.dirname(__file__),'..')
WEEK=int(os.environ['WEEK']); LAST=WEEK-1
SN={1:'叫爸爸',2:'功夫',3:'YUMA',4:'OH',5:'CBC',6:'啞唬',7:'唐粉',8:'TWCA',9:'金融',10:'閃身步',11:'波波',12:'瑰骰'}
WB={1:('10/20','10/25'),2:('10/26','11/1'),3:('11/2','11/8'),4:('11/9','11/15'),5:('11/16','11/22'),6:('11/23','11/29'),7:('11/30','12/13'),8:('12/14','12/20'),9:('12/21','12/27'),10:('12/28','1/3')}
DOUBLE={7}
CATS=['FG%','FT%','3PTM','PTS','REB','AST','ST','BLK','TO']
def tm(t): return f'<span class="tm tm{t}">{SN[t]}</span>'
def nums(s): a=s.replace('/',' ').split(); return [float(x) for x in a]
def cv(x): return [x[0]/x[1] if x[1] else 0,x[2]/x[3] if x[3] else 0]+x[4:11]
W={}   # W[w][t]=dict(s=11 數, g=出賽, op=對手, w,l,t)
for ln in open(ROOT+'/data/weeks.txt'):
    ln=ln.strip()
    if not ln or ln.startswith('#'): continue
    wk,ab,g,sa,sb,res=ln.split('|')[:6]; w=int(wk[1:]); a,b=map(int,ab.split(',')); g=list(map(int,g.split(',')))
    wa,wb=map(int,res.split('-')); tt=9-wa-wb
    W.setdefault(w,{})
    W[w][a]=dict(s=nums(sa),g=g[1],op=b,w=wa,l=wb,t=tt); W[w][b]=dict(s=nums(sb),g=g[3],op=a,w=wb,l=wa,t=tt)
for w in range(1,LAST+1):
    assert w in W and len(W[w])==12, f'第 {w} 週資料不完整'
# 對全聯盟勝類
def beat(x,y,i):
    if abs(x-y)<1e-12: return .5
    return 1. if ((x<y) if i==8 else (x>y)) else 0.
for w in W:
    C={t:cv(W[w][t]['s']) for t in W[w]}
    for t in W[w]:
        W[w][t]['e']=sum(beat(C[t][i],C[u][i],i) for u in W[w] if u!=t for i in range(9))/11
        W[w][t]['c']=C[t]
# 期間
def lab(a,b):
    d=f'{WB[a][0]}–{WB[b][1]}'; dbl=[x for x in DOUBLE if a<=x<=b]
    if a==b: return f'第 {a} 週（{d}{"，兩週一輪" if dbl else ""}）'
    return f'第 {a}–{b} 週（{d}{"，第 "+str(dbl[0])+" 週兩週一輪" if dbl and a>1 else ""}）'
PER={'w1':(LAST,LAST),'w2':(LAST-1,LAST),'w4':(LAST-3,LAST),'all':(1,LAST)}
R=json.load(open(ROOT+'/data/live_roster.json'))
ROSRK={next(k for k,v in SN.items() if v==r[0]):i+1 for i,r in enumerate(sorted(R['w2']['rows'],key=lambda r:-r[1]))}
import mvtab as M
ADDS={t:sum(1 for e in ev if e[1]=='add' and e[3]!='trade') for t,ev in M.EV.items()}
def agg(a,b):
    out={}
    for t in SN:
        ws=[W[w][t] for w in range(a,b+1)]
        out[t]=dict(w=sum(x['w'] for x in ws),l=sum(x['l'] for x in ws),t=sum(x['t'] for x in ws),e=sum(x['e'] for x in ws),g=sum(x['g'] for x in ws),sp=[x['e'] for x in ws])
        out[t]['act']=out[t]['w']+.5*out[t]['t']; out[t]['luck']=out[t]['act']-out[t]['e']
    srk=sorted(SN,key=lambda t:-out[t]['e'])
    for i,t in enumerate(srk): out[t]['srk']=i+1
    order=sorted(SN,key=lambda t:(-out[t]['act'],-out[t]['e']))
    return out,order
def spark(v):
    if len(v)==1: return f'<span class="num sp1">{v[0]:.1f}</span>'
    n=len(v); xs=[4+66*i/(n-1) for i in range(n)]; ys=[30-x*26/9 for x in v]
    pts=' '.join(f'{x:.1f},{y:.1f}' for x,y in zip(xs,ys)); cs=''.join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.2"/>' for x,y in zip(xs,ys))
    return f'<svg class="spark" viewBox="0 0 74 34" width="74" height="34" aria-label="每週對全聯盟平均勝類"><line x1="0" x2="74" y1="17.0" y2="17.0" class="mid"/><polyline points="{pts}"/>{cs}</svg>'
TH='<thead><tr><th scope="col" class="stk">名次　隊伍</th><th scope="col">戰績</th><th scope="col">預期勝類</th><th scope="col">運氣（實際 − 預期）</th><th scope="col">每週走勢</th><th scope="col">實力名次</th><th scope="col">陣容名次</th><th scope="col">出賽</th><th scope="col">異動</th></tr></thead>'
STAND={}; PERDATA={}
tabs=''
for rk,(a,b) in PER.items():
    out,order=agg(a,b); PERDATA[rk]=dict(out=out,order=order)
    rows=[]
    for i,t in enumerate(order):
        x=out[t]; lk=x['luck']; cls='pos' if lk>=-0.05 else 'neg'
        rows.append(f'<tr><th scope="row" class="stk"><span class="rk num">{i+1}</span>{tm(t)}</th><td class="num srec">{x["w"]}-{x["l"]}-{x["t"]}</td><td class="num sexp">{x["e"]:.1f}</td><td class="lk"><span class="lktrk"><i class="{cls}" style="width:{min(abs(lk)*6,50):.1f}%"></i></span><b class="num {cls}">{"+" if lk>=-0.05 else "-"}{abs(lk):.1f}</b></td><td>{spark(x["sp"])}</td><td class="num sstr">{x["srk"]}</td><td class="num">{ROSRK[t]}</td><td class="num">{x["g"]}</td><td class="num">{ADDS[t] if rk=="all" else "—"}</td></tr>')
    tabs+=f'<div class="rngv{" on" if rk=="all" else ""}" data-rng="{rk}"><table class="stand">{TH}\n<tbody>\n'+'\n'.join(rows)+'\n</tbody></table></div>'
    if rk=='all': STAND={t:i+1 for i,t in enumerate(order)}
labs=''.join(f'<span class="rngv{" on" if rk=="all" else ""}" data-rng="{rk}">{lab(*PER[rk])}</span>' for rk in PER)
STAND_HTML=f'''<section class="sec" id="standings">
  <header>
    <h2>實際戰績與運氣</h2>
    <p class="intro">「預期勝類」是每週拿該隊數據和其他 11 隊各比一次，平均能贏幾類，期間內加總（每週滿分 9）。實際贏的類別減掉預期就是運氣。走勢線是每週對全聯盟的勝類，虛線是 4.5 類。</p>
  </header>
  <div class="rngbar" role="group" aria-label="統計期間"><button type="button" data-rng="w1" aria-pressed="false">最近一週</button><button type="button" data-rng="w2" aria-pressed="false">最近兩週</button><button type="button" data-rng="w4" aria-pressed="false">最近一個月</button><button type="button" data-rng="all" aria-pressed="true">季初至今</button><span class="rnglab">{labs}</span></div>

  <div class="scroll">
    {tabs}
  </div>
</section>'''
# 第 LAST 週回顧
def fmtc(i,v): return f'{v:.3f}'.lstrip('0') if i<2 else f'{int(round(v)):,}'
def close(i,x,y):
    if i<2: return abs(x-y)<.010
    m=max(abs(x),abs(y)); return m>0 and abs(x-y)/m<.04
pairs=[]
for ln in open(ROOT+'/data/weeks.txt'):
    if ln.startswith(f'W{LAST}|'): a,b=map(int,ln.split('|')[1].split(',')); pairs.append((a,b))
cards=[]
for a,b in pairs:
    A,B=W[LAST][a],W[LAST][b]
    cells=''
    for i,c in enumerate(CATS):
        x,y=A['c'][i],B['c'][i]; r=beat(x,y,i); k='a' if r==1 else 'b' if r==0 else 't'
        cells+=f'<span class="wc {k}{" close" if close(i,x,y) else ""}"><em>{c}</em><b class="num">{fmtc(i,x)}</b><b class="num">{fmtc(i,y)}</b></span>'
    la='ld' if A['w']>A['l'] else ''; lb='ld' if A['l']>A['w'] else ''
    cards.append(f'''<article class="w3">
  <div class="w3t"><span class="{la}">{tm(a)}</span><b class="num">{A["w"]}-{A["l"]}{"-"+str(A["t"]) if A["t"] else ""}</b><span class="{lb}">{tm(b)}</span></div>
  <div class="w3g num"><span>出賽 {A["g"]}</span><span>對全聯盟 {A["e"]:.1f} · {B["e"]:.1f} 類</span><span>出賽 {B["g"]}</span></div>
  <div class="wcells">{cells}</div>
</article>''')
pw=sorted(SN,key=lambda t:-W[LAST][t]['e'])
lis=''.join(f'<li><span class="pn">{tm(t)}</span><span class="trk"><i style="width:{W[LAST][t]["e"]/9*100:.1f}%"></i></span><b class="num">{W[LAST][t]["e"]:.2f}</b><span class="res {"w" if W[LAST][t]["w"]>W[LAST][t]["l"] else "l" if W[LAST][t]["w"]<W[LAST][t]["l"] else "t"}">{"勝" if W[LAST][t]["w"]>W[LAST][t]["l"] else "敗" if W[LAST][t]["w"]<W[LAST][t]["l"] else "和"} {W[LAST][t]["w"]}-{W[LAST][t]["l"]}{"-"+str(W[LAST][t]["t"]) if W[LAST][t]["t"] else ""}</span></li>\n' for t in pw)
REVIEW_BODY=f'''  <div class="wk4grid">
    <div class="w3grid">
{chr(10).join(cards)}
    </div>
    <section class="power">
      <h3>第 {LAST} 週實力排行</h3>
      <p>當週數據對其他 11 隊平均贏的類別數（滿分 9）。</p>
      <ol>
{lis}      </ol>
    </section>
  </div>'''
# GM 戰績、實力（第 1–LAST 週）
al=PERDATA['all']['out']
REC={t:(al[t]['w']+.5*al[t]['t'])/(al[t]['w']+al[t]['l']+al[t]['t']) for t in SN}
STR={t:al[t]['e']/LAST for t in SN}
def mm(D):
    lo,hi=min(D.values()),max(D.values()); return {k:(v-lo)/(hi-lo)*100 for k,v in D.items()}
json.dump(dict(LAST=LAST,STAND=STAND,REC=mm(REC),STR=mm(STR),REC_raw=REC,STR_raw=STR,
  week={str(t):dict(W[LAST][t],c=None) for t in SN},season={str(t):{k:al[t][k] for k in ('w','l','t','e','g','luck','srk')} for t in SN},
  w2={str(t):{k:PERDATA['w2']['out'][t][k] for k in ('w','l','t','e','luck')} for t in SN},
  pairs=pairs,standings_html=STAND_HTML,review_body=REVIEW_BODY,lab_last=lab(LAST,LAST)),open(ROOT+'/data/live_weeks.json','w'),ensure_ascii=False,indent=0)
print('戰績名次',{SN[t]:STAND[t] for t in STAND})
for t in PERDATA['all']['order']:
    x=al[t]; print(SN[t],f"{x['w']}-{x['l']}-{x['t']}",round(x['e'],1),round(x['luck'],1),x['g'],'w8',W[LAST][t]['w'],W[LAST][t]['l'],round(W[LAST][t]['e'],2))
