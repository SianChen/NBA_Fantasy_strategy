# 單日名單完整性（12/22 事故 14）：Yahoo 單日名單翻頁時排序會位移，少數人會漏掉或重複。
# 每支 NBA 球隊上場分鐘合計應為 240（延長賽更多），明顯不足＝漏人。用法：python3 gen/daycheck.py <dayraw.txt>
import sys,collections
def check(p):
    m=collections.Counter(); seen=collections.Counter()
    for l in open(p,encoding='utf-8'):
        a=l.rstrip('\n').split('|')
        if len(a)<6: continue
        seen[a[0]]+=1; m[a[1].split()[0]]+=sum(int(x)/60**i for i,x in enumerate(a[4].split(':')))   # 1/1：Yahoo 剛換日時分鐘是 mm:ss，只取整數分鐘會每隊少 5 分鐘、誤報漏人
    e=[f'{t} 上場分鐘合計 {v:.0f}，少於 236，單日名單漏人' for t,v in sorted(m.items()) if v<236]
    return e+[f'{n} 在單日名單重複 {c} 次' for n,c in seen.items() if c>1], dict(m)
if __name__=='__main__':
    e,m=check(sys.argv[1]); print(m); print('\n'.join(e) or 'daycheck OK'); sys.exit(bool(e))
