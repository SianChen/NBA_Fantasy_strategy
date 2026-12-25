# dayraw.txt → data/gamelog/<美國日期>.txt。python3 tools/day2log.py <RAW> <YYYY-MM-DD>
import sys,os
R=os.path.join(os.path.dirname(__file__),'..'); o=[]; T=[]
for l in open(f'{R}/data/raw/{sys.argv[1]}/dayraw.txt'):
    p=l.rstrip('\n').split('|')
    if len(p)<6: continue
    T.append(p[0]+'|'+p[1].split()[0]); s=p[5].split(); assert len(s)==11,l
    o.append('|'.join([p[0],p[4],f'{s[0]}/{s[1]}',f'{s[2]}/{s[3]}']+s[4:]))
open(f'{R}/data/gamelog/{sys.argv[2]}.txt','w').write('\n'.join(o)+'\n'); print(len(o))
os.makedirs(R+'/data/gamelog_team',exist_ok=True); open(f'{R}/data/gamelog_team/{sys.argv[2]}.txt','w').write('\n'.join(T)+'\n')   # 12/25：球員卡逐場要用當天所屬球隊查對手
