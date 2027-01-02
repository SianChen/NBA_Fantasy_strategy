import re,json
s=open('gcdash/page_v138.html').read()
def sub(a,b):
    global s
    assert s.count(a)>=1,a; s=s.replace(a,b)
K='<span data-draw="kv" data-source="metrics" data-field="%s" data-where="group=kpi&amp;key=%s">—</span>'
sub('12/2–1/1（1/1 14:56 讀取，1/1 只算到讀取為止）','12/2–1/2（1/2 18:14 讀取，1/2 只算到讀取為止）')
s=re.sub(r'(?<!\d)31 天','32 天',s)
L=s.split('\n')
a=next(i for i,x in enumerate(L) if '<h2>跟上一版比' in x)
L[a]='    <h2>跟上一版比（1/1 14:56 → 1/2 18:14）</h2>'
L[a+1]='    <p class="muted">兩次讀取相隔約 27 小時，涵蓋 1/1 下午的新版。下面各長條圖最右欄的 +N，就是這段時間新增的次數。檢查頁面都用不計次的網址。</p>'
li=[f'<b>11 次造訪，出版後下午 5 點那一小時就來 4 次</b>：戰報 {K%("prev_n","report")} → {K%("n","report")}，1/1 下午 4 點 1 次、5 點 4 次、晚上 3 次，1/2 到下午 6 點 3 次。手機 9 次、桌機 2 次。',
'<b>停得比較久</b>：9 次停留超過 1 分鐘，3 次超過 5 分鐘，1 次超過 10 分鐘；捲過半頁的只有 2 次。',
'<b>異動評比又是最常離開的地方</b>：7 次，其次是即時戰況、各隊建議各 3 次。',
'<b>撿人模擬終於有人去</b>：1 次，試撿 Reed Sheppard、選了放掉 Tobias Harris，停留超過 2 分鐘。',
'<b>自由配對 26 次，GM 走勢也有人玩</b>：右邊 12 隊都換過；走勢圖 12 隊都滑過一輪，還切換過排名。']
b=[i for i in range(a,a+12) if L[i].strip().startswith('<li>')]; assert len(b)==5,b
for i,x in zip(b,li): L[i]='      <li>'+x+'</li>'
s='\n'.join(L)
sub('1/1 到下午 3 點 2 次。','1/1 全天 10 次，1/2 到下午 6 點 3 次。')
sub('1/1 到下午 3 點沒有人用。','1/1 全天 26 次，1/2 到下午 6 點沒有人用。')
sub('期間是 12/2–1/1。差值是和 12/31 20:35 讀到的總數比：iOS +77、macOS +15，Windows、Android、Linux 沒變。','期間是 12/2–1/2。差值是和 1/1 14:56 讀到的總數比：iOS +172、macOS +125，Windows、Android、Linux 沒變。')
sub('這一版的上一版是 12/31 20:35 讀取的 12/2–12/31','這一版的上一版是 1/1 14:56 讀取的 12/2–1/1')
open('gcdash/page_v139.html','w').write(s)
I=json.load(open('gcdash/push/index.json')); I['text']=s; json.dump(I,open('gcdash/push/index.json','w'),ensure_ascii=False)
