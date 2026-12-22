# dayraw.txt → data/gamelog/<美國日期>.txt。python3 tools/day2log.py <RAW> <YYYY-MM-DD>
import sys,os
R=os.path.join(os.path.dirname(__file__),'..'); o=[]
for l in open(f'{R}/data/raw/{sys.argv[1]}/dayraw.txt'):
    p=l.rstrip('\n').split('|')
    if len(p)<6: continue
    s=p[5].split(); assert len(s)==11,l
    o.append('|'.join([p[0],p[4],f'{s[0]}/{s[1]}',f'{s[2]}/{s[3]}']+s[4:]))
open(f'{R}/data/gamelog/{sys.argv[2]}.txt','w').write('\n'.join(o)+'\n'); print(len(o))
