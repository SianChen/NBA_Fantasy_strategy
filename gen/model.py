import math,json
def Phi(x): return 0.5*(1+math.erf(x/math.sqrt(2)))
def cv(s): return [s[0]/s[1] if s[1] else 0, s[2]/s[3] if s[3] else 0]+list(s[4:11])
def probs(a,b,D):
    ca,cb,fa,fb=cv(a['sa']),cv(b['sa']),cv(a['f']),cv(b['f'])
    rem=a['rem']+b['rem']; tot=a['tot']+b['tot']; w=l=t=0; ps=[]
    for i in range(9):
        sg=-1 if i==8 else 1
        d=(ca[i]-cb[i])*sg
        if abs(d)<1e-9: t+=1
        elif d>0: w+=1
        else: l+=1
        df=(fa[i]-fb[i])*sg
        sd=D['SD'][i]*math.sqrt(rem/D['N']) if i>1 else D['SD'][i]*math.sqrt(rem*D['N'])/tot
        ps.append(Phi(df/(math.sqrt(2)*sd)) if sd>0 else (1 if df>0 else 0 if df<0 else .5))
    dp=[1.0]
    for q in ps:
        n=[0.0]*(len(dp)+1)
        for k,v in enumerate(dp): n[k]+=v*(1-q); n[k+1]+=v*q
        dp=n
    return dict(pw=sum(dp[5:]),ew=sum(ps),ps=ps,w=w,l=l,t=t)
