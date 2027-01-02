import json,re,collections
R='data/raw/2027-01-02/'
ID=dict(zip(range(1,13),'叫爸爸 功夫 YUMA OH CBC 啞唬 唐粉 TWCA 金融 閃身步 波波 瑰骰'.split()))
T=json.load(open('data/live_today.json'))['rows']
print('TODAY'); 
for r in re.findall(r'<tr>.*?</tr>',T,re.S): print(' ',re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',r)))
s=re.sub(r'<[^>]+>',' ',json.dumps(json.load(open('data/live_today.json')),ensure_ascii=False)); print(list(json.load(open('data/live_today.json'))))
print('ADV'); A=json.load(open('data/live_advice.json'))['info']
for t,a in A.items(): print(t,a['pw'],a['sc'],'need',a['need'],'pick',a['pick'],a['pz'],'drop',a['drop'],a['rem'],'ps',a['ps'])
G=json.load(open('data/live_gm.json'))
print('GM'); 
for i in G['order']:
    g=G['G'][str(i)];p=G['PREV'][str(i)];print(ID[i],round(g['tot'],1),[round(c) for c in g['c']],'prev',p.get('rank'),round(p['tot'],1),[round(c) for c in p['c']] if 'c' in p else '',G['ST'][str(i)],'pen',G['pen'].get(str(i)))
teams={'CLE','CHA','NYK','DEN','MIN','IND','MIA','NOP','DAL','ATL','LAL','CHI','UTA','OKC','BKN','GSW','SAC','PHX','BOS','POR'}
print('ROSTER'); cur=0
L7={};L=open(R+'r23_rost.txt').read().split('\n')
for l in L:
    if re.fullmatch(r'T\d+',l): cur=int(l[1:]); print(ID[cur]); continue
    if l.startswith('L'): break
    p=l.split('|')
    if len(p)>4:
        nba=p[2].split()[0]; pl=nba in teams
        f=('*' if pl else '')+(p[3] or '')
        print('   ',p[0],p[1],nba,f, end=';')
        if p[0] in('Util',) or p[0].startswith('IL'): print()
