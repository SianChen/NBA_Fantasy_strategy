# 第 N 週即時戰況：從 Yahoo 原始檔算出對戰卡、自由配對資料（12/17 重建）
import json,math,re,sys,os
sys.path.insert(0,os.path.dirname(__file__))
from model import probs,cv
R=os.path.join(os.path.dirname(__file__),'..','data','raw',sys.argv[1] if len(sys.argv)>1 else '2026-12-17')
ROOT=os.path.join(os.path.dirname(__file__),'..')
def load_js(path,key):
    s=open(path).read(); i=s.find(key); j=s.find(';\n',i); return json.loads(s[i+len(key):j])
import subprocess
BASE=os.environ.get('SEAS_BASE','275e3bc')   # 第 8 週反推「前七週每場產量」用的固定基準版（12/16 20:15 版）
def gshow(f): return subprocess.run(['git','-C',ROOT,'show',f'{BASE}:{f}'],capture_output=True,text=True,check=True).stdout
def load_s(s,key): i=s.find(key); j=s.find(';\n',i); return json.loads(s[i+len(key):j])
FD=load_s(gshow('fatool.html'),'const D=')          # 基準版撿人模擬資料（val 常數、陣容）
ID=load_s(gshow('index.html'),'const D=')            # 基準版自由配對資料
def val(x):
    c=[x[0]-FD['fgp']*x[1],x[2]-FD['ftp']*x[3]]+list(x[4:10])+[-x[10]]
    z=0
    for k,v in enumerate(c):
        q=(v-FD['mu'][k])/FD['sd'][k]; z+=min(q,0) if k==8 else q
    return z
BAD={'O','INJ','SUSP','NA'}
def top13(pl,inj=False):  # pl: list of (status, gp14, s14)；未達 4 場＝沒有數據；前 13 人每場合計 ÷13。inj=True：標 O 的人也算
    ok=[p for p in pl if (inj or p[0] not in BAD) and p[1]>=4 and p[2]]
    ok.sort(key=lambda p:-val(p[2])); return [sum(p[2][k] for p in ok[:13])/13 for k in range(11)]
# 前一版的「前七週每場產量」：由前一版 f、sa、rem 與前一版陣容近 14 天反推（第 8 週內固定不變）
SEAS={}
for t in FD['teams']:
    d=ID['t'][str(t['id'])]; pg=[(f-a)/d['rem'] for f,a in zip(d['f'],d['sa'])]
    l=top13([(p[3] if p[4]==1 else 'O',p[7],p[8]) for p in t['p']])
    SEAS[t['id']]=[(pg[k]-0.6*l[k])/0.4 for k in range(11)]
# 12/21 換週：本季每場產量＝（前七週總量＋第 8 週以後各週總量）÷（前七週場數＋之後各週 Yahoo 已賽場數）。
# 前七週總量＝基準版每場產量 × 基準版用的前七週場數（舊戰績表「季初至今」出賽欄），各週總量讀 data/weeks.txt。
WEEK=int(os.environ['WEEK'])
GP7={8:326,11:323,7:321,5:323,6:298,2:314,10:311,9:315,12:290,1:312,3:320,4:302}
if WEEK>8:
    ADD={t:[0.0]*11 for t in GP7}; AG={t:0 for t in GP7}
    for ln in open(ROOT+'/data/weeks.txt'):
        if ln.startswith('#') or not ln.strip(): continue
        p=ln.strip().split('|'); w=int(p[0][1:])
        if not 8<=w<WEEK: continue
        a,b=map(int,p[1].split(',')); g=list(map(int,p[2].split(',')))
        for t,st_,gg in ((a,p[3],g[1]),(b,p[4],g[3])):
            v=[float(x) for x in st_.replace('/',' ').split()]; ADD[t]=[x+y for x,y in zip(ADD[t],v)]; AG[t]+=gg
    for t in GP7:
        SEAS[t]=[(SEAS[t][k]*GP7[t]+ADD[t][k])/(GP7[t]+AG[t]) for k in range(11)]
    assert all(AG[t]>0 for t in GP7), '第 8 週以後的週資料缺'
# 本次資料
def pst(x):  # 開打前 Yahoo 顯示「-/-」與「-」，當 0（12/14 規則）
    a=x.replace('/',' ').split(); return [0.0 if v=='-' else float(v) for v in a] if len(a)==11 else None
P14={}
for ln in open(R+'/per.txt'):
    k,n,g,raw=ln.rstrip('\n').split('|')
    if k=='14': P14[n]=(int(g),pst(raw) if raw!='-' else None)
ROST={};cur=None
for ln in open(R+'/r23_rost.txt'):
    ln=ln.rstrip('\n')
    if re.fullmatch(r'T\d+',ln): cur=int(ln[1:]); ROST[cur]=[]; continue
    if re.fullmatch(r'L\d+',ln): cur=None; continue
    if cur and '|' in ln:
        f=ln.split('|'); ROST[cur].append(dict(slot=f[0],n=f[1],nba=f[2],st=f[3]))
MU={}
for ln in open(R+'/r17_w7.txt'):
    ab,g,sa,sb=ln.rstrip('\n').split('|'); a,b=map(int,ab.split(',')); g=list(map(int,g.split(',')))
    MU[a]=dict(op=b,rem=g[0],pl=g[1],tot=g[2],sa=pst(sa)); MU[b]=dict(op=a,pl=g[3],tot=g[4],rem=g[5],sa=pst(sb))
NAME={t['id']:t['n'] for t in FD['teams']}
T={}
for tid,m in MU.items():
    pl=[(p['st'],*P14.get(p['n'],(0,None))) for p in ROST[tid]]
    l=top13(pl,True)   # 12/22 使用者指定：近 14 天有出賽（≥4 場）就用那段平均算，不看目前有沒有標 O（反推 SEAS 的基準版仍用舊算法）
    pg=[0.6*l[k]+0.4*SEAS[tid][k] for k in range(11)]
    T[tid]=dict(n=NAME[tid],sa=m['sa'],f=[round(m['sa'][k]+m['rem']*pg[k],2) for k in range(11)],pl=m['pl'],tot=m['tot'],rem=m['rem'],op=m['op'])
# 本週名次（12 隊目前累計；失誤越少越好；同分依隊號）
cvs={t:cv(T[t]['sa']) for t in T}
for t in T:
    rk=[]
    for i in range(9):
        sg=-1 if i==8 else 1
        rk.append(1+sum(1 for u in T if u!=t and (cvs[u][i]*sg>cvs[t][i]*sg+1e-12 or (abs(cvs[u][i]-cvs[t][i])<1e-12 and u<t))))
    T[t]['rk']=rk
D=dict(t={str(k):v for k,v in sorted(T.items())},SD=ID['SD'],N=ID['N'],cs=ID['cs'])
json.dump(D,open(ROOT+'/data/live_D.json','w'),ensure_ascii=False)
for a in sorted(T):
    if a<T[a]['op'] or True:
        r=probs(T[a],T[T[a]['op']],D)
        if T[a]['op']>a or True: pass
done=set()
for a in sorted(T):
    b=T[a]['op']
    if (b,a) in done: continue
    done.add((a,b)); r=probs(T[a],T[b],D)
    print(f"{NAME[a]} v {NAME[b]} {r['w']}-{r['l']}-{r['t']} pw {r['pw']*100:.1f} rem {T[a]['rem']} v {T[b]['rem']}",[round(p*100) for p in r['ps']])
