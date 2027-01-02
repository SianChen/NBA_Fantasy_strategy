import json,re,os
exec(open('/home/claude/work/wr1226.py').read().split("w('text1226.json'")[0].replace("RT='18:08'","RT=os.environ.get('RT','17:30')").replace("RD='12/26 '","RD='1/2 '"))
c={t:G[t]['c'] for t in G}
P=lambda t:f"{A[t]['pw']:.1f}%"
FA_={x[0]:x[1:] for x in json.load(open('data/live_advice.json'))['fa_all']}
def V(n):
    v,own,g14=FA_[n][:3]; k='自由球員' if own=='自由球員' else 'waiver，'+re.search(r'（(.*?)）',own)[1]
    return f"{n}（{k}，近 14 天 {g14} 場、每場 {'+' if v>=0 else '−'}{abs(v):.1f}）"

w('text0102.json',{
"today_intro":"台灣 1/2 上午收工的是美國 1/1，6 場、134 人上場。Collin Murray-Boyles 15 投 11 中拿 28 分，這還不是重點，他一個人抄截 9 次、失誤 0 次，+28.5，把第二名的 Tyrese Maxey 甩開一倍以上。Paul George 33 分 8 籃板第三，賽中手臂有狀況先退場，賽後說沒事。全場最划算的是第八名 Marcus Sasser，20 分 5 抄截，人還在自由市場吹風。",
"w5_intro":RD+" 讀 Yahoo，第 10 週（12/28–1/3）打完五個比賽日，只剩今晚 10 場和明天 8 場，這是本週最後一版有懸念的戰報。剩餘場次照抄 Yahoo 對戰頁的 Remaining，它是拿今天排的先發名單推到整週。今天大家終於把人排好，只有 OH、唐粉各少算 1 場，其他十隊都對得上。每人每場預估＝每場價值前 13 人近 14 天場均占 60%、本季每場產量占 40%；近 14 天有打滿 4 場就算，不看現在有沒有標傷停。預估終值＝目前累計＋剩餘場次 × 每場預估，九類各用常態分布估勝負機率，再算贏 5 類以上的機率，就是卡片上的勝率（%）。",
"w5hl":[
f"<b>TWCA 對 瑰骰</b>（TWCA {pw('TWCA')}）：比分還是 4-5 落後，勝率卻翻了一倍，因為板凳上的主力全部叫起來了，本週總場次從 43 補到 49，剩 17 對 15 場。罰球、助攻、阻攻都是 100%，三分 96%，第五類看得分 54%，目前 476 比 490 還欠 14 分。瑰骰靠 Murray-Boyles 9 抄截把抄截鎖死，剩下的全壓在得分。今晚誰多投進一顆，誰就過好年。",
f"<b>金融 對 閃身步</b>（金融 {pw('金融')}）：兩天前 0.2%，昨天 18.0%，今天再往上爬一層。籃板 100%、助攻 100%、抄截 97% 已經收進金庫，失誤 66% 算第四類，差的那一類從得分 21%、FG% 18%、阻攻 15% 裡面挑。Aldama 第一天上班就 23 分 7 籃板，剩 14 對 14 場。閃身步先發還站著兩個 O，禮物擺在桌上。",
f"<b>CBC 對 波波</b>（CBC {pw('CBC')}）：5-3-1，籃板 141 比 141 打成平手。LeBron 17 分 11 籃板 11 助攻、Harper 21 分 9 籃板 12 助攻，兩個人加起來救了助攻，沒救到命中率，FG% .441 對 .467。三分 100%、罰球 98%、抄截 90% 都在 CBC 這邊，剩 16 對 15 場，帳面上已經可以開始打包。",
f"<b>功夫 對 YUMA</b>（功夫 {pw('功夫')}）：YUMA 一個晚上 135 分，Brown 30 分、Maxey 28 分、Barrett 25 分，累計 500 分排第二，偏偏第一名 521 分就坐在對面。三分 60 比 40、助攻 115 比 112 都輸，剩 16 對 15 場，煙火很好看，帳單也很好看。",
f"<b>兩組只差蓋章</b>：啞唬 對 叫爸爸 7-2，啞唬 {pw('啞唬')}，Herro 35 分、三分 6 顆，叫爸爸罰球 .678 全聯盟最低，剩 16 對 15 場；OH 對 唐粉 2-7，OH {pw('OH')}，剩 9 對 13 場，全隊昨天 49 分，FG%、得分、籃板、助攻、抄截五項本週都是最後一名。",
"<b>第 10 週實力排行（預估終值）</b>：TWCA 6.82 類守住第一，瑰骰 6.55、功夫 6.36 照舊跟在後面。啞唬 5.36 爬到第四，金融 4.82 第五，閃身步 4.55 從第四掉到第六。OH 2.00 墊底，目前累計 2.27 也是最後一名，前後一致，品牌形象很穩。"],
"bcast":f"Threads 這兩天被假帳號洗版：自稱蛋糕店老闆女兒，問「有大安的在地人嗎」，馬上被抓包，照片裡的蛋糕根本不是那家的。本週對戰也要對照片。瑰骰 5-4 領先，看起來很甜，Murray-Boyles 還一個人 9 抄截，勝率卻只有 {P('瑰骰')}；真正的老闆是 TWCA，先發排好，從前一版 32.0% 跳到 {P('TWCA')}。金融說自己還有機會，這次是真的，籃板、助攻、抄截都快鎖死，{P('金融')}，連兩版往上爬。波波端出 LeBron 大三元，賣相滿分，勝率 {P('波波')}，對面的 CBC {P('CBC')}。YUMA 一晚 135 分，也只拿到 {P('YUMA')}。OH 先發掛著四個 O，{P('OH')}，這家店根本沒開門。",
"lede":"第 10 週（12/28–1/3）打完五個比賽日，只剩今晚和明天。最上面是今日前 10、六組即時勝率和自由配對，往下是傷兵、給各隊的建議、陣容與球員、異動評比，再來是最佳 GM 和每週走勢；球員名字都能點，會跳出球員卡。歷史分析各區算到第 9 週，下一次換週一起更新。"})
w('text_mv0102.json',{"w1":{
"瑰骰":["Dort 還沒開工，先領全聯盟第一名","+6.0，全聯盟最高。1/1 晚上一口氣放掉 Baylor Scheierman 和 Brice Sensabaugh，兩個離隊首戰 −8.3、−3.6，分數就是這樣來的。換進來的 Luguentz Dort 還沒上場，不勞而獲的最高境界。得分 +1.6、阻攻 +1.3，失誤 −0.6。"],
"YUMA":["清倉兩個，只進一個","+5.4。1/2 下午放掉 Donte DiVincenzo 和 Obi Toppin，換 Kenrich Williams 進來，三個人都還沒打，分數先靠 Jerami Grant 走後那場 −8.8 撐著。抄截 +4.1、FG% +1.6，FT% −0.9。本週加入剩一次。"],
"波波":["Bryant 第二天轉正，Murray 補位","+4.4。Carter Bryant 第二場 10 分 5 籃板，兩場平均拉到 −2.0。1/2 下午放掉輪休的 Julian Champagnie，撿 Keegan Murray，今晚就先發 PF，本週四次加入全部刷完。Ryan Kalkbrenner 走後兩場 −10.1 還在默默付薪水。助攻、FT% 各 +0.9，失誤 −0.9。"],
"金融":["Aldama 首戰 23 分，監委露出微笑","+3.8，從前一版 −2.0 整個翻過來。Santi Aldama 元旦下午進門，隔天早上就交出 23 分 7 籃板 5 助攻，+7.4，是這週單筆最好的加入。Trey Lyles 走後還沒比賽。FG% +3.2、助攻 +1.6，FT% −1.6。"],
"功夫":["Sheppard 十小時，創下最短年資","+2.3。1/2 早上七點多撿 Reed Sheppard，當場 −9.2，下午五點就請他離開，連同 Tobias Harris 一起打包，De'Aaron Fox 也放掉了。本週四次加入用光。撐住分數的是 Christian Braun 兩場 +6.3。FT% +1.8，籃板 −1.0。"],
"啞唬":["Risacher 九投七中，回收成功","+1.8。Zaccharie Risacher 昨天 15 分 7 籃板 2 抄截，兩場平均 +1.7，撿來的人有在工作的感覺真好。Jusuf Nurkić 繼續躺 IL，還是零場。Naji Marshall 走後兩場 −2.5，Ja'Kobe Walter −2.5，都沒有回頭的理由。抄截 +2.1，FT%、助攻各 −0.5。"],
"TWCA":["Barlow 兩天下班，Edey 走馬上任","+0.8。Dominick Barlow 兩場平均 −5.9，1/2 下午被 Zach Edey 換掉，本週四次加入用完，沒有後悔的額度了。Scoot Henderson 走後那場 −12.7 仍是最會省錢的一筆。阻攻 +2.2、助攻 +1.0，FG% −0.9。"],
"叫爸爸":["Porter 又 20 分，罰球六罰二中","+0.4，終於看到正號。Kevin Porter Jr. 昨天 20 分 5 助攻 3 抄截，三場平均 −2.4，可惜罰球線像在丟保齡球。Pelle Larsson 兩場 −6.8 沒有新進度，今晚先發。抄截 +1.7、助攻 +1.3，FT% −2.9。"],
"閃身步":["Achiuwa 離場，Williams 排到先發","0.0，帳面全新。Precious Achiuwa 1/1 下午放掉，Brandon Williams 進來，兩個人都還沒比賽，一格分數都沒有。今晚 Williams 直接先發 PG，禮遇很高。這週第一次用掉加入額度，還剩三次。"],
"CBC":["Strus 首戰 12 投 4 中，品管又出事","−0.4。Max Strus 1/1 下午換掉 Collin Gillespie，第一場 9 分 7 籃板、12 投 4 中，−8.5。Alex Caruso −7.7、Dennis Schröder −5.0 也都在排隊等退款。本週四次加入全用完，請愛惜現有人員。三分 +1.5、失誤 +1.4，助攻 −2.5。"],
"唐粉":["Holland 八投四中，Hayes 仍缺席","−10.8，連兩版的 Z。Ronald Holland II 昨天 11 分 6 助攻，兩場平均 −2.3，已經盡力。Jaxson Hayes 膝蓋標 Q，進門到現在還是零場。Cameron Johnson 那場 +11.0 和 Kris Dunn 的 +6.1 都還掛在牆上。抄截 −3.8、失誤 −2.5。"]},
"titles":{"w2":{
"瑰骰":"Scheierman 走後那場 −8.3，神算","波波":"九進八出，Dunn 一天也算一天","YUMA":"DiVincenzo 三場 −5.5，今天退貨","啞唬":"Battle 走後三場 −7.0，眼光加分","金融":"Vučević 六場 −0.3，穩如公務員","唐粉":"Stewart 走後五場 −1.7，小確幸","CBC":"Strus 一場 −8.5，剛開箱就破","TWCA":"抄截 −2.6，破洞越補越大","功夫":"早上報到、下午離職，−1.9","叫爸爸":"把 Aldama 送人，三場 +3.6","閃身步":"Dëmin 五場 −6.6，卻一直先發"},
"w4":{
"瑰骰":"五進五出，籃板 +0.8 領獎","金融":"Lyles 兩場 −6.2，已成往事","YUMA":"十四進十六出，出口比較大","啞唬":"二十四次搬家，賺到 +0.9","CBC":"抄截 +0.5，付得起房租","功夫":"加入十六次，淨賺 +0.3","波波":"抄截 −0.5，撿了十四個人","TWCA":"FT% −0.6 掉隊，助攻扛著","閃身步":"McCollum 兩場 −10.7，還在先發","叫爸爸":"Stirtz 六場 −5.3，繼續先發","唐粉":"Johnson 一場 +11.0，成了傷疤"},
"all":{
"瑰骰":"抄截 +1.4，光靠手快就第一","波波":"得分 +0.6、三分 +0.5，薄利多銷","金融":"籃板、抄截各 +0.8，監理有成","啞唬":"助攻 0.0，抄截 +0.6 補刀","OH":"Butler 還沒打過，照樣正分","功夫":"失誤 −0.5，進帳都拿去賠","YUMA":"得分、籃板各 +0.4，剛好溫飽","唐粉":"FG% −0.5，用抄截補貼","TWCA":"三十二次加入，籃板最賺","CBC":"得分 +0.3、失誤 −0.4，左右互打","閃身步":"助攻 +0.1，樣樣都一點點","叫爸爸":"三十五次加入，賺到零頭"}}})
w('text_inj0102.json',{
"intro":"從 Yahoo 本季排名裡挑出有傷病標記（O、Q、D、P、OFS）的 NBA 球員，不論有沒有人持有，取排名前 40。歸隊時間對照三個來源：CBS Sports 和 ESPN（Rotowire），兩個都是 1/2 傍晚直接讀網站當下的頁面；再加上 1/2 比賽的 NBA 官方傷病報告（美東凌晨 4:15 那份，今天 10 場，獨行俠、爵士、塞爾提克還沒繳）。CBS、ESPN 取較晚的日期，只寫 game-time decision 的看 ESPN 寫的下一個比賽日；官方報告列 1/2 缺陣的，最快算到 1/3；寫到下個賽季的標成本季報銷。長條從 1/2 畫到 1/31，顏色分第 10 週（12/28–1/3）、第 11 週（1/4–1/10）和更晚。",
"hl":[
"<b>Curry 今晚有望回來</b>（啞唬）：膝蓋官方列 probable，已經排進 Util。Gafford 膝蓋和 Morant 生病都還是 Q，也都站在先發；Paul Reed 昨天只打 6 分鐘，頭部受傷退場，最快 1/3。",
"<b>Flagg、George 都要看手臂</b>：Flagg（瑰骰）昨天缺陣，今天標 Q 站 G；George（TWCA）昨天 33 分後手臂不適退場，自己說沒事，今天也標 Q 站 SF。這一組只差一類，兩條手臂可能決定勝負。",
"<b>Kris Dunn 被聯盟禁賽</b>（自由球員）：官方報告寫的是 League suspension，不是受傷，最快 1/3。前一版推薦兩隊搶他，這筆帳算在我頭上。",
"<b>OH 先發四個 O</b>：Peterson 1/4、Washington 1/4、White 1/7，連 Garland 也掛 O。閃身步先發也有兩個：Brooks 膝蓋、Jalen Smith 小腿（最快 1/4）。Ace Bailey 髖、Kessler 生病、Tatum 輪休全是 Q，全在功夫先發。"]})
w('text_adv0102.json',{
"fa_intro":"可撿名單（近 7 天至少 2 場、近 14 天至少 4 場才算有資料，標 O 或本季報銷的不列）：這版沒有正數，最好的是 Caleb Martin −0.2，標 Q。剛被丟出來的比較熱鬧：Obi Toppin −1.1（1/5 清空）、Collin Gillespie −1.2（1/4 清空）、Sam Merrill −1.4（1/3 清空）、Tobias Harris −1.8（1/5 清空）。不用排隊的還有 Matisse Thybulle −1.4、Cameron Johnson −2.1。本週只剩兩天，已經有四隊額度用完，可以開始替下週做功課。",
"cards":{
"TWCA":[f"失誤第 11、FT% 第 7、FG% 第 5。對瑰骰 {A['TWCA']['pw']:.1f}%，前一版 32.0%，光是叫板凳起床就值三十幾個百分點。",V('Obi Toppin')+" 失誤 +1.7、FG% +1.7、FT% +0.3，三項都補。本週四次加入已經刷完，記在下週第一筆。","Zach Edey（近 14 天 −3.5、本季 −3.0）剛進門，今天沒比賽；Brayden Burries −1.3 昨天 10 投 2 中；Kingston Flemings 0.0 今晚先發 G，是公式看本季點名的，留。"],
"波波":[f"三分、阻攻都是第 12，籃板第 10。對 CBC {A['波波']['pw']:.1f}%，大三元救不了命中率。",V('Caleb Martin')+" 阻攻 +1.1、三分 +0.7，籃板 −0.7。額度用光了，只能隔著玻璃看，週一再說。","Nic Claxton（近 14 天 −3.2、本季 −4.1）今晚先發 C；Tre Jones −2.0 站 Util；Klay Thompson −1.6 先發 G，三個都有比賽，今晚不要動。"],
"閃身步":[f"籃板第 11、助攻第 8、FG% 第 7。對金融 {A['閃身步']['pw']:.1f}%，前一版 82.0%，對手從背後一直靠近。",V('Robert Williams III')+" FG% +2.2、籃板 +0.6，助攻 −1.3。先發兩個 O 先換掉再說，本週還有三次加入，清倉趁現在。","Egor Dëmin（近 14 天 −3.3、本季 −4.0）今晚 Util；Brandon Williams −3.2 新人先發 PG；Brook Lopez +0.6 昨天 0 分，是本季數字點的名，留。"],
"CBC":[f"得分、助攻都是第 11，三分第 10。對波波 {A['CBC']['pw']:.1f}%，用這種攻擊力領先，防守教練加薪。",V('Sam Merrill')+" 三分 +1.8，助攻 −0.4、得分 −0.6。加入次數已經歸零，下週還想要再來排。","Jalen Green（近 14 天 −3.5、本季 −3.9）前天 7 次失誤，今晚先發 SG；Derik Queen −2.8 先發 C，前天 20 分；Kelly Oubre Jr. −2.7 先發 F。"],
"啞唬":[f"阻攻第 9、失誤第 8、籃板第 7。對叫爸爸 {A['啞唬']['pw']:.1f}%，火鍋 10 比 18，這類就當請對手吃飯。",V('Khaman Maluach')+" 阻攻 +2.1、失誤 +1.1、籃板 +0.4。今晚太陽有比賽，Gafford 標 Q、Reed 頭部受傷，中鋒真的缺人，最後一次加入可以用在這裡。","Zaccharie Risacher（近 14 天 −0.6、本季 −3.0）昨天 15 分，正在回溫；Kevin Huerter −0.6 昨天 14 分；Keyonte George −0.1，三個都快轉正，誰都不急著放。"],
"唐粉":[f"失誤第 10、抄截第 9、FG% 第 8。對 OH {A['唐粉']['pw']:.1f}%，唯一的懸念是罰球和失誤要輸多少。",V('Matisse Thybulle')+" 抄截 +5.2、失誤 +1.6，FG% −1.0。放走的 Dunn 被禁賽，抄截洞還在，本週還有兩次加入。","Cameron Boozer（近 14 天 −8.3、本季 −0.9）第三版坐板凳；Josh Giddey −5.1 背標 Q 站 Util；Ronald Holland II −4.0 昨天 11 分 6 助攻。"],
"瑰骰":[f"FT% 第 9、助攻第 7、三分第 6。對 TWCA {A['瑰骰']['pw']:.1f}%，5-4 領先卻是弱勢，這就是剩餘場次的長相。",V('Collin Gillespie')+" 三分 +1.1、FT% +1.0、助攻 +0.1。趕不上這週，週一清空剛好當下週開胃菜，本週還剩三次加入可以先用在別人身上。","Quentin Grimes（近 14 天 −3.5、本季 −3.1）今晚先發 F；Julius Randle −3.1 先發 PF；Luguentz Dort −2.4 剛來就站 Util，先給人家一場。"],
"功夫":[f"FG% 第 10、失誤第 9、籃板第 5。對 YUMA {A['功夫']['pw']:.1f}%，521 分全聯盟第一，丟球也丟得很豪邁。",V('Robert Williams III')+" FG% +2.2、失誤 +1.7、籃板 +0.6，連三版都是他。四次加入都花完了，Sheppard 那次特別貴。","Ivica Zubac（近 14 天 −4.3、本季 −3.0）今晚先發 C；Darius Acuff Jr. −2.5 先發 PG，前天 25 分，手感看緣分。"],
"金融":[f"FG%、FT%、失誤都是第 12。對閃身步 {A['金融']['pw']:.1f}%，三個墊底還追成這樣，統計學需要解釋一下。",V('Obi Toppin')+" FG% +1.7、失誤 +1.7、FT% +0.3，三個洞一起補，量身訂做。要等 1/5，這兩天先靠現有的人。","Deni Avdija（近 14 天 −5.4、本季 −1.0）今晚先發 SF；Rudy Gobert −2.4 先發 C，前天 20 分 16 籃板；Mikel Brown Jr. −2.2 先發 G。"],
"YUMA":[f"三分第 11，FT%、阻攻都是第 10。對功夫 {A['YUMA']['pw']:.1f}%，昨天 135 分打完，勝率還往下掉。",V('Caleb Martin')+" 阻攻 +1.1、FT% +0.8、三分 +0.7，連兩版同一個名字。本週最後一次加入，就差按一下。","Jaren Jackson Jr.（近 14 天 −7.0、本季 −4.2）今晚先發 C；Maxime Raynaud −6.1 站 Util；RJ Barrett −5.3 昨天 25 分，坐下休息而已。"],
"叫爸爸":[f"FT%、抄截都是第 11，得分第 10。對啞唬 {A['叫爸爸']['pw']:.1f}%，籃板 100% 和阻攻 98% 是最後的尊嚴。",V('Matisse Thybulle')+" 抄截 +5.2、FT% +0.1，得分 −2.1。Dunn 那班車停駛了，改搭這一班，本週還剩兩次加入。","Pelle Larsson（近 14 天 −5.8、本季 −3.0）今晚先發 SG；Bennett Stirtz −4.3 先發 PG；Charles Bassey −4.2 先發 C，三個一起上，祝順利。"],
"OH":[f"得分、籃板、助攻都是第 12。對唐粉 {A['OH']['pw']:.1f}%，剩 9 場，連翻盤的材料都不夠。",V('Baba Miller')+" 籃板 +0.6，得分 −0.6、助攻 −0.6。四次加入明天過期，隨便按一次都算今年的第一次。","Brandon Ingram（近 14 天 −5.8、本季 −4.0）昨天 8 分；Dejounte Murray −3.7 今晚先發 PG；Tristan da Silva −3.0 昨天 8 投 3 中。"]}})
o=json.load(open('gen/text_gm0101.json'))
i2=o['intro'].replace('第 10 週算到 1/1','第 10 週算到 1/2'); assert '1/2）' in i2
w('text_gm0102.json',{"intro":i2,
"sty":{
"TWCA":["手臂一條、感冒一個，第一名咳兩聲",f"{h('TWCA')}George 手臂、Porter Jr. 生病都標 Q 站先發，紀律從前一版 89 掉到 {c['TWCA'][4]}，陣容 {c['TWCA'][2]}，異動 {c['TWCA'][3]}。分數退了，勝率反而跳上來，這次排陣總算沒有漏人。本季 {G['TWCA']['n']} 次加入。"],
"波波":["LeBron 湊滿四場，陣容回血",f"{h('波波')}LeBron 近 14 天打滿 4 場，重新算進來，陣容從前一版 25 彈到 {c['波波'][2]}。異動 {c['波波'][3]}，紀律 {c['波波'][4]}，先發只剩 Jarrett Allen 一個 Q。離第一名 {float(G['TWCA']['s'])-float(G['波波']['s']):.1f} 分，輸球週還能追分，體質很好。"],
"瑰骰":["終於動手了，一次丟兩個",f"{h('瑰骰')}陣容、異動繼續雙 100，Murray-Boyles 一個晚上抵別人一週。Flagg 標 Q 站先發，紀律 {c['瑰骰'][4]}。停了一整週之後的第一次加入是 Dort，本季 {G['瑰骰']['n']} 次，還是全聯盟第二省。"],
"閃身步":["兩個 O 站先發，紀律被罰四十分",f"{h('閃身步')}Brooks、Jalen Smith 都標 O 還在先發，紀律從前一版 89 摔到 {c['閃身步'][4]}。陣容 {c['閃身步'][2]} 還是全聯盟第二好，異動 {c['閃身步'][3]} 原地不動。家裡有好料，冰箱門沒關。"],
"啞唬":["滿分紀律飛了，感冒惹的禍",f"{h('啞唬')}Morant 生病、Gafford 膝蓋都是 Q，紀律從滿分變 {c['啞唬'][4]}。陣容 {c['啞唬'][2]}、異動 {c['啞唬'][3]}，Herro 昨天 35 分也只夠補油錢。離第六名剩 {float(G['啞唬']['s'])-float(G['功夫']['s']):.1f} 分。"],
"功夫":["三個 Q 一起先發，賭性堅強",f"{h('功夫')}Tatum、Kessler、Bailey 三個 Q 全站先發，紀律只剩 {c['功夫'][4]}。陣容 {c['功夫'][2]}，異動 {c['功夫'][3]}。一天放三個人，本週額度也花完了，這叫斷捨離過頭。本季 {G['功夫']['n']} 次加入。"],
"CBC":["紀律滿分，退款名單變長",f"{h('CBC')}先發沒有半個傷兵，紀律 {c['CBC'][4]}。陣容 {c['CBC'][2]}，異動 {c['CBC'][3]}，這週新來的 Strus、Caruso、Schröder 首戰全是負的。勝率九成照樣輕鬆，可見隊友不用好，對手差就行。本季 {G['CBC']['n']} 次加入。"],
"唐粉":["Shamet 掛 D，三個 Q 陪他排排站",f"{h('唐粉')}Edgecombe、Hayes、Giddey 三個 Q 加 Shamet 一個 D 都在先發，紀律 {c['唐粉'][4]}，比前一版 44 已經算進步。陣容 {c['唐粉'][2]}，異動 {c['唐粉'][3]}。第八名的位子後面 {float(G['唐粉']['s'])-float(G['金融']['s']):.1f} 分有人在吹氣。"],
"金融":["滿分紀律加 Aldama，爬得有感",f"{h('金融')}紀律 {c['金融'][4]}，陣容 {c['金融'][2]}，異動 {c['金融'][3]}。把 Aldama 排進 Util 是這週最聰明的一步。IL 裡 Barnes、Banchero 最快 1/5 回來，到時候才是真正的監理升級。本季 {G['金融']['n']} 次加入。"],
"叫爸爸":["擠掉 YUMA，倒數第三快樂",f"{h('叫爸爸')}陣容從前一版 20 升到 {c['叫爸爸'][2]}，Embiid 26 分、Carter Jr. 三分 4 顆都有貢獻。紀律 {c['叫爸爸'][4]}，異動還是 {c['叫爸爸'][3]}。本週要輸了，名次卻往上，人生總有出口。"],
"YUMA":["昨晚 135 分，陣容分還是零",f"{h('YUMA')}陣容 {c['YUMA'][2]}、實力 {c['YUMA'][1]}，雙零連莊，紀律 {c['YUMA'][4]} 是唯一的遮羞布。異動 {c['YUMA'][3]}，本季 {G['YUMA']['n']} 次加入，和啞唬、功夫並列全聯盟最多。一晚爆發，評分系統表示沒看到。"],
"OH":["O 從三個變四個，願望沒有實現",f"{h('OH')}Peterson、Garland、Washington、White 全是 O，全在先發，紀律 {c['OH'][4]}。陣容 {c['OH'][2]} 贏過六隊，板凳上 Sarr、Ingram 今天剛好也沒比賽。本季 {G['OH']['n']} 次加入，不動如山。"]}})
k=json.load(open('gen/text_wk0101.json'))
k['method']['data']=re.sub(r'2027/01/01 \d\d:\d\d','2027/01/02 '+RT,k['method']['data']); assert '2027/01/02' in k['method']['data']
k['notes'][4]=["19","先發格裡的 O 和 Q，前一版是 14 個","O 有六個：OH 四個（Peterson、Garland、Washington、White），閃身步兩個（Brooks、Jalen Smith）。Q 有十三個：功夫三個（Tatum、Kessler、Bailey）、唐粉三個（Edgecombe、Hayes、Giddey）、TWCA 兩個（George、Porter Jr.）、啞唬兩個（Morant、Gafford），波波（Allen）、瑰骰（Flagg）、叫爸爸（Robinson）各一個。另外唐粉還有一個 D：Shamet。標 P 的（Curry、Larsson、Bey、Zion）大多會打，不算在內。"]
w('text_wk0102.json',k)
b=json.load(open('gen/text0102.json'))['bcast']; print(len(b),[n for n in ID if b.count(n)>1])
open('gen/bcast.py','w').write('BCAST_I18N = {\n "en": '+json.dumps(f"The internet has decided 2027 is the new 2017, so everybody is digging fidget spinners out of a drawer. TWCA opened the drawer and found something better, a full starting lineup, and went from 32.0% in the previous version to {P('TWCA')} while still trailing 4-5. 瑰骰 got nine steals from Murray-Boyles in one night and is somehow the underdog at {P('瑰骰')}. 金融 keeps spinning upward for a second straight version, now {P('金融')}, with rebounds, assists and steals almost locked. 波波 got a LeBron triple-double, very 2017, and sits at {P('波波')}; CBC is at {P('CBC')}. OH starts four players listed Out and is at {P('OH')}, which is not nostalgia, that is just the same lineup as last week.",ensure_ascii=False)+'\n}\n')
m=json.load(open('gen/memes.json')); e=m['edition']
if e['zh']!=['有大安的在地人嗎']:
    m['used_zh']+=e['zh']; m['used_en']+=e['en']; m['edition']={'zh':['有大安的在地人嗎'],'en':['2027 is the new 2017']}; json.dump(m,open('gen/memes.json','w'),ensure_ascii=False)
