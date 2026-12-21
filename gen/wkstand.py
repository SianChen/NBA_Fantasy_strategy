# 季初至今戰績名次（12/21）：由 data/weeks.txt 的第 1–(WEEK-1) 週終局算，勝類（平手半類）多者前，同分比對全聯盟預期勝類
import os
ROOT=os.path.join(os.path.dirname(__file__),'..')
def _cv(x): return [x[0]/x[1] if x[1] else 0,x[2]/x[3] if x[3] else 0]+x[4:11]
def stand(last=None):
    last=last or int(os.environ['WEEK'])-1
    W={}
    for ln in open(ROOT+'/data/weeks.txt'):
        if ln.startswith('#') or not ln.strip(): continue
        p=ln.strip().split('|'); w=int(p[0][1:])
        if w>last: continue
        a,b=map(int,p[1].split(',')); wa,wb=map(int,p[5].split('-'))
        v=lambda s:[float(x) for x in s.replace('/',' ').split()]
        W.setdefault(w,{}); W[w][a]=(v(p[3]),wa,wb,9-wa-wb); W[w][b]=(v(p[4]),wb,wa,9-wa-wb)
    act={t:0. for t in range(1,13)}; exp={t:0. for t in range(1,13)}
    for w,X in W.items():
        C={t:_cv(X[t][0]) for t in X}
        for t in X:
            act[t]+=X[t][1]+.5*X[t][3]
            exp[t]+=sum((.5 if abs(C[t][i]-C[u][i])<1e-12 else 1. if ((C[t][i]<C[u][i]) if i==8 else (C[t][i]>C[u][i])) else 0.) for u in X if u!=t for i in range(9))/11
    order=sorted(act,key=lambda t:(-act[t],-exp[t]))
    return {t:i+1 for i,t in enumerate(order)}
