# 驗證程式自我測試：故意把頁面改錯，確認 verify.py 每一種都抓得到
import re,subprocess,sys,os,tempfile
ROOT=os.path.join(os.path.dirname(__file__),'..'); S=open(ROOT+'/index.html').read()
def card_pw(s): return re.sub(r'(<article class="w3">.*?<b class="num w3big">)(\d+)',lambda m:m.group(1)+str((int(m.group(2))+20)%100),s,count=1,flags=re.S)
def dup_title(s):
    t=re.findall(r'<span class="mvsty">(.*?)</span>',s); return s.replace(f'<span class="mvsty">{t[1]}</span>',f'<span class="mvsty">{t[0]}</span>',1)
def auto_title(s): return re.sub(r'<span class="mvsty">.*?</span>','<span class="mvsty">送走 Poole 送對</span>',s,count=1)
def hl_pct(s): return re.sub(r'（(<span class="tm tm\d+">[^<]+</span>) (\d+(?:\.\d+)?)%）',lambda m:f'（{m.group(1)} {(float(m.group(2))+30)%100:.1f}%）',s,count=1)   # 12/21：也要能改有小數的勝率
def bc_dup(s): return re.sub(r'(<aside class="bcast".*?<p>)',lambda m:m.group(1)+'<span class="tm tm6">啞唬</span>',s,count=1,flags=re.S)
def stamp(s): return s.replace('從聯盟頁讀取','從聯盟頁讀取',1).replace(os.environ['READ_AT'],'2026/01/01 00:00',1)
def power(s): return re.sub(r'(<div class="pow2".*?<b class="num">)([\d.]+)',lambda m:m.group(1)+'9.99',s,count=1,flags=re.S)
def stale_D(s): return s.replace('const D={"t":{"1":{"n":"叫爸爸","sa":[','const D={"t":{"1":{"n":"叫爸爸","sa":[1',1)
OLD=subprocess.run(['git','-C',ROOT,'show',os.environ.get('VERIFY_PREV','HEAD')+':index.html'],capture_output=True,text=True).stdout
def reuse_hl(s):  # 把上一版的戰況重點原封不動搬回來
    o=re.search(r'id="week5".*?(<ul class="highlights">.*?</ul>)',OLD,re.S).group(1)
    return re.sub(r'(id="week5".*?)<ul class="highlights">.*?</ul>',lambda m:m.group(1)+o,s,count=1,flags=re.S)
def banned(s): return re.sub(r'(<aside class="bcast".*?<p>)',lambda m:m.group(1)+'靠北',s,count=1,flags=re.S)
def poole0(s): return re.sub(r'("Jordan Poole":\{.*?"L7":)\[[^\]]*?\[[^\]]*\][^\]]*\]',r'\1[0,null,null]',s,count=1)
fail=0
def inj_past(s): return re.sub(r'(<span class="wk">第 )\d+( 週)',r'\g<1>-3\2',s,count=1)
def title_date(s): return re.sub(r'<title>\d{4}/\d\d/\d\d','<title>2026/01/01',s,count=1)
def gm_rank(s): return s.replace('實力 61 分排第 3','實力 61 分排第 5',1) if '實力 61 分排第 3' in s else re.sub(r'(<span class="gmx">)',r'\1戰績 0 排第 1。',s,count=1)
def today_stale(s): return re.sub(r'(id="today".*?<tbody>)\s*<tr>.*?</tr>',r'\1',s,count=1,flags=re.S)
def text_unapplied(s): return re.sub(r'(<p class="lede">).*?(</p>)',r'\1舊的導言\2',s,count=1,flags=re.S)
def adv_week(s): return re.sub(r'上方灰字是第 (\d+) 週對戰',lambda m:f'上方灰字是第 {int(m[1])-1} 週對戰',s,count=1)   # 12/28：換週後寫死的週數測不到
def no_meme(s): return re.sub(r'(<aside class="bcast".*?<p>).*?(</p>)',r'\1啞唬勝率 63.6%。\2',s,count=1,flags=re.S)
def hist_stale(s): return re.sub(r'(<span class="rngv on" data-rng="all">第 1–)(\d+) 週',lambda m:f'{m[1]}{int(m[2])-1} 週',s)
def pre_rank(s):   # 開打前把第一張對戰卡的「—」改成名次；開打後卡片沒有「—」（12/29：頁面 JS 裡也有這串字，只能看卡片本身），改測卡片勝率
    a=s.index('<table class="w3s">'); b=s.index('</table>',a); c=s[a:b]; o='<small class="num">—</small>'
    return s[:a]+c.replace(o,'<small class="num rk1">第 1</small>',1)+s[b:] if o in c else card_pw(s)
def hc_wrong(s):   # 12/26：近期最熱表的得分和球員卡不同
    i=s.index('最熱</h3>'); j=s.index('</tr>',s.index('<tbody>',i)); r=s[i:j]; k=r.rfind('<td class="num">'); return s[:i]+r[:k]+'<td class="num">99.9</td>'+s[j:]
def hc_blank(s):   # 12/26：最冷表缺分鐘
    i=s.index('最冷</h3>'); return s[:i]+re.sub(r'<td class="num">\d+:\d\d</td>','<td class="num">—</td>',s[i:],count=1)
def top10_back(s): return s.replace('<h3>近 7 天最熱</h3>','<h3>近 7 天表現最好的 10 位</h3><h3>近 7 天最熱</h3>',1)
def l7_nobar(s): return s.replace('<div class="rrbar" data-gc="l7" role="group" aria-label="近期表現統計期間">','<div class="xx" role="group">',1)
def gmt_drop(s): return re.sub(r'<polyline class="ln tm3"[^>]*/>','',s,count=1)
def gc_drop(s): return s.replace("ev('gmtrend/axis/'","ev('xx/'",1)
def gmt_css(s): return s.replace('#gmtrend .hit{fill:none','#gmtrend .hit{',1)
def healthy13(s): return s.replace('>前 13 人每場價值<','>健康前 13 人每場價值<',1)
def no_note(s): return s.replace('今天排的先發名單推到整週','各隊先發',1)
def fa_out(s):   # 12/27：改成從球員卡資料挑一個現在標 O 的自由球員（寫死的 Gillespie 傷癒後就測不到）
    import json
    D=json.loads(re.search(r'<script[^>]*id="pldata"[^>]*>(.*?)</script>',s,re.S).group(1))['D']; n=next(k for k,d in D.items() if d.get('fa') and d['st']=='O')
    return re.sub(r'(id="advice".*?<th scope="row" class="pn">)[^<]+',lambda m:m.group(1)+n,s,count=1,flags=re.S)
def drop_top(s): return re.sub(r'(<em class="atype a-drop">可放</em><span>)',r'\1Shai Gilgeous-Alexander、',s,count=1)
def log_drop(s): return re.sub(r'"g14":\[\[(?:[^\[\]]*,){14}[^\[\]]*\],','"g14":[',s,count=1)
def card_miss(s): n=re.search(r'id="today".*?<th scope="row" class="pn">([^<]+)<span[^>]*>[^<]*</span></th><td class="avail">',s,re.S); n=n[1] if n else re.search(r'id="today".*?<th scope="row" class="pn">([^<]+)<span',s,re.S)[1]; return s.replace(f'"{n}":{{"t":',f'"{n} X":{{"t":',1)   # 12/29：今日前 10 沒有卡
def raw_waiver(s): return re.sub(r'"o":"waiver（[\d/]+ 清空）"','"o":"waiver（W (Jan 2) 清空）"',s,count=1)   # 12/30
def grade_z(s): return re.sub(r'<span class="grade g-Z" title="([^"]*)">Z</span>',r'<span class="grade g-F" title="\1">F</span>',s,count=1) if 'class="grade g-Z"' in s else s.replace('.grade.g-Z { background: #000;','.grade.g-Z { background: #fff;',1)   # 12/30
CASES=[(card_pw,2),(pre_rank,2),(dup_title,6),(auto_title,6),(hl_pct,3),(bc_dup,4),(stamp,8),(power,5),(stale_D,1),(reuse_hl,13),(banned,14),(poole0,15),(inj_past,16),(title_date,17),(gm_rank,18),(today_stale,19),(text_unapplied,20),(adv_week,21),(no_meme,22),(hist_stale,23),(l7_nobar,24),(hc_wrong,24),(hc_blank,24),(top10_back,24),(gmt_drop,25),(gc_drop,26),(gmt_css,25),(healthy13,29),(no_note,30),(fa_out,32),(drop_top,36),(log_drop,39),(card_miss,40),(raw_waiver,41),(grade_z,42)]
for f,want in CASES:
    m=f(S); assert m!=S,f.__name__
    p=tempfile.mktemp(suffix='_selftest.html'); open(p,'w').write(m)
    r=subprocess.run([sys.executable,os.path.dirname(__file__)+'/verify.py',p],capture_output=True,text=True)
    ok=r.returncode!=0 and f'[{want}]' in r.stdout; fail+=not ok; os.remove(p)
    print(('抓到' if ok else '沒抓到！'),f.__name__,'|',next((l for l in r.stdout.splitlines() if l.startswith(f'[{want}]')),r.stdout.strip()[:90])[:100])
sys.exit(1 if fail else 0)
