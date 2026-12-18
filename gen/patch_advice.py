import json,re,os
ROOT=os.path.join(os.path.dirname(__file__),'..'); P=ROOT+'/index.html'; s=open(P).read()
TN={'叫爸爸':1,'功夫':2,'YUMA':3,'OH':4,'CBC':5,'啞唬':6,'唐粉':7,'TWCA':8,'金融':9,'閃身步':10,'波波':11,'瑰骰':12}
def wrap(t): return re.sub('|'.join(sorted(TN,key=len,reverse=True)),lambda m:f'<span class="tm tm{TN[m.group(0)]}">{m.group(0)}</span>',t)
A=json.load(open(ROOT+'/data/live_advice.json')); TX=json.load(open(os.path.dirname(__file__)+'/'+os.environ.get('ADV_TEXT','text_adv1217.json')))
a=s.find('id="advice"'); b=s.find('<section class="sec" id="roster"'); sec=s[a:b]
sec=re.sub(r'\s*<p class="stale">.*?</p>','',sec,count=1,flags=re.S)
i=sec.find('<div class="fabox">'); j=sec.find('<p class="intro">',i); k=sec.find('</p>',j)
sec=sec[:j]+'<p class="intro">'+wrap(TX['fa_intro'])+sec[k:]
j=sec.find('<tbody>',i)+7; k=sec.find('</tbody>',j); sec=sec[:j]+A['rows']+sec[k:]
cards=''
for n,info in A['info'].items():
    nd,pk,dr=TX['cards'][n]
    cards+=info['hdr']+f'  <ul><li><em class="atype a-need">該補</em><span>{wrap(nd)}</span></li><li><em class="atype a-pick">可撿</em><span>{wrap(pk)}</span></li><li><em class="atype a-drop">可放</em><span>{wrap(dr)}</span></li></ul>\n</article>\n'
i=sec.find('<div class="advgrid">')+len('<div class="advgrid">'); k=sec.rfind('</div>\n</section>')
sec=sec[:i]+'\n'+cards+'  '+sec[k:]
s=s[:a]+sec+s[b:]; open(P,'w').write(s); print('ok')
