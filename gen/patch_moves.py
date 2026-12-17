import json,re,os,sys
sys.path.insert(0,os.path.dirname(__file__)); import mvtab as M
ROOT=os.path.join(os.path.dirname(__file__),'..'); P=ROOT+'/index.html'; s=open(P).read()
TXT=json.load(open(os.path.dirname(__file__)+'/text_mv1217.json'))
a=s.find('id="moves"'); b=s.find('</section>',a); sec=s[a:b]
i=sec.find('<div class="rngv'); sec=sec[:i]+M.render(TXT)+'\n  '
sec=re.sub(r'\s*<p class="stale">.*?</p>','',sec,count=1,flags=re.S)
sec=sec.replace('經理人排名的「異動」分數用的是另一套估值','12/17 起交易（例如 金融 ↔ YUMA）也列進來：換入算加入、換出算釋出，算法相同。經理人排名的「異動」分數用的是另一套估值',1)
s=s[:a]+sec+s[b:]; open(P,'w').write(s); print('ok')
