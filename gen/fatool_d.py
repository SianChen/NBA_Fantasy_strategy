# 撿人模擬資料 D（12/17 重建）：陣容（近 7／14 天）、可撿名單、本週剩餘賽程、本週對戰 mx
import json,os,re,sys,subprocess
ROOT=os.path.join(os.path.dirname(__file__),'..'); RAW=ROOT+'/data/raw/'+os.environ['RAW']+'/'
READ=sys.argv[1]; FROMD=int(sys.argv[2])  # 讀取時間；本週剩餘從美東幾號起
P=ROOT+'/fatool.html'; s=open(P).read(); i=s.find('const D='); j=s.find(';\n',i); D=json.loads(s[i+8:j])
def st(x): a=x.replace('/',' ').split(); return [float(v) for v in a] if len(a)==11 else None
BAD={'O','INJ','SUSP','NA','OFS'}
# 陣容
T={};cur=None;L={};lc=None
for ln in open(RAW+'r23_rost.txt'):
    ln=ln.rstrip('\n')
    if re.fullmatch(r'T\d+',ln): cur=int(ln[1:]); T[cur]=[]; lc=None; continue
    if re.fullmatch(r'L\d+',ln): lc=int(ln[1:]); L[lc]=[]; cur=None; continue
    if cur and '|' in ln: T[cur].append(ln.split('|'))
    elif lc and '|' in ln: L[lc].append(ln.split('|'))
P14={}
for ln in open(RAW+'per.txt'):
    k,n,g,raw=ln.rstrip('\n').split('|')
    if k=='14': P14[n]=(int(g),st(raw) if raw!='-' else None)
for t in D['teams']:
    rows=T[t['id']]; l7=L[t['id']]; assert len(rows)==len(l7),(t['id'],len(rows),len(l7))
    pl=[]
    for r,l in zip(rows,l7):
        slot,n,nb,stt=r[0],r[1],r[2].split()[0],r[3]
        g7=int(l[0]) if l[0].isdigit() else 0; s7=st(l[2]) if g7 else None
        g14,s14=P14.get(n,(0,None))
        pl.append([n,nb,slot,stt,0 if stt in BAD else 1,g7,s7,g14,s14 if g14 else None])
    t['p']=pl
# 可撿
FA={}
for ln in open(RAW+'fa.txt'):
    p=ln.rstrip('\n').split('|')
    if len(p)<5: continue
    nb,pos=p[2].split(' ',1); own=p[4]
    lab='自由球員' if own=='FA' else 'waiver '+re.sub(r'W \(Dec (\d+)\)',r'12/\1',own)
    FA[p[1]]=(nb,pos,p[3],lab)
fa=[]
sys.path.insert(0,os.path.dirname(__file__)); from mvlog import load_gamelog,period_from_gamelog,FAOUT
import datetime as _dt
TODAY_=_dt.date.fromisoformat(os.environ['MV_TODAY']); GL=load_gamelog((TODAY_-_dt.timedelta(days=1)).isoformat())
for ln in open(RAW+'fa_per.txt'):
    n,g7,s7,g14,s14=ln.rstrip('\n').split('|'); g7=int(g7); g14=int(g14)
    if n not in FA or FA[n][2] in FAOUT: continue   # 12/22：可撿名單不含傷停
    s7=st(s7) if g7 else None; s14=st(s14) if g14 else None
    if not g7: g7,s7=period_from_gamelog(GL,n,TODAY_,'L7')     # 12/20：Yahoo 名單外不等於 0 場
    if not g14: g14,s14=period_from_gamelog(GL,n,TODAY_,'L14')
    if g7==0 and g14==0: continue
    nb,pos,stt,lab=FA[n]
    fa.append([n,nb,pos,stt,lab,g7,s7,g14,s14])
D['fa']=fa
# 賽程、對戰
# 12/21 換週：本週 NBA 賽程從 data/raw/<RAW>/sched_w<WEEK>.txt 重建（日|客|主），撿人模擬每日先發的日期都從這裡讀
WEEK=int(os.environ['WEEK'])
WB={8:('12/14','12/20',14,20),9:('12/21','12/27',21,27),10:('12/28','1/3',28,34)}
AB={'Atlanta Hawks':'ATL','Brooklyn Nets':'BKN','Boston Celtics':'BOS','Charlotte Hornets':'CHA','Chicago Bulls':'CHI','Cleveland Cavaliers':'CLE','Dallas Mavericks':'DAL','Denver Nuggets':'DEN','Detroit Pistons':'DET','Golden State Warriors':'GSW','Houston Rockets':'HOU','Indiana Pacers':'IND','Los Angeles Clippers':'LAC','Los Angeles Lakers':'LAL','Memphis Grizzlies':'MEM','Miami Heat':'MIA','Milwaukee Bucks':'MIL','Minnesota Timberwolves':'MIN','New Orleans Pelicans':'NOP','New York Knicks':'NYK','Oklahoma City Thunder':'OKC','Orlando Magic':'ORL','Philadelphia 76ers':'PHI','Phoenix Suns':'PHX','Portland Trail Blazers':'POR','Sacramento Kings':'SAC','San Antonio Spurs':'SAS','Toronto Raptors':'TOR','Utah Jazz':'UTA','Washington Wizards':'WAS'}
SF=RAW+f'sched_w{WEEK}.txt'
if os.path.exists(SF):
    sch={k:[] for k in AB.values()}
    for ln in open(SF):
        if ln.startswith('#') or not ln.strip(): continue
        d,a_,h_=ln.strip().split('|'); sch[AB[a_]].append(int(d)); sch[AB[h_]].append(int(d))
    D['sch']={k:sorted(v) for k,v in sch.items()}; D['wk']=f'{WB[WEEK][0]}–{WB[WEEK][1]}'
assert D['wk']==f'{WB[WEEK][0]}–{WB[WEEK][1]}', 'fatool 賽程不是本週'
D['sch']={k:[d for d in v if d>=FROMD] for k,v in D['sch'].items()}
assert any(D['sch'].values()), '本週剩餘賽程是空的（12/14 事故）'
LD=json.load(open(ROOT+'/data/live_D.json'))['t']
mx={}
for a,x in LD.items():
    b=str(x['op']); y=LD[b]
    mx[a]=dict(o=int(b),sa=x['sa'],sb=y['sa'],fa=x['f'],fb=y['f'],ra=x['rem'],rb=y['rem'],rem=x['rem']+y['rem'],tot=x['tot']+y['tot'])
D['mx']={k:mx[k] for k in D['mx']} if set(D['mx'])<=set(mx) else mx
D['date']=READ; ED=WB[WEEK][3]; D['tbd']=f'第 {WEEK} 週美東 {WB[WEEK][0]} 開打，剩 12/{FROMD}–12/{ED} {ED+1-FROMD} 天'
s=s[:i]+'const D='+json.dumps(D,ensure_ascii=False,separators=(',',':'))+s[j:]
open(P,'w').write(s); print('teams',[len(t['p']) for t in D['teams']],'fa',len(fa))
