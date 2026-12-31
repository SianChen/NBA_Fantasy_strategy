# 前 40 名傷兵：Yahoo 排名（S_AS 本季）裡標 O/Q/D/INJ 的前 40 人；歸隊日取 CBS、ESPN 較晚者，GTD／day-to-day 視為下一個比賽日
import json,os,re,sys,datetime as dt,html
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from mvlog import wdate
ROOT=os.path.join(os.path.dirname(__file__),'..'); RAW=ROOT+'/data/raw/'+os.environ['RAW']+'/'
TODAY=dt.date.fromisoformat(os.environ['INJ_TODAY']); SPAN=29  # 長條從 TODAY 畫 29 天
SN={'叫爸爸':1,'功夫':2,'YUMA':3,'OH':4,'CBC':5,'啞唬':6,'唐粉':7,'TWCA':8,'金融':9,'閃身步':10,'波波':11,'瑰骰':12}
FULL={'叫爸爸🥵':'叫爸爸','功夫肯尼':'功夫','YUMA':'YUMA','OH MY GAWD 💅':'OH','CBC':'CBC','啞唬奇摩管理員':'啞唬','唐粉俱樂部':'唐粉','TWCA Paladin':'TWCA','金融監督管理委員會主委':'金融','閃身步 蝦嘎啦嘎嘣':'閃身步','波波維奇娶徒弟前妻':'波波','瑰骰狠大':'瑰骰'}
PART={'achilles':'阿基里斯腱','head':'頭部','oblique':'腹斜肌','elbow':'手肘','knee':'膝','leg':'腿','ankle':'腳踝','hamstring':'大腿後側','illness':'生病','rest':'輪休','calf':'小腿','hand':'手','back':'背','finger':'手指','foot':'腳','groin':'鼠蹊','lower leg':'小腿','shoulder':'肩','personal':'個人因素','abdomen':'腹部','shin':'脛骨','adductor':'內收肌','unknown':'未說明','wrist':'手腕','hip':'髖','nose':'鼻','face':'臉','toe':'腳趾','thumb':'拇指','pectoral':'胸大肌','neck':'頸','thigh':'大腿','concussion':'腦震盪','quadriceps':'股四頭肌','quad':'股四頭肌','rib':'肋骨','ribs':'肋骨','chest':'胸','eye':'眼','heel':'腳跟','forearm':'前臂','spine':'脊椎','lower back':'下背','-':'未說明','trade':'交易未完成','arm':'手臂'}
def d(s):  # 季中日期：1–5 月是 2027；6 月以後若早於讀取日 60 天以上（CBS 用「至少到 10/1」表示本季報銷），算下一季
    m,dd=map(int,s.split('/')); x=dt.date(2027 if m<6 else 2026,m,dd)
    return x.replace(year=2027) if x<TODAY-dt.timedelta(days=60) else x
def f(x): return f'{x.month}/{x.day}'
WEEK0=dt.date(2026,12,14)
def week(x): return 8+(x-WEEK0).days//7
def tm(n): return f'<span class="tm tm{SN[n]}">{n}</span>'
# Yahoo 排名與狀態
rows=[]
for ln in open(RAW+'rkraw2.txt').read().splitlines()+open(RAW+'rkraw.txt').read().splitlines():
    p=ln.split('|')
    if p[0]!='S_AS_2026' or not p[3]: continue
    rows.append(dict(n=p[1],nba=p[2].split(' - ')[0],st=p[3],own=p[4],rk=int(p[6])))
rows.sort(key=lambda r:r['rk']); rows=rows[:40]
SRC={l.split('\t')[0]:l.rstrip('\n').split('\t') for l in open(RAW+'inj_src.tsv') if not l.startswith('#')}
SLOT={}
cur=None
for ln in open(RAW+'r23_rost.txt'):
    ln=ln.rstrip('\n')
    if re.fullmatch(r'T\d+',ln): cur=1; continue
    if re.fullmatch(r'L\d+',ln): cur=None; continue
    if cur and '|' in ln: q=ln.split('|'); SLOT[q[1]]=q[0]
out=[]
for r in rows:
    s=SRC[r['n']]; _,cd,part,cst,ed,er,est=s[:7]; off=s[7] if len(s)>7 else '-'   # 12/21：第 8 欄＝當天比賽的官方／球隊傷病報告
    dates=[]; bs=[]
    if cst.startswith('OUT:'):
        x=d(cst[4:]); dates.append(x)
        bs.append(f'CBS {cd} 列 O、本季報銷' if x.year==2027 and x.month>=6 else f'CBS {cd} 列 O、最快 {cst[4:]}')
    elif cst=='GTD': bs.append(f'CBS {cd} 列 game-time decision')
    else: bs.append('CBS 沒有列出')
    if est=='-': bs.append('ESPN 也沒有列出' if cst=='-' else 'ESPN 沒有列出')
    else:
        e=d(er)
        if est=='DTD': bs.append(f'ESPN {ed} 列 day-to-day、預估 {er}')
        else: bs.append(f'ESPN {ed}：預估 {er}')
        dates.append(e)
    ret=max(dates+[TODAY]) if dates else TODAY
    if est=='-' and not cst.startswith('OUT:'): ret=TODAY   # 12/22：day-to-day 改用 ESPN 寫的下一個比賽日（球隊今天沒比賽時不能算今天歸隊）
    if len(dates)==2 and dates[0]==dates[1] and cst.startswith('OUT:') and est=='Out': bs=[f'CBS {cd}、ESPN {ed} 都預估最快 {f(ret)}']
    if cst=='-' and est=='-': bs=['CBS、ESPN 都沒有列出，只有 Yahoo 標示']
    if off=='Out':
        ret=max(ret,TODAY+dt.timedelta(days=1)); bs.append(f'{f(TODAY)} 官方傷病報告列缺陣')
    elif off in ('Q','P','D'): bs.append(f'{f(TODAY)} 官方傷病報告列 {dict(Q="questionable",P="probable",D="doubtful")[off]}')
    ow=FULL.get(r['own'])
    if ow: owner=ow
    elif r['own']=='FA': owner='自由球員'
    else: owner='waiver'
    sl=SLOT.get(r['n']) if ow else None
    tail=''
    if sl=='IL': tail='在 IL。'
    elif sl=='BN': tail='在板凳。'
    elif sl: tail=f'排在先發 {sl}。'
    elif owner=='waiver': tail=f'在 waiver（{wdate(r["own"])} 清空）。'
    w=week(ret); W0=week(TODAY); cls='lo' if w==W0 else 'mid' if w==W0+1 else 'hi'   # 12/21：本週／下週跟著讀取日
    wd=max(1.2,min(100,(ret-TODAY).days/SPAN*100))
    st=r['st'].lower() if r['st'] in('O','Q','D') else 'o'
    lab=f'{tm(owner)}' if ow else owner
    rtl='<b>本季報銷</b><span class="wk">賽季結束</span>' if ret.year==2027 and ret.month>=6 else f'<b>{f(ret)} 前後</b><span class="wk">第 {w} 週</span>'
    out.append(dict(r=r,owner=owner,ret=ret,w=w,cls=cls,part=PART[part],slot=sl,html=f'<tr data-owner="{owner}"><td class="num">{r["rk"]}</td><th scope="row" class="pn">{html.escape(r["n"])}<em class="st st-{st}">{r["st"]}</em><span class="nba">{r["nba"]} · {lab}</span></th><td class="ij">{PART[part]}</td><td class="rt"><span class="itrk"><i class="{cls}" style="width:{wd:.1f}%"></i></span>{rtl}</td><td class="bs">{"；".join(bs)}。{tail}</td></tr>'))
json.dump([dict(n=o['r']['n'],rk=o['r']['rk'],st=o['r']['st'],owner=o['owner'],ret=f(o['ret']),w=o['w'],slot=o['slot'],part=o['part']) for o in out],open(ROOT+'/data/live_inj.json','w'),ensure_ascii=False,indent=0)
import collections
cnt=collections.Counter(o['owner'] for o in out)
order=[k for k,_ in cnt.most_common()]
btn='<div class="injf" role="group" aria-label="依擁有者篩選"><button type="button" data-f="全部" aria-pressed="true">全部<span class="num">%d</span></button>'%len(out)
for k in order: btn+=f'<button type="button" data-f="{k}" aria-pressed="false">{tm(k) if k in SN else k}<span class="num">{cnt[k]}</span></button>'
btn+='</div>'
summ='<ul class="injsum">'
for k in order:
    lg=[o['r']['n'] for o in out if o['owner']==k and o['cls']=='hi']
    summ+=f'<li data-owner="{k}"><b>{tm(k) if k in SN else k}</b><span class="num">{cnt[k]} 人</span><span>{"長期："+"、".join(html.escape(x) for x in lg) if lg else "沒有長期傷兵"}</span></li>'
summ+='</ul>'
json.dump(dict(tbody='\n'.join(o['html'] for o in out),btn=btn,summ=summ),open(ROOT+'/data/live_inj_html.json','w'),ensure_ascii=False)
for o in out: print(o['r']['rk'],o['r']['n'],o['r']['st'],o['owner'],o['slot'],f(o['ret']),o['w'])
