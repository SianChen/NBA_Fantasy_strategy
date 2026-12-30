import json,re,os,html,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from mvlog import wdate
ROOT=os.path.join(os.path.dirname(__file__),'..'); R=ROOT+'/data/raw/'+os.environ['RAW']+'/'
s=open(ROOT+'/fatool.html').read(); i=s.find('const D='); j=s.find(';\n',i); FD=json.loads(s[i+8:j])
def val(x):
    c=[x[0]-FD['fgp']*x[1],x[2]-FD['ftp']*x[3]]+list(x[4:10])+[-x[10]]; z=0
    for k,v in enumerate(c):
        q=(v-FD['mu'][k])/FD['sd'][k]; z+=min(q,0) if k==8 else q
    return z
OWN={}
for ln in open(R+'r17_score.txt'):
    ab,_,na,nb=ln.rstrip('\n').split('|'); a,b=map(int,ab.split(',')); OWN[na]=a; OWN[nb]=b
SN={t['id']:t['n'] for t in FD['teams']}
rows=[];teams=set()
for ln in open(R+'dayraw.txt'):
    n,tp,st,own,mn,ss=ln.rstrip('\n').split('|'); x=[float(v) for v in ss.split()]
    nba,pos=tp.split(' ',1); teams.add(nba); rows.append((val(x),n,nba,pos,own,mn,x))
rows.sort(key=lambda r:-r[0])
def pct(m,a): return ('—' if a==0 else (f'{m/a:.3f}'.lstrip('0') if m<a else f'{m/a:.3f}'))+f'<small>{int(m)}/{int(a)}</small>'
out=[];fa=[]
for k,(v,n,nba,pos,own,mn,x) in enumerate(rows[:10],1):
    if own in OWN: td=f'<td><span class="tm tm{OWN[own]}">{SN[OWN[own]]}</span></td>'
    else:
        m=re.match(r'W \((\w+) (\d+)\)',own); lab='自由球員' if own=='FA' else f'waiver（{wdate(own)} 清空）' if m else own
        td=f'<td class="avail">{lab}</td>'; fa.append(n)
    out.append(f'<tr><td class="num">{k}</td><th scope="row" class="pn">{html.escape(n)}<span class="nba">{nba} · {pos}</span></th>{td}<td class="num val">{"+" if v>=0 else "−"}{abs(v):.1f}</td><td class="num">{mn}</td><td class="num fgc">{pct(x[0],x[1])}</td><td class="num fgc">{pct(x[2],x[3])}</td>'+''.join(f'<td class="num">{int(x[i])}</td>' for i in range(4,11))+'</tr>')
json.dump({'rows':'\n'.join(out),'fa':fa,'n':len(rows),'games':len(teams)//2,'top':[(r[1],round(r[0],1)) for r in rows[:10]]},open(ROOT+'/data/live_today.json','w'),ensure_ascii=False)
print(len(rows),len(teams)//2,fa,[(r[1],round(r[0],1),r[4]) for r in rows[:10]])
