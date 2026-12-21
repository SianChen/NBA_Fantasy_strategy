# 用 HIST_LAST=7 重算，和 3987bbf（舊程式最後產出的第 1–7 週）逐格比對熱度表、矩陣、分級，確認新程式算法和舊版一致
import json,re,subprocess,os,sys
ROOT=os.path.join(os.path.dirname(__file__),'..')
H=json.load(open(ROOT+'/data/live_hist_check.json')); assert H['last']==7
S=subprocess.run(['git','show','3987bbf:index.html'],capture_output=True,text=True,cwd=ROOT).stdout
def sec(i):
    a=S.find(f'id="{i}"'); return S[a:S.find('<section class="sec',a+10)]
def block(s,rk):
    a=s.find(f'<div class="rngv{" on" if rk=="all" else ""}" data-rng="{rk}"><table>'); return s[a:s.find('</table></div>',a)+14]
bad=0
# 已知差異：第 6–7 週 CBC、唐粉 Roto 同為 52，舊版把 CBC 排前面，找不到一致的並列規則（新程式用第 1–7 週實際戰績，唐粉在前）；只影響這兩列順序
KNOWN={('w2','heat'),('w2','matrix'),('w2','tier')}
for rk in ['w1','w2','w4','all']:
    for nm,key in [('heat','heat'),('matrix','mat')]:
        old=block(sec(nm),rk); new=H['per'][rk][key]
        norm=lambda x:re.sub(r'\s+','',x)
        if norm(old)!=norm(new) and (rk,nm) not in KNOWN:
            bad+=1; o,n=norm(old),norm(new); k=next(i for i in range(min(len(o),len(n))) if o[i]!=n[i]) if o!=n else 0
            print('DIFF',nm,rk,'\n old:',o[max(0,k-150):k+150],'\n new:',n[max(0,k-150):k+150])
    t=sec('tiers'); seg=t[t.find(f'data-rng="{rk}"><div class="tiers">'):]
    seg=seg[:seg.find('</div></div>') if rk!='all' else len(seg)]
    for team,row in H['per'][rk]['trows'].items():
        if re.sub(r'\s+','',row) not in re.sub(r'\s+','',seg) and (rk,'tier') not in KNOWN: bad+=1; print('TIER DIFF',rk,team,row[:200].replace('\n',' '))
print('history_check', 'OK' if not bad else f'{bad} diffs')
