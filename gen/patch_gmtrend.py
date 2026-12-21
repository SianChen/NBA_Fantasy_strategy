# 最佳 GM 每週走勢區（12/21）：data/live_gmhist.json → 折線圖（名次／總分可切換、點隊名突顯），插在「最佳 GM 排名」後面。可重跑。
import json,os,re,html
ROOT=os.path.join(os.path.dirname(__file__),'..'); P=ROOT+'/index.html'; s=open(P).read()
D=json.load(open(ROOT+'/data/live_gmhist.json')); TX=json.load(open(os.path.dirname(__file__)+'/'+os.environ['WK_TEXT']))
TN={'叫爸爸':1,'功夫':2,'YUMA':3,'OH':4,'CBC':5,'啞唬':6,'唐粉':7,'TWCA':8,'金融':9,'閃身步':10,'波波':11,'瑰骰':12}
def wrap(t): return re.sub('|'.join(sorted(TN,key=len,reverse=True)),lambda m:f'<span class="tm tm{TN[m.group(0)]}">{m.group(0)}</span>',t)
WKS=D['weeks']; N=len(WKS); LAST=WKS[-1]
VW,VH,L,R,T,B=760,400,40,96,14,40
pw,ph=VW-L-R,VH-T-B
def X(i): return L+(pw*i/(N-1) if N>1 else pw/2)
def chart(kind):
    lines=[]; pts=[]; ends=[]; hits=[]
    if kind=='rank':
        Y=lambda v:T+(v-1)*ph/11
        grid=''.join(f'<line class="gl" x1="{L}" x2="{L+pw}" y1="{Y(r):.1f}" y2="{Y(r):.1f}"/><text class="ax" x="{L-8}" y="{Y(r)+4:.1f}" text-anchor="end">{r}</text>' for r in range(1,13))
        key='rank'
    else:
        Y=lambda v:T+(100-v)*ph/100
        grid=''.join(f'<line class="gl" x1="{L}" x2="{L+pw}" y1="{Y(v):.1f}" y2="{Y(v):.1f}"/><text class="ax" x="{L-8}" y="{Y(v)+4:.1f}" text-anchor="end">{v}</text>' for v in range(0,101,20))
        key='tot'
    xl=''.join(f'<text class="ax" x="{X(i):.1f}" y="{VH-B+18}" text-anchor="middle">{w}</text>' for i,w in enumerate(WKS))+f'<text class="ax" x="{L+pw/2:.1f}" y="{VH-6}" text-anchor="middle">週</text>'
    for t,d in D['teams'].items():
        v=d[key]; xy=[(X(i),Y(x)) for i,x in enumerate(v)]
        P_=" ".join(f"{a:.1f},{b:.1f}" for a,b in xy)
        lines.append(f'<polyline class="ln tm{t}" data-t="{t}" points="{P_}"/>')
        hits.append(f'<polyline class="hit" data-t="{t}" points="{P_}"/>')
        for i,(a,b) in enumerate(xy):
            lab=f'{d["n"]} 第 {WKS[i]} 週：第 {d["rank"][i]} 名，{d["tot"][i]:.1f} 分'
            pts.append(f'<circle class="pt tm{t}" data-t="{t}" cx="{a:.1f}" cy="{b:.1f}" r="3"><title>{html.escape(lab)}</title></circle>')
        ends.append([xy[-1][1],t,d['n'],v[-1]])
    ends.sort(); gap=13
    for i in range(1,len(ends)):
        if ends[i][0]-ends[i-1][0]<gap: ends[i][0]=ends[i-1][0]+gap
    over=ends[-1][0]-(T+ph+4)
    if over>0:
        for e in ends: e[0]-=over
        for i in range(len(ends)-2,-1,-1):
            if ends[i+1][0]-ends[i][0]<gap: ends[i][0]=ends[i+1][0]-gap
    el=''.join(f'<text class="el tm{t}" data-t="{t}" x="{L+pw+8}" y="{y+4:.1f}">{html.escape(n)} {(str(v)) if kind=="rank" else f"{v:.0f}"}</text>' for y,t,n,v in ends)
    cap='每週名次，第 1 名在最上面' if kind=='rank' else '每週總分（0–100）'
    return (f'<svg class="gmtsvg" data-k="{kind}" viewBox="0 0 {VW} {VH}" role="img" aria-label="最佳 GM {cap}，第 1–{LAST} 週">'
            f'<g>{grid}{xl}</g><g class="lns">{"".join(lines)}</g><g class="hits">{"".join(hits)}</g><g class="pts">{"".join(pts)}</g><g class="els">{el}</g></svg>')
order=sorted(D['teams'],key=lambda t:D['teams'][t]['rank'][-1])
legend=''.join(f'<button type="button" class="gmtk" data-t="{t}" aria-pressed="false"><span class="tm tm{t}">{html.escape(D["teams"][t]["n"])}</span></button>' for t in order)
hl=''.join(f'    <li>{wrap(x)}</li>\n' for x in TX['gmtrend'])
CSS='''<style id="gmtrend-css">/* 12/21 最佳 GM 每週走勢 */
#gmtrend .gmtbar{display:flex;flex-wrap:wrap;gap:.35rem;margin:.2rem 0 .6rem}
#gmtrend .gmtbar button,#gmtrend .gmtk{all:unset;cursor:pointer;font-size:.85rem;padding:.25rem .75rem;border:1px solid var(--line);border-radius:999px;background:var(--panel)}
#gmtrend .gmtbar button[aria-pressed="true"]{background:var(--ink);color:var(--panel);border-color:var(--ink)}
#gmtrend .gmtk[aria-pressed="true"]{box-shadow:inset 0 0 0 2px var(--ink)}
#gmtrend button:focus-visible{outline:2px solid var(--ink);outline-offset:2px}
#gmtrend .gmtlegend{display:flex;flex-wrap:wrap;gap:.3rem;margin:.5rem 0}
#gmtrend .gmtk{font-size:.78rem;padding:.15rem .55rem}
#gmtrend .gmtwrap{overflow-x:auto}
#gmtrend .gmtsvg{display:block;width:100%;min-width:680px;height:auto}
#gmtrend .gmtsvg[hidden]{display:none}
#gmtrend .gl{stroke:var(--line);stroke-width:1}
#gmtrend .ax{font-size:11px;fill:var(--muted)}
#gmtrend .ln{fill:none;stroke:var(--tmc);stroke-width:2;stroke-linejoin:round;stroke-linecap:round;opacity:.9;transition:opacity .15s}
#gmtrend .pt{fill:var(--tmc);stroke:var(--panel);stroke-width:1}
#gmtrend .el{font-size:11px;fill:var(--tmc);font-weight:600}
#gmtrend.focus .ln,#gmtrend.focus .pt,#gmtrend.focus .el{opacity:.12}
#gmtrend.focus .on{opacity:1}
#gmtrend.focus .ln.on{stroke-width:3.5}
#gmtrend .hit{fill:none;stroke:transparent;stroke-width:14;stroke-linejoin:round;cursor:pointer;pointer-events:stroke}
#gmtrend.hover .ln,#gmtrend.hover .pt,#gmtrend.hover .el{opacity:.25}
#gmtrend.hover .hv{opacity:1}
#gmtrend.hover .ln.hv{stroke-width:4}
#gmtrend.hover .pt.hv{r:4.5}
</style>'''
JS='''<script>
(function(){
  var S=document.getElementById('gmtrend'); if(!S) return;
  S.querySelectorAll('.gmtbar button').forEach(function(b){ b.addEventListener('click',function(){
    S.querySelectorAll('.gmtbar button').forEach(function(x){ x.setAttribute('aria-pressed', x===b?'true':'false'); });
    S.querySelectorAll('.gmtsvg').forEach(function(g){ if(g.getAttribute('data-k')===b.getAttribute('data-k')) g.removeAttribute('hidden'); else g.setAttribute('hidden',''); });   // SVG 元素沒有 .hidden 屬性
  }); });
  var sel={};
  function paint(){
    var any=Object.keys(sel).length>0; S.classList.toggle('focus',any);
    S.querySelectorAll('[data-t]').forEach(function(e){ if(e.classList.contains('gmtk')) e.setAttribute('aria-pressed', sel[e.getAttribute('data-t')]?'true':'false'); else e.classList.toggle('on', !!sel[e.getAttribute('data-t')]); });
  }
  S.querySelectorAll('.gmtk').forEach(function(b){ b.addEventListener('click',function(){ var t=b.getAttribute('data-t'); if(sel[t]) delete sel[t]; else sel[t]=1; paint(); }); });
  var hvT=null;
  function hover(t){ if(t===hvT) return; hvT=t; S.classList.toggle('hover',!!t);
    S.querySelectorAll('.ln[data-t],.pt[data-t],.el[data-t]').forEach(function(e){ e.classList.toggle('hv', !!t && e.getAttribute('data-t')===t); });
    if(t){ S.querySelectorAll('.gmtsvg:not([hidden]) .ln[data-t="'+t+'"]').forEach(function(l){ l.parentNode.appendChild(l); });   // 移到最上層
      if(window.gcTrack) window.gcTrack('gmtrend/hover/'+t,'GM 走勢滑過線條',true); } }
  S.querySelectorAll('.hit,.ln,.pt,.el,.gmtk').forEach(function(e){
    e.addEventListener('mouseenter',function(){ hover(e.getAttribute('data-t')); });
    e.addEventListener('mouseleave',function(){ hover(null); });
  });
  S.querySelectorAll('.ln,.el,.hit').forEach(function(e){ e.style.cursor='pointer'; e.addEventListener('click',function(){ var t=e.getAttribute('data-t'); if(window.gcTrack) window.gcTrack('gmtrend/line/'+t+'/'+(sel[t]?'off':'on'),'GM 走勢點線條'); if(sel[t]) delete sel[t]; else sel[t]=1; paint(); }); });
})();
</script>'''
sec=f'''<section class="sec" id="gmtrend">
  <header>
    <h2>最佳 GM 每週走勢</h2>
    <p class="intro">第 1–{LAST} 週每週結束時重算一次 GM 分數。紀律分項（當時先發格有沒有排傷兵）沒有歷史資料，這裡不算；戰績、實力、陣容、異動照 30:20:20:20 放大成 100 分。所以第 {LAST} 週的數字和上面「最佳 GM 排名」（含紀律、用今天的陣容）會有些不同。滑鼠移到線上會突顯那一隊、其他線變半透明；點隊名或線條可以固定突顯，再點一次取消。</p>
  </header>
  <ul class="highlights">
{hl}  </ul>
  <div class="gmtbar" role="group" aria-label="縱軸"><button type="button" data-k="rank" aria-pressed="true">名次</button><button type="button" data-k="tot" aria-pressed="false">總分</button></div>
  <div class="gmtlegend" role="group" aria-label="突顯隊伍（依第 {LAST} 週名次）">{legend}</div>
  <div class="gmtwrap">{chart("rank")}{chart("tot").replace('<svg class="gmtsvg"','<svg hidden class="gmtsvg"',1)}</div>
  <p class="note">每項都在 12 隊間換成 0–100（聯盟最佳 100、最差 0）：戰績＝第 1 週到當週的類別勝率；實力＝每週對全聯盟平均勝類；陣容＝當週最後一天的名單（用目前名單和交易紀錄倒推），每人取當天往前 14 天至少 4 場的每場價值，前 13 人加總；異動＝季初到當週最後一天的異動淨效益（和「異動評比」整季同一套算法）。</p>
{JS}
</section>
'''
s=re.sub(r'<section class="sec" id="gmtrend">.*?</section>\n','',s,flags=re.S)
a=s.find('<section class="sec" id="gm">'); nx=min(k for k in (s.find('<section class="sec',a+10),s.find('<div class="histdiv"',a+10)) if k>0)
b=s.rfind('</section>',a,nx)+len('</section>')
s=s[:b]+'\n\n'+sec+s[b:]
s=re.sub(r'<style id="gmtrend-css">.*?</style>\n?','',s,flags=re.S)   # 每次換成最新版樣式
s=s.replace('</head>',CSS+'\n</head>',1)
# 目錄
if '<a href="#gmtrend">' not in s:
    s,n=re.subn(r'(<a href="#gm">[^<]*</a>)',r'\1<a href="#gmtrend">GM 走勢</a>',s); assert n>=1
open(P,'w').write(s); print('ok gmtrend',LAST)
