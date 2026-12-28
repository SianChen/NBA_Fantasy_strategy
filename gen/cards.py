import json,os,sys,re
sys.path.insert(0,os.path.dirname(__file__))
from model import probs,cv
ROOT=os.path.join(os.path.dirname(__file__),'..')
D=json.load(open(ROOT+'/data/live_D.json'))
def pf(i,v): return (f'{v:.3f}'.lstrip('0') if v<1 else f'{v:.3f}') if i<2 else f'{v:.0f}'
def tm(i): return f'<span class="tm tm{i}">{D["t"][str(i)]["n"]}</span>'
def bar(x):
    p=x['pl']/x['tot']*100 if x['tot'] else 0
    return f'<div class="gpb"><div class="gpl num"><span>已賽 {x["pl"]}/{x["tot"]}</span><span>剩 {x["rem"]}</span></div><i class="gpt"><i style="width:{p:.0f}%"></i></i></div>'
def jsround(x): import math; return math.floor(x+0.5)
def card(A,B):
    a,b=D['t'][str(A)],D['t'][str(B)]; r=probs(a,b,D); ps=r['ps']; pw=r['pw']; ca,cb=cv(a['sa']),cv(b['sa'])
    cells=''.join(f'<span class="pc {"a" if p>=.5 else "b"}" style="--p:{abs(p-.5)*110:.0f}%"><em>{D["cs"][i]}</em><b class="num">{jsround(p*100)}</b></span>' for i,p in enumerate(ps))
    rk=lambda r_: '<small class="num">—</small>' if not r_ else f'<small class="num{" rk"+str(r_) if r_<=3 else ""}">第 {r_}</small>'
    rows=''
    for i in range(9):
        d=(ca[i]-cb[i])*(-1 if i==8 else 1)
        rows+=f'<tr><td{" class=\"win\"" if d>1e-9 else ""}><b class="num">{pf(i,ca[i])}</b>{rk(a["rk"][i])}</td><th scope="row">{D["cs"][i]}</th><td{" class=\"win\"" if d<-1e-9 else ""}><b class="num">{pf(i,cb[i])}</b>{rk(b["rk"][i])}</td></tr>'
    sw=[D['cs'][i] for i,p in enumerate(ps) if .3<=p<=.7]
    sc=f"{r['w']}-{r['l']}"+(f"-{r['t']}" if r['t'] else '')
    return r,f'''<article class="w3">
  <div class="w3t"><div class="w3sd {"ld" if pw>=.5 else ""}"><span class="w3nm">{tm(A)}</span><b class="num w3big">{jsround(pw*100)}<small>%</small></b><small class="w3lb">勝率</small></div><div class="w3sc"><b class="num w3big">{sc}</b><small class="w3lb">目前比分</small></div><div class="w3sd r {"ld" if pw<.5 else ""}"><span class="w3nm">{tm(B)}</span><b class="num w3big">{jsround((1-pw)*100)}<small>%</small></b><small class="w3lb">勝率</small></div></div>
  <div class="w3p">{bar(a)}<span class="w3c num">預估贏<br>{r["ew"]:.1f} · {9-r["ew"]:.1f} 類</span>{bar(b)}</div>
  <div class="wcells">{cells}</div>
  <table class="w3s"><caption>本週目前累計（小字是 12 隊中的本週名次）</caption><tbody>{rows}</tbody></table>
  <p class="w3f">勝負手：{"、".join(sw) if sw else "無，各類差距都明顯"}</p>
</article>
'''
pairs=[tuple(map(int,l.split('|')[0].split(','))) for l in open(ROOT+'/data/raw/'+os.environ['RAW']+'/r17_w7.txt')]
out=[card(a,b) for a,b in pairs]
out.sort(key=lambda x:abs(x[0]['pw']-.5))
html=''.join(h for _,h in out)
import hashlib
json.dump({'dsha':hashlib.sha1(open(ROOT+'/data/live_D.json','rb').read()).hexdigest(),'html':html,'pairs':[[a,b,round(probs(D['t'][str(a)],D['t'][str(b)],D)['pw']*100,1)] for a,b in pairs]},open(ROOT+'/data/live_cards.json','w'),ensure_ascii=False)
print([ (a,b,p) for a,b,p in json.load(open(ROOT+'/data/live_cards.json'))['pairs']])
