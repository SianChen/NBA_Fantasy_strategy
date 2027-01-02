import re,sys
def load(d):
    per={}
    for l in open(f'data/raw/{d}/per.txt'):
        p=l.rstrip('\n').split('|')
        if p[0]=='14' and p[3]!='-': per[p[1]]=(int(p[2]),[float(x) for x in p[3].replace('/',' ').split()])
    T={};cur=0
    for l in open(f'data/raw/{d}/r23_rost.txt'):
        l=l.strip()
        if re.fullmatch(r'T\d+',l): cur=int(l[1:]);T[cur]=[];continue
        if re.fullmatch(r'L\d+',l): break
        p=l.split('|')
        if len(p)>4: T[cur].append(p[1])
    return per,T
a,b=load('2027-01-01'),load('2027-01-02')
nm={9:'金融',10:'閃身步',5:'CBC',11:'波波',8:'TWCA',12:'瑰骰'}
nm=dict(zip(range(1,13),'叫爸爸 功夫 YUMA OH CBC 啞唬 唐粉 TWCA 金融 閃身步 波波 瑰骰'.split()))
for t,n in nm.items():
    A={p for p in a[1][t] if a[0].get(p,(0,))[0]>=4};B={p for p in b[1][t] if b[0].get(p,(0,))[0]>=4}
    print(n,'失去',{p:a[0][p] for p in A-B},'新增',{p:b[0][p] for p in B-A})
    for tag,(per,T) in(('前',a),('今',b)):
        ok=[per[p][1] for p in T[t] if per.get(p,(0,))[0]>=4]; print('  ',tag,len(ok),[round(sum(x[k] for x in ok)/13,2) for k in (4,5,6,7,8,9,10)])
