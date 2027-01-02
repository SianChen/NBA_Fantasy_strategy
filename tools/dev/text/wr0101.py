import json,re,os
exec(open('/home/claude/work/wr1226.py').read().split("w('text1226.json'")[0].replace("RT='18:08'","RT=os.environ.get('RT','16:22')").replace("RD='12/26 '","RD='1/1 '"))
c={t:G[t]['c'] for t in G}
P=lambda t:f"{A[t]['pw']:.1f}%"
FA_={x[0]:x[1:] for x in json.load(open('data/live_advice.json'))['fa_all']}
def V(n):
    v,own,g14=FA_[n][:3]; k='自由球員' if own=='自由球員' else 'waiver，'+re.search(r'（(.*?)）',own)[1]
    return f"{n}（{k}，近 14 天 {g14} 場、每場 {'+' if v>=0 else '−'}{abs(v):.1f}）"
w('text0101.json',{
"today_intro":"台灣元旦上午收工的是美國 12/31，9 場、202 人上場。Donovan Mitchell 26 投 16 中、罰球 7 罰全進，42 分 9 助攻，+16.8 拿下新年第一個第一。Kel'el Ware 三分 5 顆不是重點，重點是 29 分 13 籃板。Karl-Anthony Towns 24 分 20 籃板 6 失誤，六次失誤把他壓到第六。最該看的是第九名 Cameron Johnson，27 分、罰球 8 罰 7 中，人在 waiver 上，前天才被唐粉放走。",
"w5_intro":RD+" 讀 Yahoo，第 10 週（12/28–1/3）打完四個比賽日，還有今晚 6 場、明天 10 場和最後一天 8 場。剩餘場次照抄 Yahoo 對戰頁的 Remaining，它是拿今天排的先發名單推到整週，所以今天坐板凳的主力，後兩天的比賽也一起被漏掉。這版少算最多的是 TWCA（比賽程少 5 場），功夫、啞唬、唐粉、瑰骰各少 2 場，其他七隊差不到 2 場。每人每場預估＝每場價值前 13 人近 14 天場均占 60%、本季每場產量占 40%；近 14 天有打滿 4 場就算，不看現在有沒有標傷停。預估終值＝目前累計＋剩餘場次 × 每場預估，九類各用常態分布估勝負機率，再算贏 5 類以上的機率，就是卡片上的勝率（%）。",
"w5hl":[
f"<b>CBC 對 波波</b>（CBC {pw('CBC')}）：前一版的銅板倒下來了。比分沒變還是 6-3，變的是命中率：波波昨天 Harper 11 投 2 中、Siakam 11 投 2 中、Brunson 23 投 8 中，FG% 摔到 .431，這一類從五五波變成 92%。CBC 自己也只拿 94 分，贏在對手更冷。抄截 78%、籃板 70%、得分 64%，要的第五類從這三個裡面挑。剩 17 對 18 場。",
f"<b>TWCA 對 瑰骰</b>（TWCA {pw('TWCA')}）：一個晚上從 6-3 變 4-5。Wembanyama 31 分 13 籃板 4 阻攻、Reaves 33 分都很夠意思，可是瑰骰那邊 Ware 29 分 13 籃板、LaVine 29 分、Daniels 7 抄截，同一晚補了 159 分。罰球 100%、阻攻 100%、助攻 99%、三分 89% 四類進口袋，第五類最像樣的是失誤 22%。剩 17 對 19 場，板凳上還坐著 Reaves 和 Okongwu。",
f"<b>金融 對 閃身步</b>（金融 {pw('金融')}）：昨天還是 0.2% 的背景板，今天自己走到台前。1-8 追成 4-5，Castle 28 分 14 助攻、Suggs 13 助攻、Gobert 20 分 16 籃板 4 阻攻，籃板 95%、助攻 91%、抄截 86% 全部翻到自己這邊。失誤 63% 算第四類，第五類要靠 FG% 23% 或阻攻 11%。剩 21 對 21 場，機會不大，但總算有機會。",
f"<b>功夫 對 YUMA</b>（功夫 {pw('功夫')}）：Mitchell 42 分、Alexander-Walker 32 分，全隊一晚 161 分，累計 438 分直接跳到聯盟第一。YUMA 同一晚 50 分，從得分王掉到第七只花了一天。比分 7-2，剩 20 對 22 場，YUMA 多 2 場也只能拿來練投。",
f"<b>兩組已經收攤</b>：啞唬 對 叫爸爸 7-2，啞唬 {pw('啞唬')}，Dončić 36 分 11 助攻，三分 51 比 27，剩 20 對 20 場；OH 對 唐粉 2-7，OH {pw('OH')}，Towns 抓了 20 個籃板，全隊累計還是 83 個墊底，剩 15 對 16 場。叫爸爸的籃板 100%，OH 的罰球和失誤 100%，安慰獎都發了。",
"<b>第 10 週實力排行（預估終值）</b>：TWCA 6.55 類回到第一，瑰骰 6.45、功夫 6.36 貼在後面，偏偏前兩名這週撞在一起，必有一個要哭。閃身步 5.91 從前一版的第一滑到第四。目前累計最低的是叫爸爸 2.32，OH 2.68 在旁邊陪著。"],
"bcast":f"2027 第一個台灣迷因出在東港：歌手把麥克風遞到台下，觀眾對著它咩，第二聲像快斷氣。本週對戰也咩到第二聲了。波波昨晚接過麥克風，Harper、Siakam 合計 22 投 4 中，勝率從前一版 50.1% 斷氣到 {P('波波')}，對手 CBC 一聲沒吭就 {P('CBC')}。唐粉剛放掉的 Cameron Johnson 轉頭轟 27 分，這聲咩特別長。還在唱的是金融，前一版 0.2%，靠 Castle、Suggs 合計 27 助攻咩回 {P('金融')}。TWCA 把 Reaves 留在板凳，Yahoo 少算 5 場，只剩 {P('TWCA')}，音準沒問題，忘了開麥。OH 先發站了三個 O，{P('OH')}，這隻羊可以休息了。",
"lede":"新年第一版。第 10 週（12/28–1/3）打完四個比賽日，最上面是今日前 10、六組即時勝率和自由配對，往下是傷兵、給各隊的建議、陣容與球員、異動評比，再來是最佳 GM 和每週走勢；球員名字都能點，會跳出球員卡。歷史分析各區算到第 9 週，等這週結束再一起更新。"})
w('text_mv0101.json',{"w1":{
"波波":["Dunn 住一晚就退房，Bryant 接鑰匙","+2.9，留在第一。1/1 凌晨一點用 Carter Bryant 換掉才來一天的 Ryan Dunn，Bryant 首戰 0 分、2 抄截，−6.0，新年開得很樸素。Strawther 走後反而打出 +2.2，這筆要記帳。淨值靠 Kalkbrenner −10.1、Okoro −7.3 這些離職員工撐著。助攻 +0.8，阻攻、失誤各 −0.3。"],
"TWCA":["Williams 走人就投進四顆三分","+1.4。昨天這邊沒有新進度，倒是前員工很忙：Kenrich Williams 離隊首戰 14 分、三分 4 顆，−3.1；Jordan Goodwin 補了 14 分，兩場 −2.0。Will Riley 標 Q 站上先發 PF，還在等第一場。阻攻 +2.8、助攻 +1.4，FG% −1.5。"],
"功夫":["Mathurin 趕在開賽前報到，進門就 20 分","+1.3，從前一版 −1.7 翻正。元旦早上八點多撿了 Bennedict Mathurin，當天就拿 20 分 2 抄截，+5.4。Christian Braun 兩場平均 +6.3，是全聯盟這週最會挑的一筆。Tobias Harris 6 投 6 中，兩場 −3.5。罰球 +1.8，阻攻 −0.7。"],
"啞唬":["一個住院，一個手冷，四個出走","+0.9。Jusuf Nurkić 官方還是列 Out，預購商品尚未出貨。放掉的 Sam Merrill 首戰 9 投 3 中，−4.2，時機抓得不錯。Zaccharie Risacher 今晚先發，標籤還是那一場 +1.6。抄截 +1.5、三分 +0.9，籃板、失誤各 −0.9。"],
"CBC":["Caruso、Schröder 首戰合計十八分","+0.1。兩個新人同一天開工：Alex Caruso 11 分、三分 3 顆，−7.7；Dennis Schröder 7 分 3 助攻，−5.0。Collin Gillespie 10 投 2 中，三場滑到 −2.7。半天到貨，品管另計。失誤 +2.7，助攻 −3.0，控衛撿了還是缺。"],
"叫爸爸":["Porter 八助攻，把黑底洗成灰底","−0.7，從前一版 −4.3 爬出 Z。Kevin Porter Jr. 昨天 15 分 8 助攻，兩場平均拉到 −3.7。Pelle Larsson 11 分沒有助攻，兩場 −6.8 繼續拖。Mitchell Robinson 那筆過了七天，不再算進來，恭喜出獄。助攻 +1.1，罰球 −1.8。"],
"YUMA":["Raynaud 首秀八分，飯碗暫時有溫度","−0.9。Maxime Raynaud 首戰 8 分 7 籃板，−4.6，先發 Util 站得還算穩。放掉的 Kevin Porter Jr. 四場平均 −1.0，比接班的人都好。Jerami Grant 走後那場 −8.8 是今年最正確的告別。抄截 +2.6，FG% −2.0、得分 −1.3。"],
"金融":["Lyles 兩場出局，Aldama 下午上工","−2.0。Trey Lyles 兩場平均 −6.2，元旦下午四點被請出門，換 Santi Aldama 進來，今晚就排 Util。Luguentz Dort 走後補了一場 16 分，兩場 −5.5，越走越順。罰球 −0.9、籃板 −0.8 最痛，助攻 +0.4 算是唯一像樣的收穫。"],
"唐粉":["放掉兩個人，兩個人同一晚爆炸","−11.0，近一週唯一的 Z，而且黑得發亮。12/30 放走的 Cameron Johnson 昨天 27 分、三分 4 顆、6 助攻，+11.0；同一天放走的 Kris Dunn 3 抄截 2 阻攻，+6.1。換來的 Jaxson Hayes 官方又列 Out，到現在一場沒打。九類有八類是負的，這張要裱起來。"]},
"titles":{"w2":{
"YUMA":"Grant 走後那場 −8.8，當聖誕禮","CBC":"收支平衡，+0.1 算有交代","啞唬":"三分 +1.2，被四捨五入吃掉","波波":"Kalkbrenner 兩場 −10.1，跑得真快","金融":"Vučević 五場 −0.1，最穩的員工","TWCA":"抄截 −2.7，從別人口袋漏的","唐粉":"Claxton 走後五場 −2.2，不痛","功夫":"Edey 在職三場 −5.0，Braun 來擦地","叫爸爸":"Stirtz 六場 −5.3，還有他的位子","閃身步":"賣掉 Braun，四場 +3.4 送人"},
"w4":{
"金融":"Wagler 走後四場 −2.5，走得剛好","瑰骰":"四進三出，一個月的量","CBC":"Shead 三場 −5.6，已經結清","YUMA":"十三進十四出，零錢存到 +1.1","啞唬":"得分 +0.6，籃板 −0.4，照舊偏食","功夫":"差 0.2 回本，三分 −0.5 欠著","TWCA":"三分 −0.4，助攻 +0.6，左手換右手","波波":"十四進十三出，輪胎快磨平","閃身步":"Wiggins 走後六場 −9.8，唯一慶功宴","叫爸爸":"Robinson 三場 −8.1，掉進 F 的推手","唐粉":"抄截 −1.1，Dunn 帶走的"},
"all":{
"瑰骰":"Poole 走後十一場 −8.0，鎮店之寶","波波":"三十三次加入，三十次說再見","金融":"Dort 進出兩輪，淨賺 +2.1","OH":"三分 +1.0，兩個月前種的樹","啞唬":"全聯盟逛最多次，買到 +1.4","功夫":"第三十八次加入終於中獎","YUMA":"罰球 −0.4，得分 +0.4，原地打轉","TWCA":"罰球、三分、抄截三處滴水","唐粉":"抄截 +0.6 撐住招牌，Johnson 別看","CBC":"籃板 +0.5，其他都是運費","閃身步":"加入三十四次，賺到半顆餅乾","叫爸爸":"正負零，一整季的白工"}}})
w('text_inj0101.json',{
"intro":"從 Yahoo 本季排名裡挑出有傷病標記（O、Q、D、P、OFS）的 NBA 球員，不論有沒有人持有，取排名前 40。歸隊時間對照三個來源：CBS Sports 和 ESPN（Rotowire），兩個都是 1/1 下午直接讀網站當下的頁面；再加上 1/1 比賽的 NBA 官方傷病報告（美東凌晨 3:00 那份，今天 6 場，公鹿還沒繳）。CBS、ESPN 取較晚的日期，只寫 game-time decision 的看 ESPN 寫的下一個比賽日；官方報告列 1/1 缺陣的，最快算到 1/2；寫到下個賽季的標成本季報銷。長條從 1/1 畫到 1/30，顏色分第 10 週（12/28–1/3）、第 11 週（1/4–1/10）和更晚。",
"hl":[
"<b>Cooper Flagg 降級成 D</b>（瑰骰）：手臂挫傷，官方今晚列 doubtful，人還站在先發 G。這一組前一版五五波，現在瑰骰領先，他休息一晚也還撐得住。",
"<b>Podziemski 至少缺兩週</b>（閃身步）：腹斜肌拉傷，歸隊看到 1/15，已經送進 IL。昨天一起倒的還有 Zion 背（金融）、Anunoby 腳趾（叫爸爸）、Kessler 生病（功夫），都看 1/2。",
"<b>今晚先發要盯的</b>：Tatum 和 Robinson 都是輪休標 Q（功夫、叫爸爸），Sarr 拇指（OH）、Poeltl 肋骨（閃身步）、Quickley 手指（CBC）、Edgecombe 背（唐粉）、Eason 大腿（瑰骰）也是 Q，Gafford 膝蓋是 D（啞唬）。",
"<b>OH 先發站著三個 O</b>：Peterson 1/4、Washington 1/4、White 1/7，今晚官方把前兩位列 Out。Curry 膝蓋最快 1/2（啞唬），Davis 官方寫的是不在隊上，交易走完最快 1/2（波波）。"]})
w('text_adv0101.json',{
"fa_intro":"可撿名單（近 7 天至少 2 場、近 14 天至少 4 場才算有資料，標 O 或本季報銷的不列）：唯一的正數還是 Kris Dunn +2.1，1/2 清空，昨天 3 抄截 2 阻攻又漲價了。現在就能拿的前三名是 Caleb Martin −0.2（今晚列 D）、Reed Sheppard −0.5、Max Strus −1.6。Cameron Johnson −2.1 也是 1/2 清空，昨天 27 分，近 14 天平均沒那麼神，想搶的先想清楚是在買平均還是買昨晚。",
"cards":{
"TWCA":[f"失誤第 11、FG% 第 8、助攻第 5。對瑰骰 {A['TWCA']['pw']:.1f}%，少算 5 場是自己排的，先把板凳叫起來再談補強。",V('Robert Williams III')+" FG% +2.2、失誤 +1.7，助攻 −1.3。落後的正好是這兩類，本週最後一次加入，留著過元宵也沒有用。","Dominick Barlow（近 14 天 −2.8、本季 −2.5）今晚先發 C；Will Riley −1.8 標 Q 站 PF，本季 −8.0；Kingston Flemings 0.0 昨天 7 助攻，是公式看本季點名的，留。"],
"波波":[f"阻攻第 11，三分、籃板都是第 10。對 CBC {A['波波']['pw']:.1f}%，昨晚那個命中率，籃框應該去報案。",V('Zach Edey')+" 阻攻 +2.7、籃板 +0.5，三分 −1.6。本週四次加入用掉三次，最後一次別再住一晚就退。","Nic Claxton（近 14 天 −3.4、本季 −4.1）今天沒比賽；Julian Champagnie −2.2 昨天三分 3 顆，今晚先發；Klay Thompson −2.1 昨天 9 分，看心情。"],
"閃身步":[f"助攻第 7，FG%、抄截都是第 6。對金融 {A['閃身步']['pw']:.1f}%，前一版 99.8%，躺著也會流汗。",V('Kris Dunn')+" 抄截 +5.9、助攻 +0.4，FG% −0.2。抄截正在輸，本週四次加入還原封不動，鬧鐘請設 1/2。","Precious Achiuwa（近 14 天 −3.5、本季 −4.2）昨天 2 分，坐板凳剛好；Egor Dëmin −3.3 昨天 13 分；Jakob Poeltl −1.9 肋骨標 Q 還站 C，上場前看一眼。"],
"CBC":[f"得分、助攻都是第 12，三分第 11。對波波 {A['CBC']['pw']:.1f}%，攻擊排名這樣還領先，對手要檢討。",V('Sam Merrill')+" 三分 +1.6，助攻 −0.3、得分 −0.8。1/3 才清空，只趕得上最後一天，本週加入也剩最後一次，剛好湊一對。","Derik Queen（近 14 天 −3.0、本季 −2.0）昨天 20 分 10 籃板，誰放誰傻；Dennis Schröder −3.0 剛來一場；Kelly Oubre Jr. −2.7 昨天 10 投 4 中。"],
"啞唬":[f"籃板、阻攻都是第 9，失誤第 8。對叫爸爸 {A['啞唬']['pw']:.1f}%，這張可以拿去墊泡麵。",V('Zach Edey')+" 阻攻 +2.7、失誤 +0.8、籃板 +0.5。Gafford 今晚列 D、Nurkić 還在 IL，今晚兩個中鋒格大概都空轉，本週加入剩一次。","Evan Mobley（近 14 天 −1.9、本季 −0.6）昨天 21 分 10 籃板 3 阻攻，低潮結束；Keyonte George −1.7 今晚先發；Zaccharie Risacher −1.2 先發 F。"],
"唐粉":[f"失誤第 10、FT% 第 9、得分第 8。對 OH {A['唐粉']['pw']:.1f}%，贏定了，所以才有空放人去轟 27 分。",V('Luguentz Dort')+" 失誤 +1.7、FT% +1.6，得分 −0.4。本週還有兩次加入，要把 Johnson 撿回來也行，1/2 清空，面子自己處理。","Cameron Boozer（近 14 天 −8.3、本季 −0.9）繼續坐板凳；Ronald Holland II −4.4 今晚先發 Util；Josh Giddey −4.2 今天沒比賽照樣站 Util。"],
"瑰骰":[f"FT% 第 8，三分、失誤都是第 7。對 TWCA {A['瑰骰']['pw']:.1f}%，不撿人也能逆轉，懶人的春天。",V('Luguentz Dort')+" 失誤 +1.7、FT% +1.6、三分 +0.4，連兩版三項全中。本週四次加入一次沒用，Flagg 今晚大概休息，正好有理由動手。","Brice Sensabaugh（近 14 天 −5.1、本季 −3.6）今晚先發 PF；Quentin Grimes −3.4 昨天 12 分；Jeremiah Fears −1.3 昨天 27 分 5 抄截，可放兩個字先收回。"],
"功夫":[f"FG% 第 11、失誤第 9、籃板第 7。對 YUMA {A['功夫']['pw']:.1f}%，昨天 161 分，名次暫時配不上火力。",V('Robert Williams III')+" FG% +2.2、失誤 +1.7、籃板 +0.6。Kessler 生病坐板凳，中鋒少一個，本週加入剩一次。","Ivica Zubac（近 14 天 −4.3、本季 −3.0）昨天 13 分 10 籃板，今天沒比賽；Tobias Harris −1.7 昨天 6 投全中，今晚先發 PF。"],
"金融":[f"FG%、FT%、失誤都是第 12。對閃身步 {A['金融']['pw']:.1f}%，三個墊底還能追到 4-5，韌性可以申請專利。",V('Jalen Wilson')+" 失誤 +1.8、FT% +1.3，FG% 0.0。整體 −6.3 不太好看，純粹拿來止血，本週還有兩次加入。","Deni Avdija（近 14 天 −5.4、本季 −1.0）今天沒比賽；Santi Aldama −3.4 剛進門就先發 Util；Rudy Gobert −3.3 昨天 20 分 16 籃板 4 阻攻，這一場值一個月房租。"],
"YUMA":[f"三分第 12，FT%、阻攻都是第 10。對功夫 {A['YUMA']['pw']:.1f}%，昨天 50 分，煙火放完只剩煙。",V('Caleb Martin')+" 阻攻 +1.1、FT% +0.8、三分 +0.7，三個洞各補一點。腳踝今晚列 D，要撿等明天，本週加入還剩兩次。","Jaren Jackson Jr.（近 14 天 −6.8、本季 −4.0）今晚又站回先發 C；Maxime Raynaud −6.8 同分進場；RJ Barrett −5.3 剛拿過 35 分，今晚先發 SF。"],
"叫爸爸":[f"抄截第 12，FT%、助攻都是第 11。對啞唬 {A['叫爸爸']['pw']:.1f}%，累計抄截 17 次，比 Daniels 昨天一個人多 10 次。",V('Kris Dunn')+" 抄截 +5.9、助攻 +0.4，FT% −0.4。抄截已經掉到最後一名，1/2 這班再錯過就走路回家，本週還剩兩次加入。","Pelle Larsson（近 14 天 −4.8、本季 −3.0）昨天 11 分 0 助攻；Bennett Stirtz −4.6 昨天 12 分；Wendell Carter Jr. −4.1 昨天 6 投 5 中，今晚先發，留。"],
"OH":[f"籃板、阻攻都是第 12，得分第 11。對唐粉 {A['OH']['pw']:.1f}%，Towns 一個人抓 20 個籃板，隊友負責數數。",V('Zach Edey')+" 阻攻 +2.7、籃板 +0.5，得分 −1.1。兩個墊底一次補，本週四次加入、上週四次、上上週四次，都還包著塑膠膜。","Brandon Ingram（近 14 天 −5.4、本季 −3.5）昨天 12 投 4 中，今晚先發 SG；Dejounte Murray −4.5 標 O 坐板凳；Tristan da Silva −3.9 今晚先發 SF。"]}})
o=json.load(open('gen/text_gm1231.json'))
i2=o['intro'].replace('第 10 週算到 12/31','第 10 週算到 1/1'); assert '1/1）' in i2
w('text_gm0101.json',{"intro":i2,
"sty":{
"TWCA":["板凳坐三個主力，第一名的餘裕",f"{h('TWCA')}陣容 {c['TWCA'][2]}、異動 {c['TWCA'][3]} 都小退，Riley 標 Q 先發，紀律 {c['TWCA'][4]}。戰績和實力雙滿分，所以把 Reaves、Okongwu、Diabaté 晾著也還是第一。本季 {G['TWCA']['n']} 次加入，本週剩一次。"],
"波波":["陣容腰斬，還好家底厚",f"{h('波波')}LeBron、Davis 近 14 天都只有 3 場，兩個都不算，陣容從前一版 43 掉到 {c['波波'][2]}。異動 {c['波波'][3]}，紀律補回 {c['波波'][4]}。戰績 {c['波波'][0]}、實力 {c['波波'][1]} 是去年存的，省著花。本季 {G['波波']['n']} 次加入。"],
"瑰骰":["陣容登頂，零加入的修行者",f"{h('瑰骰')}陣容和異動雙 100，Ware、Daniels 一起發威。離第二名只差 0.2 分，再撐一天就換人坐。Eason 標 Q 先發，紀律 {c['瑰骰'][4]}。這週加入 0 次，上週也是 0 次，本季 {G['瑰骰']['n']} 次。"],
"閃身步":["SGA 四十分，總分倒扣六分",f"{h('閃身步')}陣容 {c['閃身步'][2]} 讓出第一，異動從前一版 24 掉到 {c['閃身步'][3]}，賣掉的 Braun 每打一場就扣一次。Poeltl 標 Q 先發，紀律 {c['閃身步'][4]}。跟前三名的距離從一步變成一條街。"],
"啞唬":["紀律滿分，陣容少了一格",f"{h('啞唬')}紀律 {c['啞唬'][4]}，全聯盟三個滿分之一，雖然先發 C 站著一個 D。陣容從前一版 75 退到 {c['啞唬'][2]}，Bridges 昨天 15 投 4 中，前天那個 33 分的人不知去向。本季 {G['啞唬']['n']} 次加入，照樣全聯盟最多。"],
"功夫":["四十二分加三十二分，總分沒動靜",f"{h('功夫')}陣容還是 {c['功夫'][2]}，Tatum 標 Q 先發，紀律剩 {c['功夫'][4]}。異動 {c['功夫'][3]}，Mathurin 進門就 +5.4，帳要慢慢還。實力 {c['功夫'][1]}、戰績 {c['功夫'][0]}，落差還是全聯盟最大的冤案之一。本季 {G['功夫']['n']} 次加入。"],
"CBC":["新人開工第一天，分數先請假",f"{h('CBC')}陣容從前一版 48 退到 {c['CBC'][2]}，異動 {c['CBC'][3]}，Caruso −7.7、Schröder −5.0 一起入帳。Quickley 手指標 Q 站先發，紀律 {c['CBC'][4]}。好消息是對手比你冷。本季 {G['CBC']['n']} 次加入。"],
"唐粉":["放生兩位功臣，扣五分當學費",f"{h('唐粉')}先發站著 Shamet、Hayes 兩個 O 加 Edgecombe 一個 Q，紀律 {c['唐粉'][4]}。異動 {c['唐粉'][3]}，Johnson 昨天 27 分的帳已經寄到。陣容 {c['唐粉'][2]} 也往下走。離第九名只剩 0.6 分，後照鏡擦一擦。"],
"金融":["陣容終於離開零，開香檳",f"{h('金融')}陣容從零變 {c['金融'][2]}，Lyles 換成 Aldama 就有這種效果。紀律 {c['金融'][4]}，先發乾乾淨淨。異動 {c['金融'][3]} 全聯盟第三。本季 {G['金融']['n']} 次加入，這版進步最多的就是你，獎品是第九名。"],
"YUMA":["陣容歸零，接手金融的鴨蛋",f"{h('YUMA')}實力和陣容雙零，湊成一副眼鏡。紀律 {c['YUMA'][4]} 滿分，證明乖不能當飯吃。異動 {c['YUMA'][3]}，本季 {G['YUMA']['n']} 次加入，Bey 昨天 13 分，標記拿掉了，人還在 IL。"],
"叫爸爸":["Duren 出院先發，分數還在病床",f"{h('叫爸爸')}陣容從前一版 31 掉到 {c['叫爸爸'][2]}，Anunoby 腳趾標 O 進了 IL。Robinson 輪休標 Q 還站 C，紀律 {c['叫爸爸'][4]}。異動 {c['叫爸爸'][3]}，離 YUMA 差 0.6 分，倒數第二保衛戰。"],
"OH":["三個 O 站先發，新年舊習慣",f"{h('OH')}Peterson、Washington、White 三個 O 加 Sarr 一個 Q 全站先發，紀律 {c['OH'][4]}。陣容 {c['OH'][2]} 其實贏過六隊，Towns 昨天 20 籃板，可惜今天沒有比賽。本季 {G['OH']['n']} 次加入，願望清單第一條可以寫「排先發」。"]}})
k=json.load(open('gen/text_wk1231.json'))
k['method']['data']=re.sub(r'2026/12/31 \d\d:\d\d','2027/01/01 '+RT,k['method']['data']); assert '2027/01/01' in k['method']['data']
k['notes'][4]=["14","先發格裡的 O 和 Q，前一版是 8 個","O 有五個：OH 三個（Peterson、Washington、White），唐粉兩個（Shamet、Hayes）。Q 有九個：OH（Sarr）、唐粉（Edgecombe）、TWCA（Riley）、功夫（Tatum）、CBC（Quickley）、閃身步（Poeltl）、波波（Davis）、瑰骰（Eason）、叫爸爸（Robinson）各一個。另外有兩個 D：瑰骰的 Flagg、啞唬的 Gafford。元旦一早很多人還沒起床排陣，開賽前再看一次。"]
w('text_wk0101.json',k)
b=json.load(open('gen/text0101.json'))['bcast']; print(len(b),[n for n in ID if b.count(n)>1])
open('gen/bcast.py','w').write('BCAST_I18N = {\n "en": '+json.dumps(f"There is a New Year meme going around that thanks everyone you annoyed last year and tells them their subscription for 2027 has been renewed. This league auto-renewed too. 波波 kept the cold-shooting plan: Harper and Siakam went 4-for-22 and the win probability fell from 50.1% in the previous version to {P('波波')}, while CBC said nothing and woke up at {P('CBC')}. 唐粉 cancelled Cameron Johnson two days ago and he promptly scored 27, no refunds. 金融 was at 0.2% in the previous version, then Castle and Suggs combined for 27 assists and it is back to {P('金融')}. TWCA left Reaves on the bench, Yahoo counts five games fewer than the schedule, and it sits at {P('TWCA')}; the product is fine, nobody pressed play. OH renewed the premium tier with three players listed Out in the starting lineup, now at {P('OH')}.",ensure_ascii=False)+'\n}\n')
m=json.load(open('gen/memes.json')); e=m['edition']
if e['zh']!=['第二聲像快斷氣']:
    m['used_zh']+=e['zh']; m['used_en']+=e['en']; m['edition']={'zh':['第二聲像快斷氣'],'en':['subscription for 2027']}; json.dump(m,open('gen/memes.json','w'),ensure_ascii=False)
