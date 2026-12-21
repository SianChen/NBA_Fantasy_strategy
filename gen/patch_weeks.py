# 換週後的頁面結構（12/21 第 8 → 第 9 週時寫）：週標題、頁首期間、目錄、第 LAST 週回顧、實際戰績與運氣、
# 歷史分析說明、還沒重建的區塊標註、計算方式。可重跑（每次依 WEEK 改寫成本週）。
import json,os,re,html
ROOT=os.path.join(os.path.dirname(__file__),'..'); P=ROOT+'/index.html'; s=open(P).read()
WEEK=int(os.environ['WEEK'])
WK=json.load(open(ROOT+'/data/live_weeks.json')); LAST=WK['LAST']; assert LAST==WEEK-1
TX=json.load(open(os.path.dirname(__file__)+'/'+os.environ['WK_TEXT']))
WB={1:('10/20','10/25'),2:('10/26','11/1'),3:('11/2','11/8'),4:('11/9','11/15'),5:('11/16','11/22'),6:('11/23','11/29'),7:('11/30','12/13'),8:('12/14','12/20'),9:('12/21','12/27'),10:('12/28','1/3')}
TN={'叫爸爸':1,'功夫':2,'YUMA':3,'OH':4,'CBC':5,'啞唬':6,'唐粉':7,'TWCA':8,'金融':9,'閃身步':10,'波波':11,'瑰骰':12}
def wrap(t): return re.sub('|'.join(sorted(TN,key=len,reverse=True)),lambda m:f'<span class="tm tm{TN[m.group(0)]}">{m.group(0)}</span>',t)
def sub1(pat,rep,flags=0):
    global s
    s,n=re.subn(pat,rep,s,count=1,flags=flags); assert n==1,pat
WS,WE=WB[WEEK]; LS,LE=WB[LAST]
sub1(r'第 \d+ 週結算 · 第 \d+ 週即時戰況',f'第 {LAST} 週結算 · 第 {WEEK} 週即時戰況')
sub1(r'戰績、第 1–\d+ 週對戰、12 隊陣容',f'戰績、第 1–{LAST} 週對戰、12 隊陣容')
sub1(r'(期間　<b class="num">)第 1–\d+ 週（10/20–[\d/]+）',rf'\g<1>第 1–{LAST} 週（10/20–{LE}）')
sub1(r'<a href="#week5">第 \d+ 週戰況</a>',f'<a href="#week5">第 {WEEK} 週戰況</a>')
sub1(r'<a href="#week4">第 \d+ 週回顧</a>',f'<a href="#week4">第 {LAST} 週回顧</a>')
sub1(r'(<section class="sec" id="week5">\s*<header>\s*<h2>)第 \d+ 週即時戰況（[\d/]+–[\d/]+）',rf'\g<1>第 {WEEK} 週即時戰況（{WS}–{WE}）')
# 第 LAST 週回顧
a=s.find('<section class="sec" id="week4">'); b=s.find('</section>',s.find('<section class="power">',a)); b=s.find('</section>',b+10)+len('</section>')
hl=''.join(f'    <li>{wrap(x)}</li>\n' for x in TX['review'])
rev=f'''<section class="sec" id="week4">
  <header>
    <h2>第 {LAST} 週戰況回顧</h2>
    <p class="intro">{LS}–{LE} 六組對戰的九類結果。上方數字是左隊、下方是右隊，藍線標示左隊贏、紅線標示右隊贏，虛線框是差距很小的類別（命中率差不到 .010、累計差不到 4%）。「對全聯盟」是該週數據和其他 11 隊各比一次平均贏幾類。加入與釋出的評分見上方「異動評比」。</p>
  </header>
  <ul class="highlights">
{hl}  </ul>
{WK["review_body"]}
</section>'''
s=s[:a]+rev+s[b:]
# 實際戰績與運氣
a=s.find('<section class="sec" id="standings">'); b=s.find('</section>',a)+len('</section>')
s=s[:a]+WK['standings_html']+s[b:]
# 歷史分析說明
sub1(r'(<div class="histdiv" id="history"><h2>歷史分析</h2><p>).*?(</p>)',lambda m:m.group(1)+TX['history']+m.group(2),re.S)
# 還沒重建的區塊：標註停在第 1–7 週
NOTE=f'<p class="stale">這一區還停在第 1–7 週（10/20–12/13）：產生它的舊程式 12/17 遺失，第 {LAST} 週之後待重建。戰績、運氣與第 {LAST} 週請看上面的「實際戰績與運氣」與「第 {LAST} 週戰況回顧」。</p>'
for sid in ['notes','teams','tiers','heat','matrix']:
    i=s.find(f'id="{sid}"'); j=s.find('</header>',i)+len('</header>')
    seg=s[j:j+600]
    if seg.lstrip().startswith('<p class="stale">'):
        k=s.find('</p>',j)+4; s=s[:j]+'\n  '+NOTE+s[k:]
    else: s=s[:j]+'\n  '+NOTE+s[j:]
for sid in ['tiers','heat','matrix']:
    s=re.sub(rf'(id="{sid}"><details><summary><span class="sum-t">[^<]+</span><span class="sum-h">)[^<]*(</span>)',r'\g<1>停在第 7 週 · 點開\2',s,count=1)
# 計算方式
m=TX['method']
sub1(r'(<li><b>數據</b>：).*?(</li>)',lambda x:x.group(1)+wrap(m['data'])+x.group(2),re.S)
sub1(r'(<li><b>運氣</b>：).*?(</li>)',lambda x:x.group(1)+m['luck']+x.group(2),re.S)
sub1(r'<li><b>第 \d+ 週勝率</b>：(.*?)</li>',lambda x:f'<li><b>第 {WEEK} 週勝率</b>：'+m['win']+'</li>',re.S)
# 12/21：給各隊的建議說明「上方灰字是第 N 週對戰…」跟著換週
s,_n=re.subn(r'上方灰字是第 \d+ 週對戰',f'上方灰字是第 {WEEK} 週對戰',s); assert _n==1
open(P,'w').write(s); print('ok weeks',LAST,WEEK)
