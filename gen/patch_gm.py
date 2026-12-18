import json,re,os,html
ROOT=os.path.join(os.path.dirname(__file__),'..'); P=ROOT+'/index.html'; s=open(P).read()
TN={'叫爸爸':1,'功夫':2,'YUMA':3,'OH':4,'CBC':5,'啞唬':6,'唐粉':7,'TWCA':8,'金融':9,'閃身步':10,'波波':11,'瑰骰':12}
SN={v:k for k,v in TN.items()}
def wrap(t): return re.sub('|'.join(sorted(TN,key=len,reverse=True)),lambda m:f'<span class="tm tm{TN[m.group(0)]}">{m.group(0)}</span>',t)
G=json.load(open(ROOT+'/data/live_gm.json')); TX=json.load(open(os.path.dirname(__file__)+'/'+os.environ.get('GM_TEXT','text_gm1217.json')))
def hm(v):
    p=abs(v-50)*1.4; col='good' if v>=50 else 'bad'
    return f'<td class="num hm" style="background:color-mix(in srgb, var(--{col}) {p:.0f}%, var(--panel)){";font-weight:800" if abs(v-50)>=35 else ""}">{round(v)}</td>'
tr=''
for i,t in enumerate(G['order']):
    t=int(t); k=str(t); g=G['G'][k]; pv=G['PREV'][k]; st=G['ST'][k]; tot=g['tot']; n=SN[t]
    d=pv['rank']-(i+1); dt=round(tot-pv['tot'])
    rk=(f'<span class="rkup" aria-label="上升 {d} 名">▲{d}</span>' if d>0 else f'<span class="rkdn" aria-label="下降 {-d} 名">▼{-d}</span>' if d<0 else '<span class="rk0" aria-label="名次不變">–</span>')+f'<small>上次第 {pv["rank"]}・總分 {dt:+d}'.replace('-','−')+'</small>'
    wk=st['wk']; spk=f'<span class="spk" aria-label="第 1–8 週每週加入人數 {"、".join(map(str,wk))}">'+''.join(f'<i style="height:{min(c,4)/4*100:.0f}%" title="第 {j+1} 週 {c} 人"></i>' for j,c in enumerate(wk))+'</span>'
    sty,cm=TX['sty'][n]
    net=f'{st["net"]:+.1f}'
    tr+=(f'<tr><td class="num">{i+1}</td><td class="rkc">{rk}</td><th scope="row" class="stk"><span class="tm tm{t}">{n}</span></th><td class="gmt"><span class="gtrk"><i style="width:{tot:.1f}%"></i></span><b class="num">{round(tot)}</b></td>'
         +''.join(hm(v) for v in g['c'])+f'<td class="gmc"><span class="sty">{sty}</span>{spk}<span class="gmn num">加入 {st["n"]}・3 天內放掉 {st["quick"]}・留下 {st["keep"]}・淨值 {net}</span><span class="gmx">{wrap(cm)}</span></td></tr>\n')
a=s.find('id="gm"'); b=s.find('</section>',a); sec=s[a:b]
sec=re.sub(r'\s*<p class="stale">.*?</p>','',sec,count=1,flags=re.S)
sec=re.sub(r'<p class="intro">.*?</p>',lambda m:'<p class="intro">'+TX['intro']+'</p>',sec,count=1,flags=re.S)
sec=sec.replace('較 12/14','較 12/16')
j=sec.find('<tbody>')+7; k=sec.find('</tbody>',j); sec=sec[:j]+'\n'+tr+'      '+sec[k:]
s=s[:a]+sec+s[b:]; open(P,'w').write(s); print('ok')
