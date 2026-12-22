# 球員卡資料 pldata（12/17 重建）：持有球員＋可撿名單；本季／近 30／14／7 天場均與每場價值；傷病
import json,os,re,sys,html
sys.path.insert(0,os.path.dirname(__file__)); from mvlog import val,load_gamelog,period_from_gamelog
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
for n,d in D.items():
    if n in INJ: d['inj']=[INJ[n]['part'],INJ[n]['ret']+' 前後',re.sub('<[^>]+>','',INJH.get(n,''))]
miss=[n for n,d in D.items() if not d['id']]
# 姓氏別名：沿用舊的，再補新球員中唯一的姓氏
A={k:v for k,v in OLD.get('A',{}).items() if v in D}
last={}
for n in D: last.setdefault(n.split()[-1],[]).append(n)
for k,v in last.items():
    if len(v)==1 and k not in A and v[0] not in OLD['D'] and len(k)>4 and k not in('Battle','Small','Young','Green','Brown','Wolf','Black','White','Grant','Jones','Wagner','Collins','Murray'): A[k]=v[0]
J=json.dumps(dict(D=D,A=A),ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
H=H[:m.start(2)]+J+H[m.end(2):]; open(P,'w').write(H)
# 12/22 事故 21：撿人模擬頁自己也有一份球員卡資料，12/17 重建後一直沒跟著更新；兩頁寫同一份
F=open(ROOT+'/fatool.html').read(); fm=re.search(r'(<script[^>]*id="pldata"[^>]*>)(.*?)(</script>)',F,re.S); open(ROOT+'/fatool.html','w').write(F[:fm.start(2)]+J+F[fm.end(2):])
print(len(D),len(A),'no id:',miss)
print('gamelog 補回',FIXED)
