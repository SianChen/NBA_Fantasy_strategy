# 每版怎麼做（給新對話）

使用者說「重產一次」＝照下面全部做完。先讀 RULES.md（所有規則和事故），再照這份做。回覆用繁體中文，精簡、直接、有數字。
需要：使用者的 Chrome（已登入 Yahoo、GoatCounter）、這個 repo 的推送權限。

## 安全
- Yahoo 只讀：不改陣容、不送出表單、不輸入密碼。一次一頁，不可平行（HTTP 999 限流）。
- 不向使用者要密碼、cookie、token。GoatCounter 頁面上的 email 不得外流。
- GoatCounter 分析頁是公開的：只在使用者發訊後 30 分鐘內更新。

## 位置
- 線上：https://sianchen.github.io/NBA_Fantasy_strategy/ （main 推到 gh-pages）
- 週報 artifact dd057021-4825-474c-bc77-47c9c863de22；分析頁 artifact 77c89017-4e5b-4c89-b5dc-001dc5ace470
- Yahoo 聯盟 https://basketball.fantasysports.yahoo.com/nba/67857 ，使用者的隊是「啞唬」（第 6 隊）

## 步驟（RAW＝今天台灣日期，DAYQ＝美國前一天）
1. **Yahoo**：在聯盟頁設 `window.__DAYQ='<DAYQ>'`，從 raw.githubusercontent 抓 tools/collect_full.js 執行。沒換日會自己停（台灣 16:00 換日，再等 15 分鐘）。完成後 `window.__sh(0)`…`__sh(5)`，每次用 get_page_text 存檔 → `python3 tools/xfer.py <json> data/raw/<RAW>`。
2. **傷兵**：CBS、ESPN 傷病頁執行 tools/inj_export.js → xfer。官方報告從 https://www.nba.com/players/injury-report 找最新 PDF，寫成 inj_off.tsv（名字<TAB>Out／Q／D／P）。
3. **整理**：從前一天的 raw 複製 sched_w10.txt、standings_yahoo.txt、w8_final.txt、w9_final.txt（換週要重抓）。依序跑 tools/normname.py、tools/fill_l7.py、gen/daycheck.py、`tools/day2log.py <RAW> <DAYQ>`。
4. **環境檔**：複製上一個 gen/envMMDD.sh 改日期；GM_PREV、VERIFY_PREV＝上一版 commit。
5. **數據**：`bash gen/build.sh data gen/envMMDD.sh`；`. gen/envMMDD.sh; python3 gen/remcheck.py; python3 tools/dev/dump.py`，再看 gen/facts_<RAW>.md。
6. **文字**：照 tools/dev/text/ 最新的 wr*.py 另寫一份，全部重寫、每句對過數據；梗先上網查，不可重複（gen/memes.json）。
7. **英文**：render 後 i18n/missing_en.tsv 是待翻句，照 tools/dev/tr/ 最新的 tr*.py 翻，`cd i18n && python3 i18n.py merge en <tsv>`。
8. **產出與檢查**：`bash gen/build.sh render gen/envMMDD.sh`，要看到「verify OK」，selftest 沒有「沒抓到」。再跑 tools/dev 的 ui.py、cards.py、w.py。
9. **上線前**：Yahoo 聯盟頁執行 tools/reread.js → `python3 tools/lineup_diff.py <json> <RAW>` 要差異 0。勝率變動 30 點以上，先比場次再解釋。
10. **上線**：commit，`git push github main main:gh-pages`，約 50 秒後用 `?nogc=1` 抓線上檔案比對 sha256（中英文各兩頁），再更新週報 artifact。
11. **GoatCounter**：分析頁執行 tools/gc_export.js（要貼進去，CSP 擋外部載入）→ gcdash/v<N>/pay.json → gcdash/build_data.py；頁面文字照 tools/gc_page.py 改；用 upload_asset＋db_write_files 更新。

## 待使用者決定
- 先發排 D 的紀律扣分（目前不扣，建議 0.75）；手機預設收合章節；是否保留英文版；戰力分級切法。
- Yahoo API 申請通過後，憑證只放 GitHub Secrets。
