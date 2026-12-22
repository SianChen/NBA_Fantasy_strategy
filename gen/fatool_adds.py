# 撿人模擬：各隊本週已用加入次數（gm.py 之後跑；美東生效日算週）。用完的隊伍保留推薦、標明下週才能撿（12/22 使用者同意）
import json,os,datetime as dt
ROOT=os.path.join(os.path.dirname(__file__),'..'); P=ROOT+'/fatool.html'; s=open(P).read(); i=s.find('const D=')+8; j=s.find(';\n',i); D=json.loads(s[i:j])
ST=json.load(open(ROOT+'/data/live_gm.json'))['ST']; WEEK=int(os.environ['WEEK'])
nx=dt.date(2026,12,14)+dt.timedelta(days=7*(WEEK-7))   # 下一週的星期一（第 8 週 12/14 起，一週一輪）
D['adds']={t:v['wk'][-1] for t,v in ST.items()}; D['addMax']=4; D['next']=f'{nx.month}/{nx.day}'
open(P,'w').write(s[:i]+json.dumps(D,ensure_ascii=False,separators=(',',':'))+s[j:]); print(D['adds'],D['next'])
