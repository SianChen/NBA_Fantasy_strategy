# 本週實力排行（12/19 使用者要求）：目前累計、預估終值兩張並排；各類與其他 11 隊比，贏 1、平 0.5，取平均（滿分 9）
import json,sys,re
sys.path.insert(0,'gen'); from model import cv,probs
D=json.load(open('data/live_D.json'))
T={int(k):v for k,v in D['t'].items()}
import os
WK=os.environ['WEEK']
PRE=all(abs(x)<1e-9 for t in T for x in T[t]['sa'])   # 開打前：目前累計全是 0，只放預估終值
def score(key):
    V={t:cv(T[t][key]) for t in T}; out={}
    for t in T:
        s=0
        for o in T:
            if o==t: continue
            for i in range(9):
                d=(V[t][i]-V[o][i])*(-1 if i==8 else 1)
                s+=1 if d>1e-9 else .5 if abs(d)<=1e-9 else 0
        out[t]=s/(len(T)-1)
    return out
res={}
for t in T:
    r=probs(T[t],T[T[t]['op']],D); res[t]=r
def ol(sc,kind):
    L=[]
    for t in sorted(T,key=lambda t:-sc[t]):
        r=res[t]
        if kind=='cur':
            sc_=f"{r['w']}-{r['l']}"+(f"-{r['t']}" if r['t'] else '')
            lab=('領先 ' if r['w']>r['l'] else '落後 ' if r['w']<r['l'] else '平手 ')+sc_
            cls='w' if r['w']>r['l'] else 'l' if r['w']<r['l'] else ''
        else:
            p=r['pw']*100; ps='>99%' if p>99.5 else '<1%' if p<0.5 else f"{p:.0f}%"
            lab='勝率 '+ps; cls='w' if p>=50 else 'l'
        L.append(f'<li><span class="pn"><span class="tm tm{t}">{T[t]["n"]}</span></span><span class="trk"><i style="width:{sc[t]/9*100:.1f}%"></i></span><b class="num">{sc[t]:.2f}</b><span class="res {cls}">{lab}</span></li>')
    return '\n'.join(L)
cur,prj=score('sa'),score('f')
CURSEC='' if PRE else f'''    <section class="power" data-k="sa">
      <h3>第 {WK} 週實力排行：目前累計</h3>
      <p>本週到目前為止的累計數據，逐類和其他 11 隊比，平均贏幾類（滿分 9，平手算半類）。各隊已賽場次不同，場次多的隊伍在累計類占便宜。右欄是目前和對手的比分。</p>
      <ol>
{ol(cur,'cur')}
      </ol>
    </section>'''
html=f'''<!--power8--><style>.pow2{{display:grid;gap:.8rem;grid-template-columns:repeat(auto-fit,minmax(min(100%,22rem),1fr));margin-top:.9rem}}.pow2 .power li{{grid-template-columns:3.4rem minmax(0,1fr) 2.6rem 5.2rem}}.pow2 .res{{white-space:nowrap}}</style>
<div class="pow2" id="power{WK}">
{CURSEC}
    <section class="power" data-k="f">
      <h3>第 {WK} 週實力排行：預估終值{'（開打前）' if PRE else ''}</h3>
      <p>{'還沒開打，目前累計全是 0，這張只看剩餘場次 × 每場產量' if PRE else '目前累計加上剩餘場次 × 每場產量'}（和上面勝率同一套模型），預估打完整週後再逐類和其他 11 隊比，平均贏幾類。右欄是本週勝率。</p>
      <ol>
{ol(prj,'prj')}
      </ol>
    </section>
</div><!--/power8-->'''
s=open('index.html').read()
if '<!--power8-->' in s: s=re.sub(r'<!--power8-->.*?<!--/power8-->',lambda m:html,s,flags=re.S)
else:
    k='  <section class="mvsec" id="moves">'; assert s.count(k)==1; s=s.replace(k,html+'\n'+k)
open('index.html','w').write(s)
json.dump({'cur':cur,'prj':prj},open('data/live_power.json','w'))
for t in sorted(T,key=lambda t:-cur[t]): print(T[t]['n'],round(cur[t],2),round(prj[t],2))
