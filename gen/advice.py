# 給各隊的建議（12/17 重建）：可撿名單表、每隊 該補／可撿／可放
import json,os,re,sys,html
sys.path.insert(0,os.path.dirname(__file__)); from mvlog import val,zs,FAOUT; from model import probs
ROOT=os.path.join(os.path.dirname(__file__),'..'); P=ROOT+'/index.html'; S=open(P).read()
SN={1:'叫爸爸',2:'功夫',3:'YUMA',4:'OH',5:'CBC',6:'啞唬',7:'唐粉',8:'TWCA',9:'金融',10:'閃身步',11:'波波',12:'瑰骰'}
CS=['FG%','FT%','三分','得分','籃板','助攻','抄截','阻攻','失誤']
import wkstand; STAND=wkstand.stand()   # 季初至今戰績名次（12/21 起由 data/weeks.txt 算）
PD=json.loads(re.search(r'<script[^>]*id="pldata"[^>]*>(.*?)</script>',S,re.S).group(1))['D']
R=json.load(open(ROOT+'/data/live_roster.json')); CR={next(k for k,v in SN.items() if v==r[0]):r[5] for r in R['w2']['rows']}
LD=json.load(open(ROOT+'/data/live_D.json'))
a=S.find('id="advice"'); b=S.find('<section class="sec" id="roster"'); SEC=S[a:b]
FULLN={int(t):n for t,n in re.findall(r'<h3><span class="tm tm(\d+)">([^<]+)</span></h3>',SEC)}
def sg(v): return f'{v:+.1f}'.replace('-','−')
def tmh(t,full=False): return f'<span class="tm tm{t}">{FULLN[t] if full else SN[t]}</span>'
def fg(m,a): return (f'{m/a:.3f}'.lstrip('0') if m<a else f'{m/a:.3f}') if a else '—'
# 可撿：近 7 天 ≥2、近 14 天 ≥4、不含 O、OFS 等傷停（FAOUT）
FA=[(n,d) for n,d in PD.items() if d.get('fa') and d['st'] not in FAOUT and d['L7'][0]>=2 and d['L14'][0]>=4 and d['L14'][1]]
FA.sort(key=lambda x:-x[1]['L14'][2])
Z={n:zs(d['L14'][1]) for n,d in FA}
need={t:sorted(range(9),key=lambda k:-CR[t][k])[:3] for t in SN}
def strong(n): return sorted(range(8),key=lambda k:-Z[n][k])[:2]
def fit(n):
    st=set(strong(n)); out=[t for t in sorted(SN,key=lambda t:STAND[t]) if st & set(need[t])]
    return sorted(out,key=lambda t:-len(st&set(need[t])))[:3]
rows=''
for n,d in FA[:8]:
    s=d['L14'][1]; o=d['o']
    rows+=(f'<tr><th scope="row" class="pn">{html.escape(n)}<span class="nba">{d["t"]} · {d["ps"]}</span></th><td>{o}</td><td class="num">{sg(d["S"][2])}</td><td class="num">{sg(d["L7"][2])}<small class="gp">{d["L7"][0]} 場</small></td><td class="num">{sg(d["L14"][2])}<small class="gp">{d["L14"][0]} 場</small></td><td class="num">{d["S"][0]}</td>'
           f'<td class="num fgc">{fg(s[0],s[1])}<small>{s[0]:.1f}/{s[1]:.1f}</small></td><td class="num fgc">{fg(s[2],s[3])}<small>{s[2]:.1f}/{s[3]:.1f}</small></td>'+''.join(f'<td class="num">{s[k]:.1f}</td>' for k in range(4,11))+
           f'<td>{"、".join(CS[k] for k in strong(n))}</td><td class="fit">{"、".join(tmh(t) for t in fit(n))}</td></tr>')
cards=''; INFO={}
for t in sorted(SN,key=lambda t:STAND[t]):
    x=LD['t'][str(t)]; o=x['op']; y=LD['t'][str(o)]; r=probs(x,y,LD); pw=r['pw']
    sc=f"{r['w']}-{r['l']}"+(f"-{r['t']}" if r['t'] else '')
    tag='占上風' if pw>.65 else '處於下風' if pw<.35 else '勢均力敵'
    nd=need[t]
    best=max(FA,key=lambda f:sum(min(Z[f[0]][k],0) if k==8 else Z[f[0]][k] for k in nd))
    bz=Z[best[0]]; pos=[k for k in nd if bz[k]>=0.05 and k!=8]; neg=[k for k in nd if bz[k]<0.05 and k!=8]
    mine=[(n,d) for n,d in PD.items() if d.get('oc')==t and d['sl'] not in('IL','IL+') and d['L14'][1] and d['L14'][0]>=4 and not (isinstance(d['rk'],int) and 0<d['rk']<=100)]   # 12/23 使用者同意：本季 Yahoo 排名前 100 不列入可放（和撿人模擬一致）
    mine.sort(key=lambda x:x[1]['L14'][2])
    INFO[SN[t]]=dict(pw=round(pw*100,1),sc=sc,need=[(CS[k],CR[t][k]) for k in nd],ps=[round(p*100) for p in r['ps']],pick=best[0],pz=[(CS[k],round(bz[k],1)) for k in nd],drop=[(n,round(d['L14'][2],1),round(d['S'][2],1) if d['S'][2] is not None else None) for n,d in mine[:3]],rem=(x['rem'],y['rem']),op=SN[o])
    INFO[SN[t]]['hdr']=f'<article class="adv">\n  <header><span class="crk num">{STAND[t]}</span><h3>{tmh(t,True)}</h3><span class="tag">{tag}</span></header>\n  <p class="advm num">第 {os.environ['WEEK']} 週對 {tmh(o)} · 目前 {sc} · 已賽 {x["pl"]}/{x["tot"]} 對 {y["pl"]}/{y["tot"]} 場 · 預估勝率 {round(pw*100)}%</p>\n'
json.dump(dict(rows=rows,info=INFO,fa=[(n,round(d['L14'][2],1),d['o']) for n,d in FA[:10]],fa_all=[(n,round(d['L14'][2],1),d['o'],d['L14'][0],d['L7'][0],round(d['L7'][2],1)) for n,d in FA]),open(ROOT+'/data/live_advice.json','w'),ensure_ascii=False,indent=0)
for k,v in INFO.items(): print(k,{kk:vv for kk,vv in v.items() if kk!='hdr'})
print([ (n,round(d['L14'][2],1),d['o']) for n,d in FA[:10]])
