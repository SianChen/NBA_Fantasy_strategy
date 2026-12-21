# 套用 gen/history.py 的結果（12/21）：熱度表、對戰矩陣（含 __MXR／__MXD）、戰力分級、各隊點評、聯盟觀察，全部改成第 1–LAST 週。
# 文字：WK_TEXT 的 tiers（四段分級說明）、notes（聯盟觀察 [大數字, 標題, 內文] ×5）、notes_intro。可重跑。
import json,os,re
ROOT=os.path.join(os.path.dirname(__file__),'..'); P=ROOT+'/index.html'; s=open(P).read()
H=json.load(open(ROOT+'/data/live_hist.json')); LAST=H['last']; assert LAST==int(os.environ['WEEK'])-1
TX=json.load(open(os.path.dirname(__file__)+'/'+os.environ['WK_TEXT']))
TN={'叫爸爸':1,'功夫':2,'YUMA':3,'OH':4,'CBC':5,'啞唬':6,'唐粉':7,'TWCA':8,'金融':9,'閃身步':10,'波波':11,'瑰骰':12}
SN={v:k for k,v in TN.items()}
def wrap(t): return re.sub('|'.join(sorted(TN,key=len,reverse=True)),lambda m:f'<span class="tm tm{TN[m.group(0)]}">{m.group(0)}</span>',t)
def span(sid):
    a=s.find(f'<section class="sec fold" id="{sid}">'); a=a if a>=0 else s.find(f'<section class="sec" id="{sid}">')
    assert a>=0,sid
    nx=min([k for k in (s.find('<section class="sec',a+10),s.find('<div class="histdiv"',a+10),s.find('</main>',a)) if k>0])
    return a,s.rfind('</section>',a,nx)+len('</section>')   # 外層 section 的結尾（裡面還有 <section class="tier">／find）
def put(sid,f):
    global s; a,b=span(sid); s=s[:a]+f(s[a:b])+s[b:]
def labs(x):   # 期間按鈕旁的文字
    for rk,l in H['labs'].items():
        x,n=re.subn(rf'(<span class="rngv(?: on)?" data-rng="{rk}">)[^<]*(</span>)',lambda m:m.group(1)+l+m.group(2),x,count=1); assert n==1,rk
    return x
def nostale(x): return re.sub(r'\s*<p class="stale">.*?</p>','',x,flags=re.S)
def summ(x): return re.sub(r'(<span class="sum-h">)[^<]*(</span>)',rf'\g<1>第 1–{LAST} 週 · 點開\2',x,count=1)
def blocks(x,key):
    for rk in ['w1','w2','w4','all']:
        x,n=re.subn(rf'<div class="rngv(?: on)?" data-rng="{rk}"><table>.*?</table></div>',lambda m:H['per'][rk][key],x,count=1,flags=re.S); assert n==1,(key,rk)
    return x
put('heat',lambda x:blocks(labs(summ(nostale(x))),'heat'))
put('matrix',lambda x:blocks(labs(summ(nostale(x))),'mat'))
# __MXR／__MXD
i=s.find('window.__MXR = ')+len('window.__MXR = '); j=s.find(';\n',i)
s=s[:i]+json.dumps({rk:H['per'][rk]['mxr'] for rk in H['per']},ensure_ascii=False)+s[j:]
i=s.find('var D = window.__MXD = ')+len('var D = window.__MXD = '); j=s.find(';\n',i); D=json.loads(s[i:j])
for k,tm in enumerate(D['teams']): tm['v']=H['per']['all']['mxr']['v'][k]
D['sd']=H['per']['all']['mxr']['sd']; s=s[:i]+json.dumps(D,ensure_ascii=False)+s[j:]
# 戰力分級
NAMES=['領先','追趕','中段','後段']; assert len(TX['tiers'])==4 and len(H['tiers'])==4
def tiers(x):
    x=labs(summ(nostale(x)))
    for rk in ['w1','w2','w4']:
        rows=''.join(H['per'][rk]['trows'][str(t)] for t in H['per'][rk]['order'])
        new=(f'<div class="rngv" data-rng="{rk}"><div class="tiers"><section class="tier"><header class="tier-h"><h3>依 Roto 排名</h3><p class="rng num">{H["labs"][rk]}</p></header>\n'
             f'  <p class="tier-d">分級文字以季初至今為準；這裡只依此期間的 Roto 與模擬戰績排序。</p><ol class="trows">{rows}</ol></section></div></div>')
        x,n=re.subn(rf'<div class="rngv" data-rng="{rk}"><div class="tiers">.*?</ol></section></div></div>',lambda m:new,x,count=1,flags=re.S); assert n==1,rk
    secs=''
    for nm,g,txt in zip(NAMES,H['tiers'],TX['tiers']):
        lo,hi=f'{g["lo"]:g}',f'{g["hi"]:g}'
        secs+=(f'<section class="tier"><header class="tier-h"><h3>{nm}</h3><p class="rng num">Roto {lo if lo==hi else lo+"–"+hi}</p></header>\n  <p class="tier-d">{wrap(txt)}</p><ol class="trows">'
               +''.join(H['per']['all']['trows'][str(t)] for t in g['teams'])+'</ol></section>\n')
    a=x.find('<div class="rngv on" data-rng="all"><div class="tiers">'); b=x.rfind('</div>',0,x.rfind('</details>'))   # all 區塊最後的 </div></div> 的第二個
    assert a>0
    x=x[:a]+'<div class="rngv on" data-rng="all"><div class="tiers">\n'+secs+'</div></div>\n'+x[b+len('</div>'):]
    x=re.sub(r'(<p class="intro">)依季初至今的 Roto 總分分成四個集團',r'\1依季初至今的 Roto 總分，在分數落差最大的三處切成四個集團',x,count=1)
    return x
put('tiers',tiers)
# 各隊點評
def teams(x):
    x=nostale(x)
    x=re.sub(r'(<p class="intro">依實際名次排序。上方色條是 )\d+( 週累計的九類名次，下方是目前健康陣容的九類名次，兩者差距大代表陣容已經和前 )\d+( 週不同。)',rf'\g<1>{LAST}\g<2>{LAST}\3',x,count=1)
    a=x.find('<div class="cards">')+len('<div class="cards">'); b=x.rfind('</div>')
    return x[:a]+'\n'+H['cards']+x[b:]
put('teams',teams)
# 聯盟觀察
def notes(x):
    x=nostale(x)
    x=re.sub(r'(<p class="intro">).*?(</p>)',lambda m:m.group(1)+wrap(TX['notes_intro'])+m.group(2),x,count=1,flags=re.S)
    f=''.join(f'    <article class="find">\n      <span class="big num">{big}</span>\n      <h3>{wrap(h)}</h3>\n      <p>{wrap(p)}</p>\n    </article>\n' for big,h,p in TX['notes'])
    a=x.find('<div class="finds">'); b=x.find('</section>',a)
    return x[:a]+'<div class="finds">\n'+f+'  </div>\n'+x[b:]
put('notes',notes)
open(P,'w').write(s); print('ok hist',LAST)
