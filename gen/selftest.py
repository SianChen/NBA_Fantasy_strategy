# 驗證程式自我測試：故意把頁面改錯，確認 verify.py 每一種都抓得到
import re,subprocess,sys,os,tempfile
ROOT=os.path.join(os.path.dirname(__file__),'..'); S=open(ROOT+'/index.html').read()
def card_pw(s): return re.sub(r'(<article class="w3">.*?<b class="num w3big">)(\d+)',lambda m:m.group(1)+str((int(m.group(2))+20)%100),s,count=1,flags=re.S)
def dup_title(s):
    t=re.findall(r'<span class="mvsty">(.*?)</span>',s); return s.replace(f'<span class="mvsty">{t[1]}</span>',f'<span class="mvsty">{t[0]}</span>',1)
def auto_title(s): return re.sub(r'<span class="mvsty">.*?</span>','<span class="mvsty">送走 Poole 送對</span>',s,count=1)
def hl_pct(s): return re.sub(r'（(<span class="tm tm\d+">[^<]+</span>) (\d+)%）',lambda m:f'（{m.group(1)} {(int(m.group(2))+30)%100}%）',s,count=1)
def bc_dup(s): return re.sub(r'(<aside class="bcast".*?<p>)',lambda m:m.group(1)+'<span class="tm tm6">啞唬</span>',s,count=1,flags=re.S)
def stamp(s): return s.replace('從聯盟頁讀取','從聯盟頁讀取',1).replace(os.environ['READ_AT'],'2026/01/01 00:00',1)
def power(s): return re.sub(r'(<div class="pow2".*?<b class="num">)([\d.]+)',lambda m:m.group(1)+'9.99',s,count=1,flags=re.S)
def stale_D(s): return s.replace('const D={"t":{"1":{"n":"叫爸爸","sa":[','const D={"t":{"1":{"n":"叫爸爸","sa":[1',1)
fail=0
for f in [card_pw,dup_title,auto_title,hl_pct,bc_dup,stamp,power,stale_D]:
    m=f(S); assert m!=S,f.__name__
    p=tempfile.mktemp(suffix='_selftest.html'); open(p,'w').write(m)
    r=subprocess.run([sys.executable,os.path.dirname(__file__)+'/verify.py',p],capture_output=True,text=True)
    ok=r.returncode!=0; fail+=not ok; os.remove(p)
    print(('抓到' if ok else '沒抓到！'),f.__name__,'|',(r.stdout.strip().splitlines() or [''])[0][:90])
sys.exit(1 if fail else 0)
