# 剩餘場次對照：Yahoo Remaining 對 NBA 賽程（每日最多 10 個先發格、扣傷兵、不檢查位置）。少 3 場以上＝先發沒排好或讀取太早，出版前要重讀
import json,re,os,datetime
RAW=os.environ['RAW']; D0=int(RAW[-2:])+(31 if RAW[5:7]=='01' else 0)
T=dict(zip('ATL BOS BKN CHA CHI CLE DAL DEN DET GSW HOU IND LAC LAL MEM MIA MIL MIN NOP NYK OKC ORL PHI PHX POR SAC SAS TOR UTA WAS'.split(),'Hawks|Celtics|Nets|Hornets|Bulls|Cavaliers|Mavericks|Nuggets|Pistons|Warriors|Rockets|Pacers|Clippers|Lakers|Grizzlies|Heat|Bucks|Timberwolves|Pelicans|Knicks|Thunder|Magic|76ers|Suns|Trail Blazers|Kings|Spurs|Raptors|Jazz|Wizards'.split('|')))
sch=[l.strip().split('|') for l in open('data/raw/'+RAW+f'/sched_w{os.environ["WEEK"]}.txt') if l[0]!='#']
LAST=max(int(s[0]) for s in sch); cur=None;R={}
for l in open('data/raw/'+RAW+'/r23_rost.txt'):
    l=l.rstrip('\n')
    if re.fullmatch(r'T\d+',l):cur=int(l[1:]);R[cur]=[];continue
    if re.fullmatch(r'L\d+',l):cur=None
    if cur and '|' in l:R[cur].append(l.split('|'))
inj={x['n']:x['ret'] for x in json.load(open('data/live_inj.json'))}
def back(n,st,d):
    if st not in('O','OFS','INJ'): return True
    r=inj.get(n); 
    if not r: return d>D0
    m,dd=map(int,r.split('/')); return (dd if m==12 else dd+31 if m==1 else 99)<=d
D=json.load(open('data/live_D.json'))['t']
for t in R:
    tot=0; big=0
    for d in range(D0,LAST+1):
        g=[p for p in R[t] if p[0] not in('IL','IL+') and any(x[0]==str(d) and (x[1].endswith(T[p[2].split()[0]]) or x[2].endswith(T[p[2].split()[0]])) for x in sch)]
        tot+=min(10,sum(back(p[1],p[3],d) for p in g)); big+=min(10,len(g))
    x=D[str(t)]; print(x['n'],'Yahoo剩',x['rem'],'賽程模擬(扣傷兵)',tot,'不扣',big,'差',x['rem']-tot)
