GoatCounter 匯出（12/20 重建並存檔）
1. 開 https://fantasy-shit.goatcounter.com/?period-start=2026-12-02&period-end=<今天>，等卡片載入。
2. 用 javascript_tool 執行 tools/gc_export.js 的內容（先設 window.__GC_E='<今天>'）。產出 window.__pay：
   gc（gc_all.txt＋各日檔，日檔只留 /report、/fatool、select/fm、matrix）、rep（四個主頁每日＋每小時）、tot（每日總事件＋每小時）、env（來源／瀏覽器／系統／語言卡片文字）。
3. 輸出太短不會存檔：body 改成 '--- ' + JSON + '@@END ' + 30000 個 #，再 get_page_text，超過 50KB 會存到 /tmp/claude-tool-results/<id>/toolu_*.json；取 '{"gc"' 到 '@@END' 存成 gcdash/v<N>/pay.json。
4. 檢查 gc_all 總和 = tot 總和。
5. python3 gcdash/build_data.py gcdash/v<N>/pay.json gcdash/v<N-1>/pay.json gcdash/v<N> <最後一天> '<讀取時間>' '<上一版讀取時間>'
6. 更新公開分析頁（使用者發訊 30 分鐘內）：metrics／daily／hourly 三個 dataset＋頁面差異段落。
注意：頁面上有使用者 email，不可外流（改寫 body 前不要整頁讀文字）。
