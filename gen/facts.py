# 第一段跑完後產生事實清單 gen/facts_<tag>.md，寫文字（LLM 步驟）只看這份和資料檔，不看上一版文字
import json,os,sys,subprocess
sys.path.insert(0,os.path.dirname(__file__)); from model import probs
ROOT=os.path.join(os.path.dirname(__file__),'..')
SN={1:'叫爸爸',2:'功夫',3:'YUMA',4:'OH',5:'CBC',6:'啞唬',7:'唐粉',8:'TWCA',9:'金融',10:'閃身步',11:'波波',12:'瑰骰'}
D=json.load(open(ROOT+'/data/live_D.json')); prev=os.environ['GM_PREV']
P=json.loads(subprocess.run(['git','-C',ROOT,'show',prev+':data/live_D.json'],capture_output=True,text=True).stdout)
L=[f"# 事實清單（讀取 {os.environ['READ_AT']}，前一版 {prev}）",'','## 對戰（左隊視角；類別：FG% FT% 3PM PTS REB AST STL BLK TO）']
seen=set()
for t in sorted(int(k) for k in D['t']):
    o=D['t'][str(t)]['op']
    if t in seen: continue
    seen|={t,o}; a,b=D['t'][str(t)],D['t'][str(o)]; r=probs(a,b,D); r0=probs(P['t'][str(t)],P['t'][str(o)],P)
    sw=round((r['pw']-r0['pw'])*100,1)
    L.append(f"- {SN[t]} 對 {SN[o]}：{r['w']}-{r['l']}-{r['t']}，勝率 {r0['pw']*100:.1f}% → {r['pw']*100:.1f}%（{sw:+}{'，≥30 要回 Yahoo 確認' if abs(sw)>=30 else ''}），剩 {a['rem']} 對 {b['rem']}（前一版 {P['t'][str(t)]['rem']} 對 {P['t'][str(o)]['rem']}），類別機率 {[round(p*100) for p in r['ps']]}（前一版 {[round(p*100) for p in r0['ps']]}）")
    _pt,_po=P['t'][str(t)]['tot'],P['t'][str(o)]['tot']; _sh=(a['tot']-_pt)-(b['tot']-_po)
    if abs(_sh)>=5: L.append(f"  - ⚠ 本週總場次變動：{SN[t]} {_pt}→{a['tot']}、{SN[o]} {_po}→{b['tot']}，勝率差異要先扣掉場次影響再解釋（12/22 事故 16）")
pw=json.load(open(ROOT+'/data/live_power.json')) if os.path.exists(ROOT+'/data/live_power.json') else None
if pw:
    for k,n in [('cur','目前累計'),('prj','預估終值')]:
        L.append(f"- 實力排行（{n}）："+'、'.join(f"{SN[int(t)]} {v:.2f}" for t,v in sorted(pw[k].items(),key=lambda x:-x[1])))
M=json.load(open(ROOT+'/data/live_moves.json'))
for rk in ['w1','w2','w4','all']:
    L+=['',f'## 異動 {rk}']
    for w in M[rk]:
        rows='；'.join(f"{r[0]} {'加' if r[1]=='add' else '放'} {r[2]} {r[4] if r[4] is not None else '—'}×{r[5]}（{r[7]}）" for r in w['rows'][:12])
        L.append(f"- {SN[w['t']]} 淨效益 {w['net']:+}，+{w['na']}/−{w['nd']}：{rows}")
for f,h in [('live_advice.json','建議'),('live_gm.json','最佳 GM'),('live_inj.json','傷兵')]:
    if os.path.exists(ROOT+'/data/'+f): L+=['',f'## {h}（data/{f}）','見資料檔']
out=ROOT+f"/gen/facts_{os.environ['RAW']}.md"; open(out,'w').write('\n'.join(L)+'\n'); print(out)
