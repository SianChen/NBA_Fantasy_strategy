# 12/17 部分更新：今日前 10、第 8 週即時戰況、轉播、日期；其餘區塊標示為 12/16 版
import json,re,os
ROOT=os.path.join(os.path.dirname(__file__),'..'); P=ROOT+'/index.html'
s=open(P).read()
TN={'叫爸爸':1,'功夫':2,'YUMA':3,'OH':4,'CBC':5,'啞唬':6,'唐粉':7,'TWCA':8,'金融':9,'閃身步':10,'波波':11,'瑰骰':12}
def wrap(t): return re.sub('|'.join(sorted(TN,key=len,reverse=True)),lambda m:f'<span class="tm tm{TN[m.group(0)]}">{m.group(0)}</span>',t)
def sub1(a,b):
    global s; assert s.count(a)>=1,a[:60]; s=s.replace(a,b,1)
def subre(p,b):
    global s; s2,n=re.subn(p,lambda m:b,s,count=1,flags=re.S); assert n==1,p[:60]; s=s2
T=json.load(open(ROOT+'/data/live_today.json')); C=json.load(open(ROOT+'/data/live_cards.json')); D=json.load(open(ROOT+'/data/live_D.json'))
TX=json.load(open(os.path.dirname(__file__)+'/text1217.json'))
# 今日前 10
subre(r'(<section class="sec" id="today">.*?<p class="intro">).*?(</p>)', None) if False else None
a=s.find('id="today"'); b=s.find('id="week5"'); sec=s[a:b]
sec=re.sub(r'<p class="intro">.*?</p>',lambda m:'<p class="intro">'+TX['today_intro']+'</p>',sec,count=1,flags=re.S)
sec=re.sub(r'(<tbody>).*?(</tbody>)',lambda m:m.group(1)+'\n'+T['rows']+'\n'+m.group(2),sec,count=1,flags=re.S)
s=s[:a]+sec+s[b:]
# 第 8 週
a=s.find('id="week5"'); b=s.find('<div class="w3grid">',a)
head=s[a:b]
head=re.sub(r'<p class="intro">.*?</p>',lambda m:'<p class="intro">'+TX['w5_intro']+'</p>',head,count=1,flags=re.S)
head=re.sub(r'<ul class="highlights">.*?</ul>',lambda m:'<ul class="highlights">\n'+''.join(f'    <li>{wrap(x)}</li>\n' for x in TX['w5hl'])+'  </ul>',head,count=1,flags=re.S)
s=s[:a]+head+s[b:]
a=s.find('<div class="w3grid">'); b=s.find('<article class="w3 fm"',a)
s=s[:a]+'<div class="w3grid">\n'+C['html']+s[b:]
i=s.find('const D={"t"'); j=s.find(';\n',i); s=s[:i]+'const D='+json.dumps(D,ensure_ascii=False,separators=(',',':'))+s[j:]
# 轉播
bc=TX['bcast']
subre(r'(<aside class="bcast" aria-label="本週聯盟概況"><span class="bc-l">🎙 本週轉播</span><p>).*?(</p>)', None) if False else None
s=re.sub(r'(<aside class="bcast" aria-label="本週聯盟概況"><span class="bc-l">🎙 本週轉播</span><p>).*?(</p>)',lambda m:m.group(1)+wrap(bc)+m.group(2),s,count=1,flags=re.S)
s=re.sub(r'(<meta name="description" content=")[^"]*(")',lambda m:m.group(1)+bc+m.group(2),s,count=1)
s=re.sub(r'(<meta property="og:description" content=")[^"]*(")',lambda m:m.group(1)+bc+m.group(2),s,count=1)
# 日期
sub1('<title>2026/12/16 週報</title>','<title>2026/12/17 週報</title>')
sub1('幫你吹再幫你煎🐐 2026/12/16 週報','幫你吹再幫你煎🐐 2026/12/17 週報')
sub1('<h1>2026/12/16 週報</h1>','<h1>2026/12/17 週報</h1>')
subre(r'(讀取\s*<b class="num">)2026/12/16 20:15(</b>)', None) if False else None
s=re.sub(r'(讀取\s*<b class="num">)2026/12/16 20:15(</b>)',lambda m:m.group(1)+'2026/12/17 21:45（部分區塊為 12/16 20:15）'+m.group(2),s,count=1)
s=re.sub(r'(<p class="lede">).*?(</p>)',lambda m:m.group(1)+TX['lede']+m.group(2),s,count=1,flags=re.S)
# 未更新區塊標示
NOTE='<p class="stale">這一段是 12/16 20:15 的版本：產生程式在 12/17 遺失、正在重建，這段還沒更新。</p>'
for sid in ['moves','injuries','advice','roster','gm']:
    a=s.find(f'id="{sid}"'); h=s.find('</header>',a)
    assert 0<a<h; s=s[:h+9]+'\n  '+NOTE+s[h+9:]
if '.stale{' not in s: s=s.replace('</style>','.stale{margin:.2rem 0 .8rem;padding:.5rem .75rem;border-left:4px solid var(--bad);background:color-mix(in srgb,var(--bad) 8%,transparent);font-size:.85rem}</style>',1)
open(P,'w').write(s); print('ok',len(s))
