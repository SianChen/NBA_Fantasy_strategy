# 球員卡資料 pldata（12/17 重建）：持有球員＋可撿名單；本季／近 30／14／7 天場均與每場價值；傷病
import json,os,re,sys,html
sys.path.insert(0,os.path.dirname(__file__)); from mvlog import val,load_gamelog,period_from_gamelog,NAMEFIX
import datetime as _dt
TODAY_=_dt.date.fromisoformat(os.environ['MV_TODAY']); GL=load_gamelog((TODAY_-_dt.timedelta(days=1)).isoformat()); FIXED=[]
ROOT=os.path.join(os.path.dirname(__file__),'..'); RAW=ROOT+'/data/raw/'+os.environ['RAW']+'/'
SN={1:'叫爸爸',2:'功夫',3:'YUMA',4:'OH',5:'CBC',6:'啞唬',7:'唐粉',8:'TWCA',9:'金融',10:'閃身步',11:'波波',12:'瑰骰'}
def st(x): a=x.replace('/',' ').split(); return [float(v) for v in a] if len(a)==11 else None
def blk(g,s): g=int(g) if str(g).isdigit() else 0; s=st(s) if g and s not in('-','') else None; return [g,s,round(val(s),2) if s else None]
P=ROOT+'/index.html'; H=open(P).read()
m=re.search(r'(<script[^>]*id="pldata"[^>]*>)(.*?)(</script>)',H,re.S); OLD=json.loads(m.group(2))
PID={l.split('|')[1].strip():l.split('|')[0] for l in open(RAW+'pids_new.txt') if '|' in l}
for k,v in OLD['D'].items(): PID.setdefault(k,v.get('id'))
PER={}
for ln in open(RAW+'per.txt'):
    k,n,g,raw=ln.rstrip('\n').split('|'); PER[(k,n)]=(g,raw)
INJ={x['n']:x for x in json.load(open(ROOT+'/data/live_inj.json'))}
INJH={}
ih=json.load(open(ROOT+'/data/live_inj_html.json'))['tbody']
for r in re.findall(r'<th scope="row" class="pn">(.*?)<em.*?<td class="bs">(.*?)</td>',ih): INJH[html.unescape(r[0])]=r[1]
FAN=set(); F=open(ROOT+'/fatool.html').read(); i=F.find('const D='); j=F.find(';\n',i); FD=json.loads(F[i+8:j]); FAN={f[0] for f in FD['fa']}
D={}
cur=None; L={}; T={}; lc=None
for ln in open(RAW+'r23_rost.txt'):
    ln=ln.rstrip('\n')
    if re.fullmatch(r'T\d+',ln): cur=int(ln[1:]); T[cur]=[]; lc=None; continue
    if re.fullmatch(r'L\d+',ln): lc=int(ln[1:]); L[lc]=[]; cur=None; continue
    if cur and '|' in ln: T[cur].append(ln.split('|'))
    elif lc and '|' in ln: L[lc].append(ln.split('|'))
for t,rows in T.items():
    for r,l in zip(rows,L[t]):
        n=r[1]; nb,ps=r[2].split(' ',1)
        d=dict(t=nb,ps=ps,st=r[3],o=SN[t],oc=t,sl=r[0],rk=int(r[6]) if r[6].isdigit() else None,S=blk(r[4],r[8]),
               L30=blk(*PER.get(('30',n),(0,'-'))),L14=blk(*PER.get(('14',n),(0,'-'))),L7=blk(l[0],l[2] if len(l)>2 else '-'),id=PID.get(n))
        D[n]=d
FAP={}
for ln in open(RAW+'fa_per.txt'):
    n,g7,s7,g14,s14=ln.rstrip('\n').split('|'); FAP[n]=(g7,s7,g14,s14)
FA30={l.split('|')[0]:l.rstrip('\n').split('|')[1:] for l in open(RAW+'fa_l30.txt') if '|' in l}
for ln in open(RAW+'fa.txt'):
    p=ln.rstrip('\n').split('|')
    if len(p)<9 or p[1] in D: continue
    n=p[1]; nb,ps=p[2].split(' ',1); own=p[4]
    o='自由球員' if own=='FA' else 'waiver（'+re.sub(r'W \(Dec (\d+)\)',r'12/\1',own)+' 清空）'
    g7,s7,g14,s14=FAP.get(n,(0,'-',0,'-')); g30,s30=FA30.get(n,(0,'-'))
    D[n]=dict(t=nb,ps=ps,st=p[3],o=o,fa=1,rk=p[6],ros=p[7],S=blk(p[5],p[8]),L30=blk(g30,s30),L14=blk(g14,s14),L7=blk(g7,s7),id=PID.get(n))
    for key in ('L7','L14','L30'):   # Yahoo 名單外＝沒抓到，不是 0 場：改用逐日出賽紀錄
        if D[n][key][0]==0:
            g,sx=period_from_gamelog(GL,n,TODAY_,key)
            if g: D[n][key]=[g,sx,round(val(sx),2)]; FIXED.append((n,key,g))
    if n in FAN: D[n]['sim']=1
# 12/29 使用者發現：今日前 10 的自由球員（Herbert Jones、Brandon Williams）沒有卡。render 最後用 --extra 再跑一次：頁面上出現的球員全部補卡
EXTRA=[]
if '--extra' in sys.argv:
    _b=html.unescape(re.sub(r'<script.*?</script>','',H,flags=re.S)); _hist={}
    for _d in sorted(os.listdir(ROOT+'/data/raw')):   # 隊伍、位置：由舊到新，留最新
        for _f in ('fa.txt','dayraw.txt','rkraw2.txt','rkraw.txt'):
            _q=ROOT+f'/data/raw/{_d}/{_f}'
            if not os.path.exists(_q): continue
            for _l in open(_q):
                _p=_l.rstrip('\n').split('|')
                if len(_p)<4: continue
                _n,_t=(_p[0],_p[1]) if _f=='dayraw.txt' else (_p[1],_p[2])
                if re.match(r'[A-Z]{2,3}\b.*[A-Z]',_t): _hist[NAMEFIX.get(_n,_n)]=_t.replace(' - ',' ')
    NOW={}   # 本次 Yahoo 排名頁：標記、持有、本季
    for _f in ('rkraw.txt','rkraw2.txt'):
        for _l in open(RAW+_f):
            _p=_l.rstrip('\n').split('|'); _e=NOW.setdefault(_p[1],{}); _e['tp']=_p[2].replace(' - ',' '); _e['st']=_p[3]; _e['own']=_p[4]
            if _p[0]=='S_AS_2026': _e['S']=(_p[5],_p[8]); _e['rk']=_p[6]
    for _l in open(RAW+'dayraw.txt'):
        _p=_l.rstrip('\n').split('|'); _e=NOW.setdefault(_p[0],{}); _e.setdefault('tp',_p[1]); _e.setdefault('st',_p[2]); _e.setdefault('own',_p[3])
    _TX=open(RAW+'txraw.txt').read()
    _cand=sorted(set(GL)-set(D),key=len,reverse=True)
    _rx=re.compile(r'(?<![A-Za-zÀ-ž])('+'|'.join(re.escape(x) for x in sorted(set(GL)|set(D),key=len,reverse=True))+r')(?![A-Za-zÀ-ž])')
    _seen=set(_rx.findall(_b))
    for n in sorted(_seen-set(D)):
        e=NOW.get(n,{}); tp=e.get('tp') or _hist.get(n) or ''
        if not tp: raise SystemExit(f'球員卡：{n} 查不到隊伍／位置')
        nb,ps=(tp.split(' ',1)+[''])[:2]; own=e.get('own') or 'FA'; m_=re.match(r'W \((\w{3}) (\d+)\)',own)
        if own!='FA' and not m_: raise SystemExit(f'球員卡：{n} 持有狀態看不懂 {own}')
        o='自由球員' if not m_ else f"waiver（{'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split().index(m_[1])+1}/{m_[2]} 清空）"
        d=dict(t=nb,ps=ps,st=e.get('st',''),o=o,fa=1,x=1,rk=e.get('rk'),id=PID.get(n))
        if not e and re.search(re.escape(n)+r'[^\n]*To Waivers',_TX): d['o']='waiver'
        if 'S' in e: d['S']=blk(*e['S'])
        else:
            L_=[x for u,x in GL[n].items() if u<TODAY_.isoformat()]; sx=[round(sum(c)/len(L_),4) for c in zip(*L_)]; d['S']=[len(L_),sx,round(val(sx),2)]
        for key in ('L7','L14','L30'):
            _a0=(TODAY_-_dt.timedelta(days={'L7':7,'L14':14,'L30':30}[key])).isoformat(); L_=[x for u,x in GL[n].items() if _a0<=u<TODAY_.isoformat()]
            sx=[round(sum(c)/len(L_),4) for c in zip(*L_)] if L_ else None; d[key]=[len(L_),sx,round(val(sx),2) if L_ else None]   # 4 位小數：命中率由場均相除，2 位會差 .002
        D[n]=d; EXTRA.append(n)
for n,d in D.items():
    if n in INJ: d['inj']=[INJ[n]['part'],INJ[n]['ret']+' 前後',re.sub('<[^>]+>','',INJH.get(n,''))]
# 12/25 使用者要求：近 14 天逐場。g14＝新到舊 [台灣日期, 對手, 分鐘, 命中, 出手, 罰進, 罰球, 三分, 得分, 籃板, 助攻, 抄截, 阻攻, 失誤, 價值]；球隊有比賽但沒上場只有 [日期, 對手]
MIN={}
for _f in sorted(os.listdir(ROOT+'/data/gamelog')):
    for _l in open(ROOT+'/data/gamelog/'+_f):
        _p=_l.rstrip('\n').split('|')
        if len(_p)>=11: MIN[(NAMEFIX.get(_p[0],_p[0]),_f[:10])]=int(float(_p[1].split(':')[0]))
SCH={}
for _l in open(ROOT+'/data/sched_season.txt'):
    _p=_l.rstrip('\n').split('|')
    if len(_p)>=3: SCH.setdefault(_p[1],{})[_p[0]]='@'+_p[2]; SCH.setdefault(_p[2],{})[_p[0]]=_p[1]
TMH={}   # 球員當天所屬球隊（換過隊的人要用當時的隊查對手）
for _f in sorted(os.listdir(ROOT+'/data/gamelog_team')):
    for _l in open(ROOT+'/data/gamelog_team/'+_f):
        _n,_t=_l.rstrip('\n').split('|'); TMH.setdefault(NAMEFIX.get(_n,_n),{})[_f[:10]]=_t
def team_on(n,u,cur):
    h=TMH.get(n,{})
    if u in h: return h[u]
    e=[x for x in h if x<u]; l=[x for x in h if x>u]
    return cur if not l else (h[max(e)] if e else h[min(l)])
_a=(TODAY_-_dt.timedelta(days=14)).isoformat(); _b=(TODAY_-_dt.timedelta(days=1)).isoformat(); NOOPP=[]
_i=lambda v:int(v) if v==int(v) else v
for n,d in D.items():
    pl={u:x for u,x in GL.get(n,{}).items() if _a<=u<=_b}; tm={}
    for k in range(14):
        u=(TODAY_-_dt.timedelta(days=14-k)).isoformat(); o=SCH.get(team_on(n,u,d['t']),{}).get(u)
        if o: tm[u]=o
    R=[]
    for u in sorted(set(pl)|set(tm),reverse=True):
        t=_dt.date.fromisoformat(u)+_dt.timedelta(days=1); lab=f'{t.month}/{t.day}'
        if u in pl:
            if u not in tm: NOOPP.append((n,u))
            R.append([lab,tm.get(u,'')]+[MIN.get((n,u),0)]+[_i(v) for v in pl[u]]+[round(val(pl[u]),1)])
        else: R.append([lab,tm[u]])
    if R: d['g14']=R
miss=[n for n,d in D.items() if not d['id']]
# 姓氏別名：沿用舊的，再補新球員中唯一的姓氏
A={k:v for k,v in OLD.get('A',{}).items() if v in D}
last={}
for n in D:
    if n not in EXTRA: last.setdefault(n.split()[-1],[]).append(n)
for k,v in last.items():
    if len(v)==1 and k not in A and v[0] not in OLD['D'] and len(k)>4 and k not in('Battle','Small','Young','Green','Brown','Wolf','Black','White','Grant','Jones','Wagner','Collins','Murray'): A[k]=v[0]
J=json.dumps(dict(D=D,A=A),ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
H=H[:m.start(2)]+J+H[m.end(2):]; open(P,'w').write(H)
# 12/22 事故 21：撿人模擬頁自己也有一份球員卡資料，12/17 重建後一直沒跟著更新；兩頁寫同一份
F=open(ROOT+'/fatool.html').read(); fm=re.search(r'(<script[^>]*id="pldata"[^>]*>)(.*?)(</script>)',F,re.S); open(ROOT+'/fatool.html','w').write(F[:fm.start(2)]+J+F[fm.end(2):])
print(len(D),len(A),'no id:',miss); print('補卡',len(EXTRA),EXTRA)
print('gamelog 補回',FIXED); print('逐場對不到賽程（換過隊）',NOOPP)
