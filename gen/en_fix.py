# i18n apply 之後的英文版小修（12/21）：GM 走勢圖的點提示是 SVG <title>，字典不會翻，這裡改成英文
import os,re
P=os.path.join(os.path.dirname(__file__),'..','en','index.html'); s=open(P).read()
s,n=re.subn(r'<title>([^<]+?) 第 (\d+) 週[:：] ?第 (\d+) 名[,，] ?([\d.]+) 分</title>',r'<title>\1, week \2: No. \3, \4 pts</title>',s)
s=s.replace('text-anchor="middle">週</text>','text-anchor="middle">Week</text>')
open(P,'w').write(s); print('en_fix',n)
