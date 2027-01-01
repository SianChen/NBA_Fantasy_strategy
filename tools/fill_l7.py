# 1/1 事故 33：Yahoo 剛換日時，部分球隊頁的近 7 天整隊是空的（r23_rost.txt 的 L 區全 0|-|-），球員名單頁（pown.txt S_AL7）已經有數字。
# 用 pown 的 S_AL7 補 L 區；兩邊都有數字時必須一致。python3 tools/fill_l7.py data/raw/<RAW>
import re,sys
d=sys.argv[1]; P={}
for l in open(d+'/pown.txt'):
    p=l.rstrip('\n').split('|')
    if p[0]=='S_AL7': P[p[1]]=(p[2],p[4],p[5])
f1=lambda s:' '.join(f'{float(x):.1f}' for x in s.replace('/',' ').split())
T={};cur=None;k=None;o=[];n=0;bad=[]
for l in open(d+'/r23_rost.txt').read().split('\n'):
    if re.fullmatch(r'T\d+',l): k='T';cur=l[1:];T[cur]=[];o.append(l);continue
    if re.fullmatch(r'L\d+',l): k='L';cur=l[1:];i=0;o.append(l);continue
    if '|' not in l: o.append(l);continue
    if k=='T': T[cur].append(l.split('|')[1]);o.append(l);continue
    nm=T[cur][i];i+=1;g,m,s=P.get(nm,('0','-','-'))
    new=f'{g}|{m}|{f1(s)}' if int(g or 0) and re.search(r'\d',s) else '0|-|-'
    if l.startswith('0|'):
        if new!=l: n+=1
        o.append(new)
    else:
        if l.split('|')[0]!=new.split('|')[0]: bad.append((nm,l,new))
        o.append(l)
open(d+'/r23_rost.txt','w').write('\n'.join(o)); print('補',n,'人；場數不一致',bad)
