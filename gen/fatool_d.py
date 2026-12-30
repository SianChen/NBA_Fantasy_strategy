# 撿人模擬資料 D（12/17 重建）：陣容（近 7／14 天）、可撿名單、本週剩餘賽程、本週對戰 mx
import json,os,re,sys,subprocess
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from mvlog import wdate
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
# 12/22 使用者同意：標 O 的人從預估歸隊日（傷兵榜，CBS／ESPN）起算場次；本季 Yahoo 排名前 100 不列入建議放掉
INJR={}
for x in json.load(open(ROOT+'/data/live_inj.json')):
    _m,_d=map(int,x['ret'].split('/')); INJR[x['n']]=(__import__('datetime').date(2027 if _m<10 or x['w']>30 else 2026,_m,_d)-__import__('datetime').date(2026,11,30)).days   # 12/1＝1，和賽程表同一套日號
# 傷兵榜只有前 40 名；其餘直接讀 CBS、ESPN 當下頁面，取較晚者（CBS 寫 Game Time Decision 就看 ESPN 的下一個比賽日）
_AL={'PJ Washington':'P.J. Washington','Jabari Smith':'Jabari Smith Jr.','Jimmy Butler':'Jimmy Butler III'}; _R2={}
_MO={m:i+1 for i,m in enumerate('Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split())}
for _f,_c in (('cbs_inj.txt',4),('espn_inj.txt',2)):
    for _l in open(RAW+_f):
        _p=_l.rstrip('\n').split('|')
        if len(_p)<5: continue
        _x=re.search(r'([A-Z][a-z]{2}) (\d+)\s*$',_p[_c]); _n=_AL.get(_p[0],_p[0])
        if 'season' in _p[_c]: _R2[_n]=999
        elif _x and _x[1] in _MO:
            _m=_MO[_x[1]]; import datetime as _q; _R2[_n]=max(_R2.get(_n,0),(_q.date(2027 if _m<10 else 2026,_m,int(_x[2]))-_q.date(2026,11,30)).days)
for _n,_v in _R2.items(): INJR.setdefault(_n,_v)
import unicodedata as _u; _na=lambda s:''.join(c for c in _u.normalize('NFD',s) if not _u.combining(c)); _R3={_na(k):v for k,v in _R2.items()}
class _I(dict):
    def get(self,k,d=None): return dict.get(self,k) if k in self else _R3.get(_na(k),d)
INJR=_I(INJR)
for t in D['teams']:
    rows=T[t['id']]; l7=L[t['id']]; assert len(rows)==len(l7),(t['id'],len(rows),len(l7))
    pl=[]
    for r,l in zip(rows,l7):
        slot,n,nb,stt=r[0],r[1],r[2].split()[0],r[3]
        g7=int(l[0]) if l[0].isdigit() else 0; s7=st(l[2]) if g7 else None
        g14,s14=P14.get(n,(0,None))
        pl.append([n,nb,slot,stt,0 if stt in BAD else 1,g7,s7,g14,s14 if g14 else None,(INJR.get(n,999) if stt in BAD else 0),int(r[6]) if r[6].isdigit() else 0])
    t['p']=pl
# 可撿
FA={}
for ln in open(RAW+'fa.txt'):
    p=ln.rstrip('\n').split('|')
    if len(p)<5: continue
    nb,pos=p[2].split(' ',1); own=p[4]
    lab='自由球員' if own=='FA' else 'waiver '+(wdate(own) or own)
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
if FROMD<WB[WEEK][2]: FROMD+=31   # 1 月：賽程檔的日號接著 12 月數（1/1＝32）
assert D['wk']==f'{WB[WEEK][0]}–{WB[WEEK][1]}', 'fatool 賽程不是本週'
D['sch']={k:[d for d in v if d>=FROMD] for k,v in D['sch'].items()}
assert any(D['sch'].values()), '本週剩餘賽程是空的（12/14 事故）'
LD=json.load(open(ROOT+'/data/live_D.json'))['t']
mx={}
for a,x in LD.items():
    b=str(x['op']); y=LD[b]
    mx[a]=dict(o=int(b),sa=x['sa'],sb=y['sa'],fa=x['f'],fb=y['f'],ra=x['rem'],rb=y['rem'],rem=x['rem']+y['rem'],tot=x['tot']+y['tot'])
D['mx']={k:mx[k] for k in D['mx']} if set(D['mx'])<=set(mx) else mx
_dl=lambda d:f'12/{d}' if d<=31 else f'1/{d-31}'   # 12/30：以前會寫出 12/34
D['date']=READ; ED=WB[WEEK][3]; D['tbd']=f'第 {WEEK} 週美東 {WB[WEEK][0]} 開打，剩 {_dl(FROMD)}–{_dl(ED)} {ED+1-FROMD} 天'
s=s[:i]+'const D='+json.dumps(D,ensure_ascii=False,separators=(',',':'))+s[j:]
open(P,'w').write(s); print('teams',[len(t['p']) for t in D['teams']],'fa',len(fa))
