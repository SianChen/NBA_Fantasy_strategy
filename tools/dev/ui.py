from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); er=[]
    for path in('fatool.html','en/fatool.html'):
        pg=b.new_page(viewport={'width':390,'height':800}); pg.on('pageerror',lambda e:er.append(str(e)))
        pg.goto('file:///home/claude/nba_fantasy_strategy/'+path+'?nogc=1',wait_until='domcontentloaded'); pg.wait_for_timeout(700)
        bad=0
        for t in range(1,13):
            for per in('7','14'):
                pg.select_option('#team',str(t)); pg.click(f'.seg button[data-p="{per}"]')
                bad+=pg.evaluate("()=>[...document.querySelectorAll('#plist .pk small')].filter(x=>/ · (O|OFS) · /.test(x.textContent)).length")
        print(path,'傷停',bad,pg.evaluate("()=>[document.querySelectorAll('#plist .pk').length,document.querySelectorAll('#sug .sg').length]"))
    print('err',er)
