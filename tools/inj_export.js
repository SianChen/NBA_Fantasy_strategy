// 傷病來源匯出（12/22）：在 Chrome 開 CBS 或 ESPN 傷病頁後執行，讀到的是即時頁面（WebFetch 只給幾小時到一天前的存檔）。
//   https://www.cbssports.com/nba/injuries/   → cbs_inj.txt   名字|守位|更新日|部位|狀態
//   https://www.espn.com/nba/injuries         → espn_inj.txt  名字|守位|預估歸隊|狀態|說明（第一段日期＝更新日）
// 執行後 body 變成 @@FILE 格式，用 get_page_text 存檔 → python3 tools/xfer.py <json> data/raw/<RAW>
(() => {
  const cbs = /cbssports/.test(location.hostname), o = [];
  document.querySelectorAll('tr').forEach(tr => {
    const c = [...tr.querySelectorAll('td')].map(x => ((x.querySelector('.CellPlayerName--long') || x).textContent).replace(/\s+/g, ' ').trim());
    if (c.length >= 5) o.push(c.slice(0, 5).join('|'));
  });
  const t = '---\n--- ¶ @@FILE ' + (cbs ? 'cbs_inj.txt' : 'espn_inj.txt') + ' ¶ # 讀取 ' + new Date().toISOString() + ' ¶ ' + o.join(' ¶ ') + ' ¶ @@END ';
  document.body.textContent = t + '.'.repeat(66000);
  return o.length;
})();
