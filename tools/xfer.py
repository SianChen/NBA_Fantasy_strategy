# 瀏覽器搬資料：get_page_text 存下的 json → 依 @@FILE 拆檔。python3 tools/xfer.py <json> <outdir>
import json,sys,os
f,out=sys.argv[1],sys.argv[2]
t=next(x['text'] for x in json.load(open(f)) if '@@END' in x.get('text',''))
i=t.index('---\n---')+7; j=t.index('@@END')
s=t[i:j].replace(' ¶ ','\n').lstrip()
for part in s.split('@@FILE ')[1:]:
    name,body=part.split('\n',1)
    open(os.path.join(out,name.strip()),'w').write(body.rstrip(' ')+('' if body.endswith('\n') else '\n'))
    print(name.strip(), len(body))
