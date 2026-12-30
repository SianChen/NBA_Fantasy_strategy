import json,re,os,sys
sys.path.insert(0,os.path.dirname(__file__)); import mvtab as M
ROOT=os.path.join(os.path.dirname(__file__),'..'); P=ROOT+'/index.html'; s=open(P).read()
TXT=json.load(open(os.path.dirname(__file__)+'/'+os.environ['MV_TEXT']))
a=s.find('id="moves"'); b=s.find('</section>',a); sec=s[a:b]
i=sec.find('<div class="rngv'); sec=sec[:i]+M.render(TXT)+'\n  '
sec=re.sub(r'\s*<p class="stale">.*?</p>','',sec,count=1,flags=re.S)
INTRO='每隊一張卡，卡內表格列出這段期間每一筆加入與釋出（新的在上）。每一筆只算「異動之後」且在所選期間內的比賽：加入的人算撿進之後到被同隊放掉前，釋出的人算丟掉之後到被同隊撿回前（也就是放掉的那段產量），資料來自 Yahoo 每日球員數據。日期是台灣時間；當天的比賽算不算，看 Yahoo 美東當天的陣容，所以台灣早上撿的人只要趕在開賽前，那場就算。撿了又放的人兩段都算：在隊期間記一筆加入、放掉之後記一筆釋出。異動之後還沒出賽的人沒有數據，不影響平均，也不改用本季。表格是每人異動後的單場平均價值和場數；淨效益＝加入的人「每場價值×場數」相加 ÷ 加入的總場數，減去釋出的人同樣算出的加權平均；「變強／變弱」是同樣加權後的九類標準分數差。評等門檻固定、不隨期間放大：≥ +3 為 S、≥ +1.5 為 A、≥ +0.5 為 B、≥ −0.5 為 C、≥ −1.5 為 D，低於 −1.5 為 F，−3 或更差為 Z（黑底）。交易（例如 12/17 金融 ↔ YUMA）也列進來：換入算加入、換出算釋出。經理人排名的「異動」分數就是這裡「整季」那一欄的淨效益。'
sec=re.sub(r'<p class="intro">.*?</p>',lambda m:'<p class="intro">'+INTRO+'</p>',sec,count=1,flags=re.S)
s=s[:a]+sec+s[b:]; open(P,'w').write(s); print('ok')
