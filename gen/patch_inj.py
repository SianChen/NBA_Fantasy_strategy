import json,re,os
ROOT=os.path.join(os.path.dirname(__file__),'..'); P=ROOT+'/index.html'; s=open(P).read()
TN={'叫爸爸':1,'功夫':2,'YUMA':3,'OH':4,'CBC':5,'啞唬':6,'唐粉':7,'TWCA':8,'金融':9,'閃身步':10,'波波':11,'瑰骰':12}
def wrap(t): return re.sub('|'.join(sorted(TN,key=len,reverse=True)),lambda m:f'<span class="tm tm{TN[m.group(0)]}">{m.group(0)}</span>',t)
H=json.load(open(ROOT+'/data/live_inj_html.json')); TX=json.load(open(os.path.dirname(__file__)+'/'+os.environ.get('INJ_TEXT','text_inj1217.json')+''))
a=s.find('id="injuries"'); b=s.find('<script>',a); sec=s[a:b]
sec=re.sub(r'<p class="intro">.*?</p>',lambda m:'<p class="intro">'+TX['intro']+'</p>',sec,count=1,flags=re.S)
sec=re.sub(r'\s*<p class="stale">.*?</p>','',sec,count=1,flags=re.S)
sec=re.sub(r'<ul class="highlights">.*?</ul>',lambda m:'<ul class="highlights">\n'+''.join(f'    <li>{wrap(x)}</li>\n' for x in TX['hl'])+'  </ul>',sec,count=1,flags=re.S)
sec=re.sub(r'<div class="injf".*?</div>',lambda m:H['btn'],sec,count=1,flags=re.S)
sec=re.sub(r'(<tbody>).*?(</tbody>)',lambda m:m.group(1)+'\n'+H['tbody']+'\n      '+m.group(2),sec,count=1,flags=re.S)
sec=re.sub(r'<ul class="injsum">.*?</ul>',lambda m:H['summ'],sec,count=1,flags=re.S)
s=s[:a]+sec+s[b:]; open(P,'w').write(s); print('ok')
