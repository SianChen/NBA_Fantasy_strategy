# 最佳 GM（12/17 重建；12/21 戰績、實力改由歷週終局重算）；陣容＝近 14 天前 13 人；異動＝異動評比整季淨效益；紀律＝先發格的傷停
import json,os,re,sys,datetime as dt,collections
sys.path.insert(0,os.path.dirname(__file__)); import mvtab as M
ROOT=os.path.join(os.path.dirname(__file__),'..'); P=ROOT+'/index.html'; S=open(P).read()
SN=M.SN
OLD=__import__('subprocess').run(['git','-C',ROOT,'show',os.environ['GM_PREV']+':index.html'],capture_output=True,text=True).stdout
a=OLD.find('id="gm"'); osec=OLD[a:OLD.find('</section>',a)]
PREV={}
for i,tr in enumerate(re.findall(r'<tr><td class="num">\d+</td>.*?</tr>',osec,re.S)):
    t=int(re.search(r'class="tm tm(\d+)"',tr).group(1)); sc=list(map(int,re.findall(r'class="num hm"[^>]*>(\d+)<',tr)))
    m_=re.search(r'GM ([\d.]+) 分',tr) or re.search(r'class="gtrk"><i style="width:([\d.]+)%"',tr)   # 12/21：12/20 版起總分只在長條寬度
    tot=float(m_.group(1)) if m_ else None
    PREV[t]=dict(rank=i+1,rec=sc[0],str=sc[1],tot=tot)
PD=json.loads(re.search(r'<script[^>]*id="pldata"[^>]*>(.*?)</script>',S,re.S).group(1))['D']
R=json.load(open(ROOT+'/data/live_roster.json'))
ROS={next(k for k,v in SN.items() if v==r[0]):r[1] for r in R['w2']['rows']}
VAR={x['t']:x['net'] for x in M.RES['all']['teams']}
pen={}
for t in SN:
    ps=[d for d in PD.values() if d.get('oc')==t]
    pen[t]=sum(1 for d in ps if d['st']=='O' and d['sl'] not in('BN','IL','IL+'))+0.5*sum(1 for d in ps if d['st']=='Q' and d['sl'] not in('BN','IL','IL+'))+sum(1 for d in ps if d['S'][0]==0)
def mm(D,inv=False):
    lo,hi=min(D.values()),max(D.values())
    return {k:(100.0 if hi==lo else ((hi-v) if inv else (v-lo))/(hi-lo)*100) for k,v in D.items()}
ROSs=mm(ROS); VARs=mm(VAR); DISs=mm(pen,True)
# 12/21：戰績＝第 1–(WEEK-1) 週類別勝率（平手半類）、實力＝每週對全聯盟平均勝類，都由 data/weeks.txt 重算（gen/weeks.py）
NW=int(os.environ['WEEK']); WK=json.load(open(ROOT+'/data/live_weeks.json')); assert WK['LAST']==NW-1,'live_weeks.json 不是本週版本'
G={}
for t in SN:
    c=[WK['REC'][str(t)],WK['STR'][str(t)],ROSs[t],VARs[t],DISs[t]]
    G[t]=dict(c=c,tot=.3*c[0]+.2*c[1]+.2*c[2]+.2*c[3]+.1*c[4])
order=sorted(SN,key=lambda t:-G[t]['tot'])
# 每週加入人數（第 7 週兩週一輪）
W0=[dt.date(2026,10,20),dt.date(2026,10,26),dt.date(2026,11,2),dt.date(2026,11,9),dt.date(2026,11,16),dt.date(2026,11,23),dt.date(2026,11,30),dt.date(2026,12,14),dt.date(2026,12,21),dt.date(2026,12,28),dt.date(2027,1,4)]
NW=int(os.environ['WEEK'])
def wk(d):
    for i in range(NW):
        if W0[i]<=d<W0[i+1]: return i
    return NW-1
ST={}
for t,ev in M.EV.items():
    adds=[e for e in ev if e[1]=='add' and e[3]!='trade']
    cnt=collections.Counter(wk(e[0]) for e in adds)
    quick=0
    for i,e in enumerate(ev):
        if e[1]=='add':
            dr=next((f for f in ev[i+1:] if f[2]==e[2] and f[1]=='drop'),None)
            if dr and (dr[0]-e[0]).days<=3: quick+=1
    keep=sum(1 for r in [x for x in M.RES['all']['teams'] if x['t']==t][0]['plus'] if r['now']=='還在隊上')
    ST[t]=dict(n=len(adds),wk=[cnt.get(i,0) for i in range(NW)],quick=quick,keep=keep,net=VAR[t])
json.dump(dict(order=order,G=G,PREV=PREV,ST=ST,pen=pen,ROS=ROS),open(ROOT+'/data/live_gm.json','w'),ensure_ascii=False,indent=0)
for i,t in enumerate(order): print(i+1,SN[t],round(G[t]['tot'],1),[round(x) for x in G[t]['c']],'prev',PREV[t]['rank'],PREV[t]['tot'],ST[t],'pen',pen[t],'ros',ROS[t])
