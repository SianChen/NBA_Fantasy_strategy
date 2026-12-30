# 異動評比（12/14 規則，12/17 重建）：每筆只算異動之後、期間之內的比賽；淨效益＝留下的補進單場平均價值相加 − 釋出者相加
import json,os,re,math,datetime as dt,collections
FAOUT={'O','OFS','INJ','SUSP','NA'}   # 12/22 使用者指定：所有「可撿」建議都不含這些狀態（OFS＝本季報銷）；Q、GTD 照列
ROOT=os.path.join(os.path.dirname(__file__),'..')
F=open(ROOT+'/fatool.html').read(); i=F.find('const D='); j=F.find(';\n',i); FD=json.loads(F[i+8:j])
FGP,FTP,MU,SD=FD['fgp'],FD['ftp'],FD['mu'],FD['sd']
def cats(x):  # x: fgm fga ftm fta 3pm pts reb ast stl blk to
    return [x[0]-FGP*x[1],x[2]-FTP*x[3],x[4],x[5],x[6],x[7],x[8],x[9],-x[10]]
def zs(x): return [(v-MU[k])/SD[k] for k,v in enumerate(cats(x))]
def val(x): return sum(min(q,0) if k==8 else q for k,q in enumerate(zs(x)))
NAMEFIX={'Bobby Portis Jr.':'Bobby Portis','Christian Anderson':'Christian Anderson Jr.'}   # 同一人兩種寫法，統一成 Yahoo 現行寫法
def load_gamelog(upto):
    G=collections.defaultdict(dict)  # name -> {usdate: line}
    for f in sorted(os.listdir(ROOT+'/data/gamelog')):
        d=f[:10]
        if d>upto: continue
        for ln in open(ROOT+'/data/gamelog/'+f):
            p=ln.rstrip('\n').split('|')
            if len(p)<11: continue
            fg=p[2].split('/'); ft=p[3].split('/')
            G[NAMEFIX.get(p[0],p[0])][d]=[float(fg[0]),float(fg[1]),float(ft[0]),float(ft[1])]+[float(v) for v in p[4:11]]
    return G
MO3={m:i+1 for i,m in enumerate('Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split())}
def wdate(own):   # Yahoo 'W (Jan 2)' → '1/2'（12/30：以前只認 Dec，跨年會印出原文）
    m=re.match(r'W \((\w{3}) (\d+)\)',own); return f'{MO3[m[1]]}/{m[2]}' if m else None
def md(s,year=None):  # 'M/D' → date（10–12 月是 2026）
    m,d=map(int,s.split('/')); return dt.date(year or (2027 if m<10 else 2026),m,d)
def team_events(ref_all):
    """12/16 版整季明細 → 各隊依時間排序的事件 [(date,act,player)]（同日依原表由舊到新）"""
    E={}
    for t in ref_all: E[t['tm']]=[(md(r[0]),'add' if r[1]=='加入' else 'drop',r[2]) for r in reversed(t['rows'])]
    return E
def segments(ev, p_idx, end):
    """事件 p_idx 之後該球員算分的 US 日期區間 [a,b]（含）"""
    d,act,p=ev[p_idx]
    if act=='add':
        for k in range(p_idx+1,len(ev)):
            if ev[k][2]==p and ev[k][1]=='drop': return d, ev[k][0]-dt.timedelta(days=1)
        return d,end
    return d,end
def player_val(G,p,a,b,mode):
    L=[x for u,x in G.get(p,{}).items() if a<=dt.date.fromisoformat(u)<=b]
    if not L: return None,0,None
    if mode=='mean_of_val': v=sum(val(x) for x in L)/len(L)
    else: v=val([sum(c)/len(L) for c in zip(*L)])
    z=[sum(c)/len(L) for c in zip(*[zs(x) for x in L])]
    return v,len(L),z

# 12/20：Yahoo 可撿名單的近 7／14／30 天只抓前 150 名，名單外的人會被當成 0 場（Poole 近 7 天其實打 4 場）。
# 讀取日 TODAY 的期間：近 N 天＝美東 TODAY−N … TODAY−1（和 Yahoo 一致，已比對持有球員）。
PERIOD_DAYS={'L7':7,'L14':14,'L30':30}
def period_from_gamelog(G,name,today,key):
    a=(today-dt.timedelta(days=PERIOD_DAYS[key])).isoformat(); b=(today-dt.timedelta(days=1)).isoformat()
    L=[x for u,x in G.get(name,{}).items() if a<=u<=b]
    return len(L),([round(sum(c)/len(L),2) for c in zip(*L)] if L else None)
