import json,re,os
ROOT=os.path.join(os.path.dirname(__file__),'..'); P=ROOT+'/index.html'; s=open(P).read()
R=json.load(open(ROOT+'/data/live_roster.json'))
a=s.find('id="roster"'); b=s.find('</section>\n</section>',a) if False else None
# 段落結尾：聯盟前 20 名表格是最後一張 stx 表
b=s.find('<section class="sec" id="gm"',a)
sec=s[a:b]
sec=re.sub(r'\s*<p class="stale">.*?</p>','',sec,count=1,flags=re.S)
for rk in ['w1','w2','w4','all']:
    i=sec.find(f'data-rng="{rk}">\n  <div class="scroll">'); assert i>0,rk
    j=sec.find('<tbody>',i)+7; k=sec.find('</tbody>',j); sec=sec[:j]+'\n'+R[rk]['team']+'      '+sec[k:]
    i=sec.find(f'<div class="rngv" data-rng="{rk}"><p class="note exc">') if R[rk]['exc'] else -1
    m=re.search(r'<div class="rngv( on)?" data-rng="'+rk+r'">(<p class="note exc">.*?</p>)?<div class="scroll"><table class="ptab stx">',sec)
    assert m,rk
    exc=f'<p class="note exc">因場次不足排除：{R[rk]["exc"]}。</p>' if R[rk]['exc'] else ''
    sec=sec[:m.start()]+f'<div class="rngv{m.group(1) or ""}" data-rng="{rk}">{exc}<div class="scroll"><table class="ptab stx">'+sec[m.end():]
    j=sec.find('<tbody>',m.start())+7; k=sec.find('</tbody>',j); sec=sec[:j]+'\n'+R[rk]['top']+sec[k:]
# 12/21：從「近期表現」說明之後整段換掉（含本段自己的期間按鈕）
_h=sec.find('<h3 class="l7h">'); i=sec.find('</p>',_h)+4; j=sec.rfind('</section>'); sec=sec[:i]+R['l7']+'\n'+sec[j:]
sec=sec.replace('期間跟著上方按鈕切換。','期間用下面這排按鈕切換（和本區最上面那排同步）。')
s=s[:a]+sec+s[b:]; open(P,'w').write(s); print('ok')
