import json,re,sys
sys.path.insert(0,'gen'); from mvlog import val
def pd(f): return json.loads(re.search(r'<script[^>]*id="pldata"[^>]*>(.*?)</script>',open(f).read(),re.S)[1].replace('<\\/','</'))['D']
A=pd('index.html');B=pd('fatool.html');E=pd('en/index.html')
print('兩頁球員卡相同',A==B,len(A),len(B)); d=[n for n in A if A[n]!=B.get(n)]; print(len(d),[(n,{k:(A[n].get(k),B.get(n,{}).get(k)) for k in A[n] if A[n].get(k)!=B.get(n,{}).get(k)}) for n in d[:4]], [n for n in B if n not in A][:5])
D=json.loads(open('fatool.html').read().split('const D=')[1].split(';\n')[0])
SN={t['id']:t['n'] for t in D['teams']}
rows=[(x[0],x[1],None,x[3],x[2],t['id'],x[5],x[6],x[7],x[8]) for t in D['teams'] for x in t['p']]+[(f[0],f[1],f[2],f[3],f[4],None,f[5],f[6],f[7],f[8]) for f in D['fa']]
bad=[];n=0
for nm,nb,ps,st,sl,ow,g7,s7,g14,s14 in rows:
    c=A.get(nm)
    if not c: bad.append((nm,'沒有球員卡')); continue
    if c['t']!=nb or c['st']!=st: bad.append((nm,'隊／狀態',c['t'],nb,c['st'],st))
    if ow and (c.get('oc')!=ow or c['sl']!=sl): bad.append((nm,'持有／格子'))
    if not ow and (not c.get('fa') or not c.get('sim')): bad.append((nm,'可撿標記',c.get('fa'),c.get('sim')))
    for k,g,s in(('L7',g7,s7),('L14',g14,s14)):
        n+=1; cs=c[k]
        if (cs[0] or 0)!=(g or 0): bad.append((nm,k,'場數',cs[0],g)); continue
        if g and s and max(abs(a-b) for a,b in zip(cs[1],s))>.051: bad.append((nm,k,'場均',cs[1],s))
        elif g and s and abs(cs[2]-val(s))>.06: bad.append((nm,k,'價值',cs[2],round(val(s),2)))
print('比對',len(rows),'人',n,'筆；不符',len(bad)); [print(b) for b in bad[:30]]
print('有試撿連結但不在模擬名單',[x for x,c in A.items() if c.get('sim') and x not in {f[0] for f in D['fa']}])
