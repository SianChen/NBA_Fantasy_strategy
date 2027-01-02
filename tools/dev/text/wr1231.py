import json,re,os
exec(open('/home/claude/work/wr1226.py').read().split("w('text1226.json'")[0].replace("RT='18:08'","RT=os.environ.get('RT','20:34')").replace("RD='12/26 '","RD='12/31 '"))
c={t:G[t]['c'] for t in G}
P=lambda t:f"{A[t]['pw']:.1f}%"
FA_={x[0]:x[1:] for x in json.load(open('data/live_advice.json'))['fa_all']}
def V(n):
    v,own,g14=FA_[n][:3]; k='自由球員' if own=='自由球員' else 'waiver，'+re.search(r'（(.*?)）',own)[1]
    return f"{n}（{k}，近 14 天 {g14} 場、每場 {'+' if v>=0 else '−'}{abs(v):.1f}）"
w('text1231.json',{
"today_intro":"台灣 12/31 上午收工的是美國 12/30，6 場、128 人上場，2026 年的最後一份成績單。Miles Bridges 14 投 11 中、三分 5 顆、33 分 6 籃板 6 助攻，+14.4 拿下第一。Karl-Anthony Towns 20 分 13 籃板 8 助攻第二，Jaylen Brown 36 分第三。真正尷尬的是另外兩位：Reed Sheppard 4 抄截 2 阻攻排第四，Svi Mykhailiuk 三分投進 7 顆排第七，兩個都是自由球員，十二隊一起裝沒看到。",
"w5_intro":RD+" 讀 Yahoo，第 10 週（12/28–1/3）打完三個比賽日，今晚 9 場，之後還有三天。剩餘場次照抄 Yahoo 對戰頁的 Remaining，它是拿今天排的先發名單推到整週；先發擺著傷兵，那幾場就直接蒸發。這版少算的有 TWCA（比賽程少 4 場）、OH 和金融（各少 3 場）、波波（少 2 場），其他八隊都對得上。每人每場預估＝每場價值前 13 人近 14 天場均占 60%、本季每場產量占 40%；近 14 天有打滿 4 場就算，不看現在有沒有標傷停。預估終值＝目前累計＋剩餘場次 × 每場預估，九類各用常態分布估勝負機率，再算贏 5 類以上的機率，就是卡片上的勝率（%）。",
"w5hl":[
f"<b>CBC 對 波波</b>（CBC {pw('CBC')}）：前一版 2.7%，今天變成一枚立著的銅板。6-3 領先，得分 277 比 203、三分 37 比 22，Pritchard 27 分、Queen 15 分 10 籃板 6 助攻都有交作業。對面 Davis 近 14 天掉到 3 場，不算進預估，每場產量少一大塊。FG% 49%、抄截 54%、失誤 61% 三個都在擲硬幣，助攻 0% 就別想了。剩 25 對 24 場，今年最好看的一組。",
f"<b>TWCA 對 瑰骰</b>（TWCA {pw('TWCA')}）：從前一版的 11.5% 爬回來，靠的是把人排好。先發十格有九格今晚有比賽，剩 25 對 29 場。Paul George 25 分、Trae Young 9 助攻補上缺口，罰球 96%、阻攻 95%、三分 87% 站得很穩，籃板 0%、得分 4% 也站得很穩，方向相反而已。勝負看助攻 53% 和失誤 69%，還有對面 Flagg 的手臂。",
f"<b>金融 對 閃身步</b>（金融 {pw('金融')}）：1-8，三分 14 顆並列全聯盟最少，昨天全隊只派 Zion 一個人，17 分配 5 次失誤。閃身步那邊 Podziemski 26 分、Poeltl 19 分、Jenkins 三分 3 顆，連替補都在加班。剩 29 對 30 場，九類最高的機會是籃板 62%，建議直接看下週賽程。",
f"<b>OH 對 唐粉</b>（OH {pw('OH')}）：2-7，Towns 20 分 13 籃板、Markkanen 24 分、Sarr 24 分都盡力了，籃板還是只有 50 個，全聯盟最少。剩 20 對 24 場，罰球 .968 是聯盟第一，失誤 17 次也最少，乾淨得像沒來過。對面 Booker 36 分還附贈 7 次失誤，照樣七類在手。",
f"<b>兩組煙火已經放完</b>：啞唬 對 叫爸爸 6-2-1，啞唬 {pw('啞唬')}，Bridges 一個人 33 分，三分 40 比 14，剩 27 對 27 場，籃板 1% 是唯一的啞炮；功夫 對 YUMA 5-4，功夫 {pw('功夫')}，剩 30 對 29 場，YUMA 補滿了場次、累計 315 分領先全聯盟，罰球 .727 和 38 次失誤把門關上。",
"<b>第 10 週實力排行（預估終值）</b>：閃身步 7.09 類衝上第一，功夫 6.27、TWCA 6.18、瑰骰 6.09 擠在後面。目前累計最高的是 TWCA 5.82，最低的是金融 2.41。YUMA 累計 5.05、預估終值 4.00，前面三天跑太快，後面沒有油。"],
"bcast":f"最近瘋傳一支貓影片：沙發左邊是 2026，倒數一結束，貓爬過去躺下，繼續滑手機。OH 就是那隻貓，先發照擺 Garland、White 兩個 O，得分 176 比 273，勝率 {P('OH')}，跨過去也一樣。金融也躺著，1-8，三分 14 顆並列墊底，勝率 {P('金融')}。真的爬起來的是 CBC，半天換進 Schröder 和 Caruso，勝率從前一版 2.7% 彈到 {P('CBC')}，對面的波波剛好 {P('波波')}，今晚誰都別睡。TWCA 也從前一版 11.5% 回到 {P('TWCA')}，因為瑰骰的 Cooper Flagg 手臂標 Q，換對手失眠。YUMA 靠 Brown、Maxey 合計 70 分，得分全聯盟第一，勝率 {P('YUMA')}，煙火很大，獎品沒有。",
"lede":"第 10 週（12/28–1/3）打完三個比賽日，這是 2026 年最後一版。最上面是今日前 10、六組即時勝率和自由配對，往下是傷兵、給各隊的建議、陣容與球員、異動評比，再來是最佳 GM 和每週走勢；球員名字都能點，會跳出球員卡。歷史分析各區算到第 9 週，下週一換週再更新。"})
w('text_mv1231.json',{"w1":{
"波波":["Dunn 搬進來，跟走掉的 Dunn 不熟","+3.3，回到第一。12/31 早上用 Ryan Dunn 換下 Julian Strawther，首戰 3 投 1 中 3 分，−5.8，開場很安靜。Nic Claxton 第二場 7 分 12 籃板，兩場平均 −0.5，這週最值錢的一筆。Isaac Okoro 走後三場 −7.3 繼續當功臣。得分、助攻各 +0.8，阻攻、失誤各 −0.5。"],
"唐粉":["Holland 十一分報到，Hayes 先看醫生","+2.5。Ronald Holland II 首戰 11 分 6 籃板，9 投 4 中，−2.9，比前任 Cameron Johnson 有存在感。Jaxson Hayes 進門當天就因為膝蓋沒上，標 Q 坐在中鋒格等 1/1。抄截 +1.9、助攻 +0.8，三分 −1.0。"],
"TWCA":["Barlow 填第三個洞，填得很淺","+2.1，從第一滑到第三。Dominick Barlow 12/31 早上進門，29 分鐘只出手 4 次、5 分，−5.5。Gui Santos 離隊後一場 −0.8，比在這裡打得好，扣分就從這裡來。阻攻 +3.0 還是招牌，罰球 −2.1。Will Riley 已經躺進 IL，還是零場。"],
"YUMA":["Smart 兩天就退，Raynaud 接鐵飯碗","+1.1。Marcus Smart 兩場平均 −1.2，表現其實及格，12/31 下午照樣請走，換 Maxime Raynaud 進來，今晚首發 Util。這隊的試用期不看成績。抄截 +3.8、阻攻 +1.5，FG% −2.5、得分 −1.1。"],
"啞唬":["Merrill 打包走人，Nurkić 直接住院","+0.7。12/31 下午放掉三分手 Sam Merrill，從 waiver 領回 Jusuf Nurkić，他的腳還標 O，直接進 IL，這叫預購。Ja'Kobe Walter 走後一場 −3.4，Jamison Battle 兩場 −6.6，退貨眼光很穩。抄截 +1.3、三分 +1.0，籃板 −0.7。"],
"CBC":["Schröder、Caruso 半天到貨","+0.4。12/30 深夜到 12/31 早上連換兩個：Dennis Schröder 頂 De'Andre Hunter、Alex Caruso 頂 Derrick Jones Jr.，兩位今晚同時先發。Collin Gillespie 第二場 19 分、三分 3 顆，兩場拉到 −2.3。失誤 +3.0，助攻 −3.2，新來的控衛就是為了這個數字。"],
"金融":["兩進兩出，錢沒少人也沒變好","−0.8，翻黑為紅。Trey Lyles 還是那一場 −4.3，昨天又沒比賽。放掉的 Luguentz Dort −7.4、Tobias Harris 兩場 −2.9，丟的眼光比撿的好。FG% +1.7，罰球、籃板各 −1.1。本週加入還有三次沒用，財政紀律優良。"],
"功夫":["四進四出，全體原地不動","−1.7，跟前一版同一個數字，因為 Christian Braun 和 Tobias Harris 昨天都沒比賽，今晚一起先發。Max Strus 那場 −8.3 還沒過期。罰球 +2.3 是唯一亮點，FG% −1.8、抄截 −0.9。想翻身就看今晚這兩位。"],
"叫爸爸":["Robinson 三抄截自救，Z 還在","−4.3，從 −6.1 收斂一點。Mitchell Robinson 昨天一次罰球都沒碰，6 籃板 3 抄截，三場平均縮到 −8.1，原來不罰球就是最好的罰球。Pelle Larsson −5.0、Kevin Porter Jr. −8.0 今晚都先發。抄截 +3.0，罰球 −3.6。"],
"閃身步":["一筆交換，連續兩版墊底","−6.7。Precious Achiuwa 兩場 −4.9 沒有新進度，Christian Braun 離隊三場 +1.8 也沒有。這張卡本週只有一進一出，剛好兩筆都錯。FG% −2.5、三分 −2.0。預估終值全聯盟第一，所以大概也沒人在意。"]},
"titles":{"w2":{
"YUMA":"Hauser 走後四場 −8.5，墊出黑字","CBC":"八進八出，McConnell 走得最值","金融":"Dort 自由那晚 +12.1，全隊沉默","唐粉":"Collins 四場 −4.4，現在領病假","啞唬":"三分 +1.3，抄截 −0.5 找零","TWCA":"Larsson 三場 −4.7，已經轉手","波波":"Champagnie 五場 −3.4，椅子有溫度","叫爸爸":"Aldama 兩場 −7.9，黑底有他一份","功夫":"LaRavia 三場 −6.3，Z 的主筆","閃身步":"McCollum 一場 −12.9，回來再說"},
"w4":{
"瑰骰":"Poole 走後十場 −7.7，神來一丟","金融":"Lyles、Vučević 都還沒把錢賺回來","YUMA":"三分、抄截各 +0.7，回收有成","CBC":"十三進十三出，不賺不甘心","啞唬":"三分 +1.2 請客，阻攻 −0.7 買單","TWCA":"十二進十二出，罰球 −0.8 收尾","閃身步":"Goodwin 只試一場，隔天就退","波波":"抄截 −0.7，補丁打在別的地方","功夫":"三分、抄截一起漏，十四次沒堵住","叫爸爸":"差 0.1 掉進 F，站得很驚險","唐粉":"八進七出，籃板 −0.7 帶頭往下"},
"all":{
"瑰骰":"十隊加入三十次以上，第一名十三次","波波":"助攻多 0.9，最會挑傳球的","金融":"得分、籃板都補到，球順便送人","OH":"十一月之後沒再加人，照樣第四","啞唬":"第三十九次加入，手氣 +1.3","YUMA":"退貨之王，留下 +1.1","功夫":"罰球、三分各 +0.4，Braun 補一腳","唐粉":"抄截 +0.6 守成，Dunn 已離職","TWCA":"籃板 +0.6，失誤 −0.5 抵掉","CBC":"籃板 +0.5，忙了十週的零用錢","閃身步":"得分 +0.3 是最大的那塊餅乾","叫爸爸":"−0.1，離及格一個 Robinson"}}})
w('text_inj1231.json',{
"intro":"從 Yahoo 本季排名裡挑出有傷病標記（O、Q、D、P、OFS）的 NBA 球員，不論有沒有人持有，取排名前 40。歸隊時間對照三個來源：CBS Sports 和 ESPN（Rotowire），兩個都是 12/31 晚上直接讀網站當下的頁面；再加上 12/31 比賽的 NBA 官方傷病報告（美東早上 7:15 那份，今天 9 場，鵜鶘、尼克、太陽還沒繳）。CBS、ESPN 取較晚的日期，只寫 game-time decision 的看 ESPN 寫的下一個比賽日；官方報告列 12/31 缺陣的，最快算到 1/1；寫到下個賽季的標成本季報銷。長條從 12/31 畫到 1/29，顏色分第 10 週（12/28–1/3）、第 11 週（1/4–1/10）和更晚。",
"hl":[
"<b>Cooper Flagg 手臂標 Q</b>（瑰骰）：前天才 39 分大三元，今天沒有比賽，1/1 那場賽前才知道。他是本季 Yahoo 排名第 2，這一組現在是五五波，全聯盟都在看他的手臂。",
"<b>Curry 膝蓋最快 1/2</b>（啞唬）：Kerr 說是 day-to-day，週六打籃網有機會，標記從 O 變 Q。Franz Wagner 腳踝官方列 Out，延到 1/3。新來的 Nurkić 腳傷標 O，IL 三格全滿。",
"<b>1/1 前要確認的先發</b>：LeBron 背（波波）、Edgecombe 背、Hayes 膝（唐粉）、Eason 大腿（瑰骰）都標 Q，還排在先發。Kyshawn George 鼠蹊已經升級成 O，還站在波波的 F。",
"<b>OH 的病房又加床</b>：Holmgren 膝蓋從前一版的 1/2 延到 1/7，White 1/7、Washington 和 Peterson 1/4，Garland 今晚官方列 questionable。Davis 的交易還沒走完，最快 1/2 才能替勇士上場（波波）。"]})
w('text_adv1231.json',{
"fa_intro":"可撿名單（近 7 天至少 2 場、近 14 天至少 4 場才算有資料，標 O 或本季報銷的不列）：唯一的正數是 Kris Dunn +1.5，1/2 清空，想要的先設鬧鐘。現在就能拿的第一名是 Reed Sheppard −0.5，昨天 4 抄截 2 阻攻還在自由市場。再來是 Carter Bryant −0.8、Caleb Martin −1.5、Max Strus −1.6、Santi Aldama −1.8。Sam Merrill −1.4 剛被放掉，等 1/3。Svi Mykhailiuk 三分 7 顆很好看，近 14 天平均沒有進前面，看完鼓掌就好。",
"cards":{
"TWCA":[f"失誤第 11、FG% 第 8、助攻第 5。對瑰骰 {A['TWCA']['pw']:.1f}%，一天前是 11.5%，會排陣差這麼多。",V('Robert Williams III')+" FG% +2.4、失誤 +1.4，助攻 −1.3。waiver 已經清空沒人領，本週加入只剩一次，這一發要不要打，自己想好。","Dominick Barlow（近 14 天 −3.2、本季 −2.5）今天沒比賽還站 Util；Brayden Burries +0.5 和 Kingston Flemings +0.6 是公式看本季點名的，今晚都先發，不要動。"],
"波波":[f"抄截、阻攻都是第 8，FT% 第 7。對 CBC {A['波波']['pw']:.1f}%，3-6 落後還是半條命，厲害。",V('Kris Dunn')+" 抄截 +5.9，阻攻 −0.7、FT% −0.1。隊上剛來一個姓 Dunn 的，再湊一個就能開分店，本週加入還剩兩次。","Ryan Dunn（近 14 天 −4.9、本季 −6.6）今晚先發 Util，這數字需要一點信仰；Nic Claxton −3.4 今天沒比賽；Tre Jones −1.8 昨天 13 分 6 助攻，留。"],
"閃身步":[f"助攻第 8，FG%、得分都是第 5。對金融 {A['閃身步']['pw']:.1f}%，預估贏 7.3 類，這篇建議可以跳過。",V('Santi Aldama')+" FG% +0.8，助攻 −0.3、得分 −0.4。本週四次加入一次沒用，對手已經放棄，用不用都行。","Egor Dëmin（近 14 天 −3.6、本季 −4.5）今晚照樣 Util，信任感天花板；Precious Achiuwa −2.2 先發 PF；Jakob Poeltl −1.9 昨天 14 投 9 中，別手滑。"],
"CBC":[f"三分、得分都是第 12，籃板第 11。對波波 {A['CBC']['pw']:.1f}%，昨天還在幫你寫輓聯，抱歉。",V('Max Strus')+" 三分 +1.0、籃板 +0.1，得分 −0.6。本週加入只剩一次，五五波的時候一顆三分都是錢。","Derik Queen（近 14 天 −4.1、本季 −2.2）昨天 15 分 10 籃板 6 助攻，剛證明自己；Kelly Oubre Jr. −3.7 今晚先發 F；Dennis Schröder −2.5 剛進門，助攻就靠他。"],
"啞唬":[f"阻攻第 11、籃板第 10、失誤第 7。對叫爸爸 {A['啞唬']['pw']:.1f}%，勝負已定，剩下的是整理房間。",V('Zach Edey')+" 阻攻 +2.7、失誤 +0.8、籃板 +0.5。連續三版推薦同一個人，結果先領了一位躺 IL 的，本週加入剩一次。Gafford 今天沒比賽，禁區很冷清。","Evan Mobley（近 14 天 −4.0、本季 −1.2）低潮，今晚先發，繼續忍；Keyonte George −1.7 昨天 11 助攻配 12 投 3 中；Zaccharie Risacher −1.4 有起色。"],
"唐粉":[f"失誤第 10，FT%、得分都是第 8。對 OH {A['唐粉']['pw']:.1f}%，45 次失誤全聯盟最多，還是穩贏。",V('Luguentz Dort')+" FT% +1.6、失誤 +1.3，得分 −0.6。waiver 過了沒人要，直接撿，專治 Booker 那 7 次失誤。","Cameron Boozer（近 14 天 −8.3、本季 −0.9）今天坐板凳喘口氣；Ronald Holland II −4.4 沒比賽也站 Util；Josh Giddey −4.2 昨天 10 投 2 中，也站在 Util。"],
"瑰骰":[f"FT% 第 10，三分、失誤都是第 8。對 TWCA {A['瑰骰']['pw']:.1f}%，前一版 88.5%，跨年前少了一大截安全感。",V('Luguentz Dort')+" FT% +1.6、失誤 +1.3、三分 +0.2，三項全中，而且今天起不用排隊。五五波還不動手，那就是真的不想動。","Brice Sensabaugh（近 14 天 −5.1、本季 −3.6）昨天 14 投 4 中，坐下了；Quentin Grimes −4.0 今晚先發 F；Jeremiah Fears −3.1 昨天 10 投 4 中還是先發 PG。"],
"功夫":[f"FG% 第 11、失誤第 9、籃板第 8。對 YUMA {A['功夫']['pw']:.1f}%，場次紅利沒了還是壓著打，名副其實。",V('Robert Williams III')+" FG% +2.4、失誤 +1.4、籃板 +0.6。前一版要等 waiver，今天不用等了，本週還有兩次加入，理由已經幫你用完。","Ivica Zubac（近 14 天 −3.4、本季 −3.0）今晚先發中鋒，至少籃板會來；Tobias Harris −1.6 今晚先發 PF，第二次面試。"],
"金融":[f"FG%、FT%、失誤都是第 12。對閃身步 {A['金融']['pw']:.1f}%，三個墊底，剛好一條龍服務。",V('Robert Williams III')+" FG% +2.4、失誤 +1.4，FT% −0.9。補兩個賠一個，本週還有三次加入，省下來也不能跨年。","Trey Lyles（近 14 天 −6.0、本季 −5.8）今晚先發 Util，數字很勇敢；Deni Avdija −5.9 剛打完 34 分就沒比賽；Rudy Gobert −4.4 今晚回到中鋒。"],
"YUMA":[f"三分、阻攻都是第 10，FG% 第 9。對功夫 {A['YUMA']['pw']:.1f}%，Brown 和 Maxey 合計 70 分，還是只值這個數字。",V('Zach Edey')+" 阻攻 +2.7、FG% +1.1，三分 −1.6。剛領了一個中鋒 Raynaud，近 14 天每場阻攻 0.2，好像領錯人了，本週還有兩次可以改。","Jaren Jackson Jr.（近 14 天 −6.8、本季 −4.0）今天坐板凳，坐得有道理；Maxime Raynaud −6.6 才剛進門；RJ Barrett −5.3 昨天 35 分，誰敢放。"],
"叫爸爸":[f"FT%、抄截都是第 11，得分第 10。對啞唬 {A['叫爸爸']['pw']:.1f}%，九類裡籃板 99%，那是你唯一的煙火。",V('Kris Dunn')+" 抄截 +5.9，FT% −0.1、得分 −1.8。抄截最後一段班車 1/2 開，本週加入還有兩次，不要睡過站。","Bennett Stirtz（近 14 天 −5.0、本季 −4.8）今晚又是先發 PG；Pelle Larsson −4.7 先發 SG；Wendell Carter Jr. −4.6 本季 −1.6，再等等。"],
"OH":[f"籃板、助攻、抄截都是第 12。對唐粉 {A['OH']['pw']:.1f}%，三個墊底一字排開，像在拍團體照。",V('Kris Dunn')+" 抄截 +5.9、助攻 +0.2，籃板 −0.9。本季上一次加人是第 3 週，新年願望可以從按下加入開始。","Dejounte Murray（近 14 天 −4.5、本季 −2.8）昨天 9 投 2 中；Brandon Ingram −4.2 今晚先發 SG；Tristan da Silva −3.6 又站回 SF，忘性很好。"]}})
o=json.load(open('gen/text_gm1230.json'))
i2=o['intro'].replace('第 10 週算到 12/30','第 10 週算到 12/31'); assert '12/31' in i2
w('text_gm1231.json',{"intro":i2,
"sty":{
"TWCA":["排好陣型的第一名，沒什麼好酸",f"{h('TWCA')}先發沒有傷兵，紀律從前一版 83 補到 {c['TWCA'][4]}，陣容 {c['TWCA'][2]}。Riley 終於搬進 IL，加入次數來到 {G['TWCA']['n']}。唯一能挑的是異動 {c['TWCA'][3]}，撿來的人平均留不到一週，像民宿。"],
"波波":["Davis 不算數，陣容分當場縮水",f"{h('波波')}Davis 近 14 天剩 3 場，不列入計算，陣容從前一版 66 掉到 {c['波波'][2]}。Kyshawn George 標 O、LeBron 標 Q 都站先發，紀律只剩 {c['波波'][4]}。戰績 {c['波波'][0]}、實力 {c['波波'][1]} 的老本還厚，先吃著。"],
"瑰骰":["不撿人、不排人，分數自己滑",f"{h('瑰骰')}異動 {c['瑰骰'][3]} 還是滿分，陣容 {c['瑰骰'][2]} 讓出第一。Eason 標 Q 還在 Util，紀律 {c['瑰骰'][4]}，IL 裡 Scheierman 沒有標記，昨天上場 26 分鐘。沒動的好處是不會犯錯，壞處也是。"],
"閃身步":["陣容奪冠，差一點踢下第三名",f"{h('閃身步')}陣容 {c['閃身步'][2]}、紀律 {c['閃身步'][4]}，雙滿分，離瑰骰剩 1.1 分。異動 {c['閃身步'][3]} 是全身唯一的贅肉。本季 {G['閃身步']['n']} 次加入，這週一次都沒用，難得安分。"],
"啞唬":["Bridges 單場 33 分，陣容跳兩階",f"{h('啞唬')}陣容從前一版 56 跳到 {c['啞唬'][2]}，Dončić 和 Bridges 一人一腳。紀律 {c['啞唬'][4]}，IL 三格塞滿。本季第 {G['啞唬']['n']} 次加入，全聯盟最多，這次買的是還在養傷的中鋒。"],
"功夫":["Joe、Smith 一起開火，陣容往上爬",f"{h('功夫')}Isaiah Joe 20 分、Jabari Smith Jr. 28 分，陣容從前一版 58 升到 {c['功夫'][2]}。實力 {c['功夫'][1]} 對戰績 {c['功夫'][0]} 的冤案還在排審。紀律 {c['功夫'][4]}，異動 {c['功夫'][3]}，本季 {G['功夫']['n']} 次加入。"],
"CBC":["半天換兩人，總分多九分",f"{h('CBC')}陣容從前一版 19 翻到 {c['CBC'][2]}，先發的 Q 全部清掉，紀律 {c['CBC'][4]}。這版進步最多的就是這裡。戰績 {c['CBC'][0]}、實力 {c['CBC'][1]}，本季 {G['CBC']['n']} 次加入，本週剩最後一張票。"],
"唐粉":["先發兩個 Q，紀律換陣容",f"{h('唐粉')}Edgecombe、Hayes 標 Q 都在先發，紀律從滿分掉到 {c['唐粉'][4]}，被 CBC 從旁邊開過去。陣容 {c['唐粉'][2]} 小漲，異動 {c['唐粉'][3]}。第一版考績出爐：Holland 及格，Hayes 缺考。"],
"金融":["Hachimura 生病還先發，模範生破功",f"{h('金融')}Hachimura 官方列 Out，人還站 SF，紀律從滿分變 {c['金融'][4]}。陣容 {c['金融'][2]}，已經連三版掛零。異動 {c['金融'][3]} 撐著門面，本季 {G['金融']['n']} 次加入，IL 裡 Barnes、Banchero、Durant 比先發還會打。"],
"YUMA":["紀律補滿，陣容摸到個位數",f"{h('YUMA')}Bey 進了 IL，紀律 {c['YUMA'][4]}。陣容 {c['YUMA'][2]}，前一版 3，這也算翻倍。實力還是 {c['YUMA'][1]}。本季第 {G['YUMA']['n']} 次加入，離全聯盟第一只差一次，這個冠軍很有希望。"],
"叫爸爸":["陣容翻倍，名次紋風不動",f"{h('叫爸爸')}陣容從前一版 16 升到 {c['叫爸爸'][2]}，Anunoby 25 分的功勞。異動 {c['叫爸爸'][3]}，紀律 {c['叫爸爸'][4]}，離 YUMA 只差 0.4 分。Duren 標記沒了、昨天拿 12 分 11 籃板，人還在 IL 裡。"],
"OH":["Towns 有交代，紀律零分沒有",f"{h('OH')}陣容從前一版 31 跳到 {c['OH'][2]}，Towns、Markkanen 撐起來的。先發的 O 換了一批，Garland 還在，White 又被叫回來站 Util，紀律 {c['OH'][4]}。戰績 {c['OH'][0]}、實力 {c['OH'][1]}，本季 {G['OH']['n']} 次加入，全聯盟最省。"]}})
k=json.load(open('gen/text_wk1230.json'))
k['method']['data']=re.sub(r'2026/12/30 \d\d:\d\d','2026/12/31 '+RT,k['method']['data']); assert '12/31' in k['method']['data']
k['notes'][4]=["8","先發格裡的 O 和 Q，和前一版一樣 8 個","O 有四個：OH 兩個（Garland、White），波波（Kyshawn George）、金融（Hachimura）各一個。Q 也是四個：唐粉兩個（Edgecombe、Hayes），波波（LeBron）、瑰骰（Eason）各一個。數量沒變，換了一批人躺，YUMA、TWCA、CBC 這版都清乾淨了。"]
w('text_wk1231.json',k)
b=json.load(open('gen/text1231.json'))['bcast']; print(len(b),[n for n in ID if b.count(n)>1])
open('gen/bcast.py','w').write('BCAST_I18N = {\n "en": '+json.dumps(f"Since 2023 the internet has been passing around a picture of a shaggy white bird with one promise: you will understand it in 2027. We have a few hours left, and here is what else nobody understands yet. CBC swapped in Schröder and Caruso within half a day and jumped from 2.7% in the previous version to {P('CBC')}; 波波 is at {P('波波')}, so that one is a coin standing on its edge. TWCA climbed from 11.5% in the previous version to {P('TWCA')} while 瑰骰 waits on Cooper Flagg's arm. YUMA leads the entire league in points behind 70 from Brown and Maxey, and its win probability is {P('YUMA')}. 金融 is down 1-8 with 14 threes, tied for fewest in the league, at {P('金融')}. OH still starts two players listed Out, trails 176 to 273 in points and sits at {P('OH')}. You will understand that lineup in 2027. Maybe.",ensure_ascii=False)+'\n}\n')
m=json.load(open('gen/memes.json')); e=m['edition']
if e['zh']!=['貓爬過去躺下']:
    m['used_zh']+=e['zh']; m['used_en']+=e['en']; m['edition']={'zh':['貓爬過去躺下'],'en':['understand it in 2027']}; json.dump(m,open('gen/memes.json','w'),ensure_ascii=False)
