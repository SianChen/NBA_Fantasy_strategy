# 最佳 GM 每週走勢（12/21，使用者指定）：第 1–LAST 週每週結束時的 GM 分數與名次。
# 紀律沒有歷史資料（當時先發格的傷停狀態沒存），不算；其餘四項依 30:20:20:20 放大成 100 分：
#   戰績＝第 1–w 週類別勝率（平手半類）；實力＝第 1–w 週每週對全聯盟平均勝類；
#   陣容＝第 w 週最後一天的名單（目前名單＋交易紀錄倒推）× 當天往前 14 天場均（至少 4 場）的每場價值，前 13 人加總；
#   異動＝季初到第 w 週最後一天的異動淨效益（和「異動評比」整季同一套算法，只算到當天的比賽）。
# 每項在 12 隊間 min-max 換成 0–100。產出 data/live_gmhist.json。
import os,sys,json,datetime as dt
sys.path.insert(0,os.path.dirname(__file__))
import mvtab as M
from mvlog import load_gamelog,player_val
ROOT=os.path.join(os.path.dirname(__file__),'..')
WEEK=int(os.environ['WEEK']); LAST=WEEK-1
SN=M.SN
WEND={1:'10/25',2:'11/1',3:'11/8',4:'11/15',5:'11/22',6:'11/29',7:'12/13',8:'12/20',9:'12/27',10:'1/3',11:'1/10',12:'1/17'}
def dte(s): m,d=map(int,s.split('/')); return dt.date(2027 if m<6 else 2026,m,d)
W={}
for ln in open(ROOT+'/data/weeks.txt'):
    ln=ln.strip()
    if not ln or ln.startswith('#'): continue
    wk,ab,g,sa,sb,res=ln.split('|')[:6]; w=int(wk[1:]); a,b=map(int,ab.split(','))
    nums=lambda s:[float(x) for x in s.replace('/',' ').split()]
    wa,wb=map(int,res.split('-')); W.setdefault(w,{})
    W[w][a]=dict(s=nums(sa),w=wa,l=wb,t=9-wa-wb); W[w][b]=dict(s=nums(sb),w=wb,l=wa,t=9-wa-wb)
def cv(x): return [x[0]/x[1] if x[1] else 0,x[2]/x[3] if x[3] else 0]+x[4:11]
def beat(x,y,i):
    if abs(x-y)<1e-12: return .5
    return 1. if ((x<y) if i==8 else (x>y)) else 0.
for w in W:
    C={t:cv(W[w][t]['s']) for t in W[w]}
    for t in W[w]: W[w][t]['e']=sum(beat(C[t][i],C[u][i],i) for u in W[w] if u!=t for i in range(9))/11
G=load_gamelog('2099-12-31')
CUR={t:{p for p,o in M.ROST.items() if o==t} for t in SN}
def roster_at(t,E):
    r=set(CUR[t])
    for d,act,p,how in reversed(M.EV[t]):
        if d<=E: break
        if act=='add': r.discard(p)
        else: r.add(p)
    return r
def var_at(t,E):
    ev=[e for e in M.EV[t] if e[0]<=E]; plus=[]; minus=[]
    for i,(d,act,p,how) in enumerate(ev):
        later=[e for e in ev[i+1:] if e[2]==p]
        if act=='add':
            dr=next((e for e in later if e[1]=='drop'),None); a,b=d,(dr[0]-dt.timedelta(days=1) if dr else E)
            if dr and b<a: b=dr[0]
        else:
            ra=next((e for e in later if e[1]=='add'),None); a,b=d,(ra[0]-dt.timedelta(days=1) if ra else E)
        v,n,_=player_val(G,p,a,b,'val_of_mean') if a<=b else (None,0,None)
        if v is None: continue
        (plus if act=='add' else minus).append((round(v,1),n))
    wav=lambda rs:sum(v*n for v,n in rs)/sum(n for v,n in rs) if rs and sum(n for v,n in rs) else 0.
    return wav(plus)-wav(minus)
def mm(D):
    lo,hi=min(D.values()),max(D.values()); return {k:100.0 if hi==lo else (v-lo)/(hi-lo)*100 for k,v in D.items()}
OUT={'weeks':list(range(1,LAST+1)),'end':[WEND[w] for w in range(1,LAST+1)],'teams':{str(t):{'n':SN[t],'tot':[],'rank':[],'c':[]} for t in SN},'raw':[]}
for w in range(1,LAST+1):
    E=dte(WEND[w])
    REC={t:sum(W[k][t]['w']+.5*W[k][t]['t'] for k in range(1,w+1))/sum(W[k][t]['w']+W[k][t]['l']+W[k][t]['t'] for k in range(1,w+1)) for t in SN}
    STR={t:sum(W[k][t]['e'] for k in range(1,w+1))/w for t in SN}
    ROS={}
    for t in SN:
        vals=[]
        for p in roster_at(t,E):
            v,n,_=player_val(G,p,E-dt.timedelta(days=13),E,'val_of_mean')
            if v is not None and n>=4: vals.append(v)
        ROS[t]=sum(sorted(vals,reverse=True)[:13])
    VAR={t:var_at(t,E) for t in SN}
    c={k:mm(D) for k,D in (('rec',REC),('str',STR),('ros',ROS),('var',VAR))}
    tot={t:(30*c['rec'][t]+20*c['str'][t]+20*c['ros'][t]+20*c['var'][t])/90 for t in SN}
    order=sorted(SN,key=lambda t:-tot[t])
    for i,t in enumerate(order):
        T=OUT['teams'][str(t)]; T['tot'].append(round(tot[t],1)); T['rank'].append(i+1); T['c'].append([round(c[k][t]) for k in ('rec','str','ros','var')])
    OUT['raw'].append({SN[t]:[round(REC[t],3),round(STR[t],2),round(ROS[t],1),round(VAR[t],2)] for t in SN})
    print(w,E,[(SN[t],round(tot[t],1)) for t in order])
json.dump(OUT,open(ROOT+'/data/live_gmhist.json','w'),ensure_ascii=False)
