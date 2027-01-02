# 傷兵來源自動合成（12/22，取代手打）：cbs_inj.txt＋espn_inj.txt（tools/inj_export.js 在 Chrome 即時讀取）＋inj_off.tsv（官方報告補充，選用）→ inj_src.tsv
# 第 8 欄＝讀取日當天比賽的狀態：先看 inj_off.tsv，沒有就從 ESPN 說明裡的「<星期>'s game」判斷（球隊當天有賽程才算）。
import os,re,datetime as dt
ROOT=os.path.join(os.path.dirname(__file__),'..'); R=ROOT+'/data/raw/'+os.environ['RAW']+'/'
TODAY=dt.date.fromisoformat(os.environ['INJ_TODAY']); WD=TODAY.strftime('%A'); MON='Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()
AL={'PJ Washington':'P.J. Washington','Jabari Smith':'Jabari Smith Jr.','Jimmy Butler':'Jimmy Butler III','Nicolas Claxton':'Nic Claxton','Gregory Jackson':'GG Jackson','Dom Barlow':'Dominick Barlow'}
def md(s):
    m=re.search(r'([A-Z][a-z]{2}) (\d+)',s); return f'{MON.index(m.group(1))+1}/{m.group(2)}' if m else '-'   # 1/2：ESPN 有人沒寫說明
def rd(fn):
    L=open(R+fn).read().splitlines(); return L[0],[x.split('|') for x in L[1:] if x.count('|')>=4]
ch,C=rd('cbs_inj.txt'); eh,E=rd('espn_inj.txt')
stamp=lambda h:dt.datetime.fromisoformat(h.split()[-1].replace('Z','+00:00'))
CBS={}
for n,pos,up,part,st in C:
    st2='OUT:10/1' if 'season' in st else 'OUT:'+md(st) if 'at least' in st else 'GTD'
    CBS[AL.get(n,n)]=(md(up),part.lower(),st2)
ESPN={x[0]:(md(x[4]),md(x[2]),'DTD' if x[3]=='Day-To-Day' else x[3],x[4]) for x in E}
# 12/23 事故 22：CBS／ESPN 不寫重音（Diabate），Yahoo 寫（Diabaté），對不到就變成「未說明」。用去重音的名字補對照
import unicodedata as _u
_na=lambda s:''.join(c for c in _u.normalize('NFD',s) if not _u.combining(c))
class _D(dict):
    def get(self,k,d=None): return dict.get(self,k) or self._x.get(_na(k),d)
def _wrap(d): r=_D(d); r._x={_na(k):v for k,v in d.items()}; return r
CBS=_wrap(CBS); ESPN=_wrap(ESPN)
OFF={}
if os.path.exists(R+'inj_off.tsv'):
    for l in open(R+'inj_off.tsv'):
        if l.strip() and not l.startswith('#'): a=l.rstrip('\n').split('\t'); OFF[a[0]]=a[1]
rows=[]
for f in ('rkraw2.txt','rkraw.txt'):
    for l in open(R+f):
        p=l.rstrip('\n').split('|')
        if p[0]=='S_AS_2026' and p[3]: rows.append((int(p[6]),p[1]))
rows=sorted(rows)[:40]; assert len(rows)==40
a,b=stamp(ch),stamp(eh)
out=[f'# CBS（stored {a.month}/{a.day} {a:%H:%M} UTC，即時頁面）＋ESPN（stored {b.month}/{b.day} {b:%H:%M} UTC，即時頁面）＋{TODAY.month}/{TODAY.day} 比賽傷病報告（第 8 欄）']
for _,n in rows:
    c=CBS.get(n,('-','-','-')); e=ESPN.get(n,('-','-','-',''))
    part=c[1]
    if part=='-':
        m=re.search(r'\((\w+)',e[3]); part=m.group(1).lower() if m else '-'
    if part=='not injury related': part='-'
    if part=='-' and 'trade pending' in e[3]: part='trade'   # 12/30 Anthony Davis
    off=OFF.get(n)
    if not off:
        off='-'
        if re.search(rf"\b{WD}'s (game|matchup|contest|meeting)",e[3]) and e[0] in (f'{TODAY.month}/{TODAY.day}',f'{(TODAY-dt.timedelta(days=1)).month}/{(TODAY-dt.timedelta(days=1)).day}'):
            off='Q' if 'questionable' in e[3] else 'D' if 'doubtful' in e[3] else 'P' if 'probable' in e[3] else 'Out' if re.search(r"ruled out|out for|won't play|inactive",e[3]) else '-'
    out.append('\t'.join([n,c[0],part,c[2],e[0],e[1],e[2],off]))
open(R+'inj_src.tsv','w').write('\n'.join(out)+'\n'); print('\n'.join(out))
