# 寫文字前的事實總表：比分卡、可撿、傷兵、異動淨值＋明細（w1 全、w2／w4 前段）、昨天每隊出賽
import json,re,os,sys
sys.path.insert(0,'gen')
RAW='data/raw/'+os.environ['RAW']+'/'
h=json.load(open('data/live_cards.json'))['html']
for a in re.findall(r'<article class="w3">.*?</article>',h,re.S): print(re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',a))[:620]); print()
A=json.load(open('data/live_advice.json')); print('FA',[tuple(x[:4]) for x in A['fa_all'][:22]])
for x in json.load(open('data/live_inj.json')): print(x['rk'],x['n'],x['st'],x['owner'],x['ret'],x['slot'],x['part'],end=' ; ')
print()
ID=dict(zip(range(1,13),'叫爸爸 功夫 YUMA OH CBC 啞唬 唐粉 TWCA 金融 閃身步 波波 瑰骰'.split()))
M=json.load(open('data/live_moves.json'))
for k in M:
    print(k)
    for x in M[k]: print('  ',ID[x['t']],x['net'],x['g'],[round(c,1) for c in x['cz']])
FULL={'叫爸爸🥵':'叫爸爸','功夫肯尼':'功夫','YUMA':'YUMA','OH MY GAWD 💅':'OH','CBC':'CBC','啞唬奇摩管理員':'啞唬','唐粉俱樂部':'唐粉','TWCA Paladin':'TWCA','金融監督管理委員會主委':'金融','閃身步 蝦嘎啦嘎嘣':'閃身步','波波維奇娶徒弟前妻':'波波','瑰骰狠大':'瑰骰'}
L=[l.rstrip('\n').split('|') for l in open(RAW+'dayraw.txt')]
for p in sorted(L,key=lambda p:p[3]):
    if p[3] in FULL: print(FULL[p[3]],p[0],p[1].split()[0],p[4],p[5])
