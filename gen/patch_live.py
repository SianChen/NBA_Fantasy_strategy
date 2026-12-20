# 重產即時區塊（第 N 週卡片、自由配對 D、戰況重點、轉播、讀取時間）到已發布的 index.html
# 用法：python3 gen/patch_live.py <text.json> '<讀取時間 YYYY/MM/DD HH:MM>'
import json,re,os,sys
ROOT=os.path.join(os.path.dirname(__file__),'..'); P=ROOT+'/index.html'
s=open(P).read()
TN={'叫爸爸':1,'功夫':2,'YUMA':3,'OH':4,'CBC':5,'啞唬':6,'唐粉':7,'TWCA':8,'金融':9,'閃身步':10,'波波':11,'瑰骰':12}
def wrap(t): return re.sub('|'.join(sorted(TN,key=len,reverse=True)),lambda m:f'<span class="tm tm{TN[m.group(0)]}">{m.group(0)}</span>',t)
C=json.load(open(ROOT+'/data/live_cards.json')); D=json.load(open(ROOT+'/data/live_D.json'))
TX=json.load(open(sys.argv[1])); READ=sys.argv[2]
import hashlib  # 12/20 事故：live_D 更新後沒重跑 cards.py，對戰卡停在前一版勝率
if C.get('dsha')!=hashlib.sha1(open(ROOT+'/data/live_D.json','rb').read()).hexdigest(): raise SystemExit('live_cards.json 不是用目前的 live_D.json 產生的：先跑 gen/cards.py')
a=s.find('id="week5"'); b=s.find('<div class="w3grid">',a); head=s[a:b]
head,n1=re.subn(r'<p class="intro">.*?</p>',lambda m:'<p class="intro">'+TX['w5_intro']+'</p>',head,count=1,flags=re.S)
head,n2=re.subn(r'<ul class="highlights">.*?</ul>',lambda m:'<ul class="highlights">\n'+''.join(f'    <li>{wrap(x)}</li>\n' for x in TX['w5hl'])+'  </ul>',head,count=1,flags=re.S)
s=s[:a]+head+s[b:]
a=s.find('<div class="w3grid">'); b=s.find('<article class="w3 fm"',a); s=s[:a]+'<div class="w3grid">\n'+C['html']+s[b:]
i=s.find('const D={"t"'); j=s.find(';\n',i); s=s[:i]+'const D='+json.dumps(D,ensure_ascii=False,separators=(',',':'))+s[j:]
bc=TX['bcast']
s,n3=re.subn(r'(<aside class="bcast" aria-label="本週聯盟概況"><span class="bc-l">🎙 本週轉播</span><p>).*?(</p>)',lambda m:m.group(1)+wrap(bc)+m.group(2),s,count=1,flags=re.S)
s,n4=re.subn(r'(<meta name="description" content=")[^"]*(")',lambda m:m.group(1)+bc+m.group(2),s,count=1)
s,n5=re.subn(r'(<meta property="og:description" content=")[^"]*(")',lambda m:m.group(1)+bc+m.group(2),s,count=1)
s,n6=re.subn(r'(讀取\s*<b class="num">)\d{4}/\d\d/\d\d \d\d:\d\d',lambda m:m.group(1)+READ,s,count=1)
# 12/21：計算方式與頁尾的「… 從聯盟頁讀取」「取自 … 讀取」也一起換（之前漏換，verify 第 8 項抓到）
s=re.sub(r'\d{4}/\d\d/\d\d \d\d:\d\d(?=(?:</b>)? *(?:從聯盟頁)?讀取)',READ,s)
# 12/21：分頁標題的日期跟著讀取日（之前停在 12/19，verify 第 17 項）
s=re.sub(r'<title>\d{4}/\d\d/\d\d 週報</title>','<title>'+READ[:10]+' 週報</title>',s,count=1)
assert (n1,n2,n3,n4,n5,n6)==(1,)*6,(n1,n2,n3,n4,n5,n6)
open(P,'w').write(s); print('ok',len(s))
