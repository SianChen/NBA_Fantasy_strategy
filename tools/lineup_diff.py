# 出版前重讀比對（事故 23）：get_page_text 存下的 json（T1 槽位:球員:標記;…）對 data/raw/<RAW>/r23_rost.txt、r17_w7.txt。python3 tools/lineup_diff.py <json> <RAW>
import json,sys,re
s=''.join(x.get('text','') for x in json.load(open(sys.argv[1]))); s=s[s.rindex('--- '):s.rindex('@@END')]; L=[x.strip() for x in s.split('¶')]
R='data/raw/'+sys.argv[2]+'/'; cur=0; O={}
for l in open(R+'r23_rost.txt'):
    l=l.rstrip('\n')
    if re.fullmatch(r'T\d+',l): cur=int(l[1:]); O[cur]={}; continue
    if re.fullmatch(r'L\d+',l): break
    p=l.split('|')
    if len(p)>4: O[cur][p[1]]=(p[0],p[3])
n=0
for l in L:
    m=re.match(r'T(\d+) (.*)',l)
    if m:
        N={b.split(':')[1]:(b.split(':')[0],b.split(':')[2]) for b in m[2].split(';')}; t=int(m[1])
        for k in sorted(set(N)|set(O[t])):
            if N.get(k)!=O[t].get(k): print(t,k,O[t].get(k),'→',N.get(k)); n+=1
W={x.split('|')[0]:x.split('|')[1] for x in open(R+'r17_w7.txt') if '|' in x}
for l in L:
    if re.match(r'\d+,\d+\|',l):
        a,b=l.split('|')[:2]
        if W[a]!=b: print('場次',a,W[a],'→',b); n+=1
print('差異',n)
