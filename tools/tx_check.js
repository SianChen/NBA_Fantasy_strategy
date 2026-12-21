// 發布前最後一步（12/21 事故 9）：在 Yahoo 聯盟分頁執行，列出交易頁最新 5 筆的時間與內容。
// 和 data/raw/<RAW>/txraw.txt 第一行比；Yahoo 有比 txraw 更新的異動，就重抓（collect_full.js）再重產，不准直接發布。
(async () => {
  const r = await fetch('/nba/67857/transactions', { credentials: 'include' });
  const d = new DOMParser().parseFromString(await r.text(), 'text/html');
  return [...d.querySelectorAll('table tr')].map(x => x.textContent.replace(/\s+/g, ' ').trim()).filter(x => /\d{1,2}:\d\d [ap]m/.test(x)).slice(0, 5).join('\n');
})();
