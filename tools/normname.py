# 名字統一（12/27 事故 26）：Yahoo 會依欄寬把長名字縮寫，掛上 O 之後「Shai Gilgeous-Alexander」變「S. Gilgeous-Alexander」，同一人變兩人。
# 以逐日出賽紀錄（data/gamelog）裡最常見的寫法為準。python3 tools/normname.py data/raw/<RAW>
import glob,os,re,sys,collections
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
def canon():
    c=collections.Counter(l.split('|')[0] for f in glob.glob(R+'/data/gamelog/*.txt') for l in open(f) if '|' in l)
    k=collections.defaultdict(collections.Counter)
    for n,v in c.items():
        if ' ' in n: k[(n[0],n.split(' ',1)[1])][n]+=v
    return c,k
C,K=canon()
ALIAS={'Bobby Portis Jr.':'Bobby Portis','Christian Anderson':'Christian Anderson Jr.'}   # 1/1：同 gen/mvlog.py NAMEFIX，Yahoo 兩種寫法換來換去，球員卡會對不到本季數據
def fix(n):
    if n in ALIAS: return ALIAS[n]
    if ' ' not in n or n in C and not re.match(r'[A-Z]\. ',n): 
        # 全名：只有在紀錄裡只出現縮寫時才換成縮寫
        return n
    key=(n[0],n.split(' ',1)[1]); cand=K.get(key)
    if not cand: return n
    if re.match(r'[A-Z]\. ',n): return cand.most_common(1)[0][0] if len(cand)<=2 else n
    ab=f'{n[0]}. {key[1]}'
    return ab if set(cand)=={ab} else n
if __name__=='__main__':
    d=sys.argv[1]
    for f in ['r23_rost.txt','dayraw.txt','fa.txt','fa_per.txt','fa_l30.txt','per.txt','pown.txt','rkraw.txt','rkraw2.txt','pids_new.txt']:
        o=[];n=0
        for l in open(f'{d}/{f}').read().split('\n'):
            p=l.split('|')
            for i in range(min(3,len(p))):
                q=fix(p[i])
                if q!=p[i]: print(f,p[i],'→',q); p[i]=q; n+=1
            o.append('|'.join(p))
        if n: open(f'{d}/{f}','w').write('\n'.join(o))
