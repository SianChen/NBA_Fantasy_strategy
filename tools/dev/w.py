from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); 
    for f in ('index.html','en/index.html'):
        g=b.new_context(viewport={'width':375,'height':667},is_mobile=True,has_touch=True).new_page(); g.goto('file:///home/claude/nba_fantasy_strategy/'+f+'?nogc=1',wait_until='domcontentloaded'); g.wait_for_timeout(2500)
        print(f,g.evaluate("""()=>{const o=[],s=new Set();let n=0;for(const e of document.querySelectorAll('.pl')){const k=e.dataset.p;if(s.has(k))continue;s.add(k);e.click();const q=document.querySelector('.plpop');if(q.hidden)e.click();n++;for(const t of q.querySelectorAll('.tw'))if(t.scrollWidth>t.clientWidth+1)o.push(k+':'+(t.scrollWidth-t.clientWidth));const r=q.getBoundingClientRect();if(r.left<0||r.right>375||r.bottom>667||r.top<0)o.push(k+' 出界')}return [n,o.length,o.slice(0,12)]}"""))
