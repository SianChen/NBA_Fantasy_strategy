from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_context(viewport={'width':375,'height':667},is_mobile=True,has_touch=True).new_page(); g.goto('file:///home/claude/nba_fantasy_strategy/index.html?nogc=1',wait_until='domcontentloaded'); g.wait_for_timeout(2500)
    print(g.evaluate('''()=>{const D=document.documentElement,o=[];let c=document.body;for(let d=0;d<14;d++){let hit=null;for(const e of [...c.children]){const v=e.style.display;e.style.display='none';const w=D.scrollWidth;e.style.display=v;if(w<=375){hit=e;break}}if(!hit)break;const r=hit.getBoundingClientRect();o.push([hit.tagName,hit.id,String(hit.className),Math.round(r.left),Math.round(r.right),hit.textContent.trim().slice(0,60)]);c=hit}return o}'''))
