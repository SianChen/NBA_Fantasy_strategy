# 多語系：把產好的繁中頁（site/index.html、site/fatool.html）轉成其他語言版本（site/<dir>/…）
#
#   python3 i18n.py extract <lang>          列出翻譯記憶裡沒有的句子 → i18n/missing_<lang>.tsv（id<TAB>key）
#   python3 i18n.py merge <lang> <tsv>      把「id<TAB>譯文」合併進 i18n/<lang>.json
#   python3 i18n.py apply [<lang>…]         產出各語言頁面＋語言切換列（不帶參數＝langs.json 全部）
#
# 翻譯單位：
#   - HTML：一個區塊元素裡連續的「文字＋行內元素」算一句；行內標籤換成 <n>…</n>，隊名 <span class="tm"> 換成 {Tn}，
#     數字（含日期 12/6、時間 20:29、+1.6、45%）換成 {n}。譯文可以調換這些記號的順序。
#   - 屬性：title、aria-label、placeholder、alt、data-tip、meta content。
#   - JS 字串：'…'、"…" 整句；`…${x}…` 樣板把 ${…} 換成 {En}。等於隊名或 data-f/data-owner 值的字串視為識別字，不翻。
#   - 本週轉播（頁首方框＋meta/og description）不翻譯，直接換成 bcast.py 的 BCAST_I18N[lang]（各語言自己的時事梗）。
import sys, os, re, json, html as H
GEN = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'gen') + '/'
SITE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..') + '/'
I18N = os.path.dirname(os.path.abspath(__file__)) + '/'
LANGS = json.load(open(I18N + 'langs.json', encoding='utf-8'))
DEFAULT = next(l for l in LANGS if l.get('default'))
PAGES = ['index.html', 'fatool.html']
CJK = re.compile(r'[㐀-鿿豈-﫿]')
INLINE = {'span', 'b', 'strong', 'em', 'i', 'a', 'small', 'sup', 'sub', 'br', 'abbr', 'code', 'mark', 'u', 's', 'time', 'kbd', 'bdi', 'wbr', 'q', 'cite'}
VOID = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta', 'source', 'track', 'wbr'}
ATTRS = ('title', 'aria-label', 'placeholder', 'alt', 'data-tip', 'content')
NUM = re.compile(r'(?<![A-Za-z{<])[−+\-]?(?:\d+|\.\d)[\d]*(?:[.,:/]\d+)*%?')

# 隊名（不翻譯；與 tcolor.py 同一份）
_tc = open(GEN + 'tcolor.py', encoding='utf-8').read().split('# only <body>')[0].replace("H=open(P).read()", "")
_ns = {}; exec(_tc, _ns)
TEAMNAMES = {n for n, _ in _ns['names']}
tag_text = _ns['tag_text']

def norm(s): return re.sub(r'[ \t\r\n]+', ' ', s).strip()

# 詞彙表：類別、NBA 隊名、傷病部位等固定詞 → {Gn}，譯文由 glossary.<lang>.json 自動帶入，不必逐句翻
GLOSS = {}
for _f in os.listdir(I18N):
    _m = re.match(r'glossary\.(.+)\.json$', _f)
    if _m: GLOSS[_m.group(1)] = json.load(open(I18N + _f, encoding='utf-8'))
GTERMS = sorted({t for g in GLOSS.values() for t in g}, key=len, reverse=True)
_GL_RX = re.compile('|'.join(('(?<![A-Za-z0-9])' + re.escape(t) + '(?![A-Za-z])') if re.match(r'[A-Za-z0-9]', t) else re.escape(t) for t in GTERMS)) if GTERMS else None
CUR_LANG = [None]
_TEAM_RX = re.compile('|'.join(sorted((re.escape(n) for n in TEAMNAMES), key=len, reverse=True)))
_LAT = re.compile(r"(?<![\w{])[A-Za-z][\w.'’\-]*(?:[ \u00a0]+(?:[A-Za-z][\w.'’\-]*|&(?:amp|#x?[0-9a-fA-F]+);[\w.'’\-]*))*")
PROT = re.compile(r'&#?\w+;|<[^>]*>|\{(?:[TEGNL]\d+|\d+)\}|\x00\w\d+\x00')

def ctx(): return {'n': [], 'l': [], 't': [], 'g': []}

def numify(s, c, latin=True):
    """隊名→{Nk}、拉丁字串（球員名、ESPN…）→{Lk}、數字→{k}；保護 HTML 標籤、實體與既有記號。c＝同一句共用的 ctx()。"""
    def seg(f, x):
        out = []; pos = 0
        for m in PROT.finditer(x):
            out.append(f(x[pos:m.start()])); out.append(m.group(0)); pos = m.end()
        out.append(f(x[pos:])); return ''.join(out)
    def t_team(x):
        def r(m): c['t'].append(m.group(0)); return '\x00N%d\x00' % (len(c['t']) - 1)
        return _TEAM_RX.sub(r, x)
    def t_lat(x):
        def r(m):
            w = m.group(0).rstrip(' \u00a0')
            c['l'].append(w); return '\x00L%d\x00' % (len(c['l']) - 1) + m.group(0)[len(w):]
        return _LAT.sub(r, x)
    def t_num(x):
        def r(m): c['n'].append(m.group(0)); return '{%d}' % (len(c['n']) - 1)
        return NUM.sub(r, x)
    s = seg(t_team, s)
    if _GL_RX:
        def t_gl(x):
            def r(m): c['g'].append(m.group(0)); return '\x00G%d\x00' % (len(c['g']) - 1)
            return _GL_RX.sub(r, x)
        s = seg(t_gl, s)
    if latin: s = seg(t_lat, s)
    s = seg(t_num, s)
    return re.sub(r'\x00([NLG])(\d+)\x00', lambda m: '{%s%s}' % (m.group(1), m.group(2)), s)

def unnum(s, c):
    g = lambda arr, m: arr[int(m.group(1))] if int(m.group(1)) < len(arr) else m.group(0)
    s = re.sub(r'\{L(\d+)\}', lambda m: g(c['l'], m), s)
    s = re.sub(r'\{N(\d+)\}', lambda m: g(c['t'], m), s)
    gl = GLOSS.get(CUR_LANG[0], {})
    s = re.sub(r'\{G(\d+)\}', lambda m: gl.get(c['g'][int(m.group(1))], c['g'][int(m.group(1))]) if int(m.group(1)) < len(c['g']) else m.group(0), s)
    return re.sub(r'\{(\d+)\}', lambda m: g(c['n'], m), s)

# ---------- HTML 掃描 ----------
TOK = re.compile(r'<!--.*?-->|<(script|style|svg|textarea)\b[^>]*>.*?</\1\s*>|<![^>]*>|<[^>]+>|[^<]+', re.S | re.I)

def tokens(S):
    out = []
    for m in TOK.finditer(S):
        t = m.group(0)
        if t.startswith('<!--') or t.startswith('<!'): kind, tag = 'raw', None
        elif m.group(1): kind, tag = 'raw', m.group(1).lower()
        elif t.startswith('</'): kind, tag = 'close', re.match(r'</\s*([A-Za-z0-9-]+)', t).group(1).lower()
        elif t.startswith('<'):
            mm = re.match(r'<\s*([A-Za-z0-9-]+)', t)
            tag = mm.group(1).lower() if mm else None
            kind = 'void' if (tag in VOID or t.endswith('/>')) else 'open'
        else: kind, tag = 'text', None
        out.append([kind, tag, m.start(), m.end(), t])
    return out

def build_tree(T):
    """配對 open/close，回傳 parent[i]、match[i]（open→close index）。"""
    parent = [-1] * len(T); match = {}; st = []
    for i, (k, tag, *_r) in enumerate(T):
        parent[i] = st[-1] if st else -1
        if k == 'open': st.append(i)
        elif k == 'close':
            # 往上找同名 open（容忍沒有關閉的 p/li 等）
            for j in range(len(st) - 1, -1, -1):
                if T[st[j]][1] == tag:
                    match[st[j]] = i; parent[i] = st[j - 1] if j else -1
                    del st[j:]; break
    return parent, match

def is_tm(t): return bool(re.search(r'class="[^"]*\btm\b', t))

def unit_key(T, a, b, match):
    """token a..b（含）→（key, 還原資料）。"""
    parts = []; tags = []; teams = []; nums = ctx(); stack = []
    i = a
    while i <= b:
        k, tag, s, e, t = T[i]
        if k == 'open' and is_tm(t) and i in match:
            j = match[i]
            teams.append(''.join(x[4] for x in T[i:j + 1])); parts.append('{T%d}' % (len(teams) - 1)); i = j + 1; continue
        if k == 'open':
            tags.append(t); n = len(tags) - 1; stack.append(n); parts.append('<%d>' % n)
        elif k == 'close':
            n = stack.pop() if stack else len(tags); tags.append(t); parts.append('</%d>' % n)
        elif k == 'void':
            tags.append(t); parts.append('<%d/>' % (len(tags) - 1))
        elif k == 'text':
            parts.append(numify(t, nums))
        else:
            parts.append(t)
        i += 1
    key = norm(''.join(parts))
    return key, (tags, teams, nums)

def restore(tr, data):
    tags, teams, nums = data
    s = re.sub(r'\{T(\d+)\}', lambda m: teams[int(m.group(1))], tr)
    s = re.sub(r'</(\d+)>', lambda m: '</' + re.match(r'<\s*([A-Za-z0-9-]+)', tags[int(m.group(1))]).group(1) + '>', s)
    s = re.sub(r'<(\d+)/?>', lambda m: tags[int(m.group(1))], s)
    return unnum(s, nums)

def html_units(S):
    """回傳 [(start, end, key, data)]：要翻的原始字串片段。"""
    T = tokens(S); parent, match = build_tree(T)
    children = {}
    for i, p in enumerate(parent):
        if T[i][0] != 'close': children.setdefault(p, []).append(i)
    def inline_node(i):
        k, tag = T[i][0], T[i][1]
        if k == 'text': return True
        if k in ('open', 'void') and tag in INLINE and not (tag in ('span', 'small') and re.search(r'\bclass="', T[i][4]) and not is_tm(T[i][4])):
            if k == 'void': return True
            j = match.get(i)
            if j is None: return False
            return all(T[x][0] in ('text', 'close') or (T[x][1] in INLINE) for x in range(i + 1, j))
        return False
    out = []; done = set()
    for i, tk in enumerate(T):
        if tk[0] != 'text' or not CJK.search(tk[4]) or i in done: continue
        # 往上找到最外層的行內祖先
        top = i
        while parent[top] != -1 and T[parent[top]][1] in INLINE and inline_node(parent[top]): top = parent[top]
        P = parent[top]
        sib = children.get(P, [])
        if top not in sib: continue
        k = sib.index(top); lo = hi = k
        while lo - 1 >= 0 and inline_node(sib[lo - 1]): lo -= 1
        while hi + 1 < len(sib) and inline_node(sib[hi + 1]): hi += 1
        a = sib[lo]; b = sib[hi]; b = match.get(b, b) if T[b][0] == 'open' else b
        # 去掉頭尾空白文字
        while a <= b and T[a][0] == 'text' and not T[a][4].strip(): a += 1
        while b >= a and T[b][0] == 'text' and not T[b][4].strip(): b -= 1
        for x in range(a, b + 1): done.add(x)
        key, data = unit_key(T, a, b, match)
        if not CJK.search(re.sub(r'\{T\d+\}', '', key)) and '{G' not in key: continue
        # 保留頭尾空白
        s0, e0 = T[a][2], T[b][3]
        raw = S[s0:e0]; lead = len(raw) - len(raw.lstrip()); trail = len(raw) - len(raw.rstrip())
        out.append((s0, e0, key, data, raw[:lead], raw[len(raw) - trail:] if trail else ''))
    return out, T

def attr_units(S, T):
    out = []
    for k, tag, s, e, t in T:
        if k == 'raw' and tag == 'svg': t = re.match(r'<svg\b[^>]*>', t).group(0)
        elif k not in ('open', 'void'): continue
        for m in re.finditer(r'\s([a-zA-Z:-]+)\s*=\s*("([^"]*)"|\'([^\']*)\')', t):
            name = m.group(1).lower(); val = m.group(3) if m.group(3) is not None else m.group(4)
            if name not in ATTRS or not CJK.search(val): continue
            if name == 'content' and not re.search(r'(name|property)="(description|og:title|og:description|twitter:description)"', t): continue
            nums = ctx(); key = norm(numify(val, nums))
            vs = s + m.start(2) + 1
            out.append((vs, vs + len(val), key, ('A', nums), '', ''))
    return out

# ---------- JS 字串掃描 ----------
REGEX_PREV = set('(,=:[!&|?{};+-*%<>~^\n')
def js_literals(code):
    """回傳 [(start, end, kind, content, exprs)]；kind in "'", '"', '`'。exprs：樣板內 ${…} 的 (start,end)。"""
    out = []; i = 0; n = len(code); last = '\n'
    def scan_template(i):
        # code[i] == '`'
        j = i + 1; exprs = []
        while j < n:
            c = code[j]
            if c == '\\': j += 2; continue
            if c == '`': return j, exprs
            if c == '$' and j + 1 < n and code[j + 1] == '{':
                k = scan_code(j + 2, '}')
                exprs.append((j, k + 1)); j = k + 1; continue
            j += 1
        return n - 1, exprs
    def scan_code(i, stop):
        nonlocal last
        depth = 0; j = i
        while j < n:
            c = code[j]
            if c in '\'"':
                k = j + 1
                while k < n and code[k] != c:
                    if code[k] == '\\': k += 1
                    if code[k] == '\n': break
                    k += 1
                out.append((j, k + 1, c, code[j + 1:k], [])); j = k + 1; last = 'a'; continue
            if c == '`':
                k, ex = scan_template(j)
                out.append((j, k + 1, '`', code[j + 1:k], ex)); j = k + 1; last = 'a'; continue
            if c == '/' and j + 1 < n and code[j + 1] == '/':
                k = code.find('\n', j); j = n if k < 0 else k; continue
            if c == '/' and j + 1 < n and code[j + 1] == '*':
                k = code.find('*/', j + 2); j = n if k < 0 else k + 2; continue
            if c == '/':
                prevword = re.search(r'([A-Za-z_$][\w$]*)\s*$', code[max(0, j - 12):j])
                if last in REGEX_PREV or (prevword and prevword.group(1) in ('return', 'typeof', 'case', 'in', 'of', 'void')):
                    k = j + 1; cls = False
                    while k < n:
                        ch = code[k]
                        if ch == '\\': k += 2; continue
                        if ch == '[': cls = True
                        elif ch == ']': cls = False
                        elif ch == '/' and not cls: break
                        elif ch == '\n': break
                        k += 1
                    j = k + 1; last = 'a'; continue
            if c == '{': depth += 1
            elif c == '}':
                if depth == 0 and stop == '}': return j
                depth -= 1
            if not c.isspace(): last = c if c in REGEX_PREV else 'a'
            j += 1
        return n
    scan_code(0, None)
    return out

def js_units(S, T, idents):
    out = []
    for k, tag, s, e, t in T:
        if tag != 'script': continue
        if 'id="gc-track"' in t[:80]: continue
        m = re.match(r'<script\b[^>]*>', t, re.I); body_s = s + m.end(); code = t[m.end():t.lower().rfind('</script')]
        for (a, b, q, content, exprs) in js_literals(code):
            if not CJK.search(content): continue
            if q != '`':
                if content in idents: continue
                nums = ctx(); key = norm(numify(content, nums, latin=not re.search(r'[<>=]', content)))
                ld = content[:len(content) - len(content.lstrip())]; tl = content[len(content.rstrip()):] if content.strip() else ''
                out.append((body_s + a + 1, body_s + b - 1, key, ('J', q, nums), ld, tl))
            else:
                # 靜態片段＋{En}
                parts = []; ex = []; pos = a + 1; nums = ctx()
                for (xa, xb) in exprs:
                    parts.append(numify(code[pos:xa], nums, latin=False)); ex.append((body_s + xa, body_s + xb)); parts.append('{E%d}' % (len(ex) - 1)); pos = xb
                parts.append(numify(code[pos:b - 1], nums, latin=False))
                key = ''.join(parts)
                if not CJK.search(re.sub(r'\{E\d+\}', '', key)) and '{G' not in key: continue
                raw = key; key = norm(key)
                ld = raw[:len(raw) - len(raw.lstrip())]; tl = raw[len(raw.rstrip()):]
                out.append((body_s + a + 1, body_s + b - 1, key, ('B', ex, nums), ld, tl))
    return out

def all_units(S):
    hu, T = html_units(S)
    idents = set(TEAMNAMES)
    for k, tag, s, e, t in T:
        if k in ('open', 'void'):
            for m in re.finditer(r'data-(?:f|owner|n|a|d|pos|rng|sort|k)="([^"]*)"', t): idents.add(H.unescape(m.group(1)))
    units = hu + attr_units(S, T) + js_units(S, T, idents)
    # 去掉重疊（JS 片段在 script 內，HTML 片段在 script 外，不會重疊；屬性在標籤內）
    units.sort(key=lambda u: u[0])
    return units

def render(u, tr, sub=None):
    s, e, key, data, lead, trail = u
    if isinstance(data, tuple) and data and data[0] == 'A':
        v = unnum(tr, data[1]); v = re.sub(r'&(?!#?\w+;)', '&amp;', v)
        return v.replace('"', '&quot;')
    if isinstance(data, tuple) and data and data[0] == 'J':
        q = data[1]; v = unnum(tr, data[2])
        return lead + re.sub(r'(?<!\\)' + re.escape(q), lambda m: '\\' + q, v) + trail
    if isinstance(data, tuple) and data and data[0] == 'B':
        ex, nums = data[1], data[2]
        v = re.sub(r'\{E(\d+)\}', lambda m: '\x00E%s\x00' % m.group(1), tr)
        v = re.sub(r'(?<!\\)`', lambda m: '\\`', unnum(v, nums))
        return lead + re.sub('\x00E(\\d+)\x00', lambda m: sub(*ex[int(m.group(1))]), v) + trail
    return lead + restore(tr, data) + trail

def load_tm(lang):
    p = I18N + lang + '.json'
    return json.load(open(p, encoding='utf-8')) if os.path.exists(p) else {}

STATS = {'hit': set()}
def translate(S, tm, miss, units=None, rng=None):
    units = all_units(S) if units is None else units
    s0, e0 = rng or (0, len(S))
    inside = [u for u in units if u[0] >= s0 and u[1] <= e0]
    # 只處理最外層（不被其他單位包住）的單位；樣板內 ${…} 的字串遞迴處理
    top = []; end = -1
    for u in sorted(inside, key=lambda u: (u[0], -u[1])):
        if u[0] >= end: top.append(u); end = u[1]
    out = []; pos = s0
    for u in top:
        s, e, key = u[0], u[1], u[2]
        sub = lambda a, b: translate(S, tm, miss, units, (a, b))
        if not CJK.search(re.sub(r'\{[A-Z]?\d+\}', '', key)):
            if '{G' not in key: continue
            tr = key
            if re.fullmatch(r'\{G\d+\}', key): tr = '\x01' + key   # 單獨一個詞：首字大寫
        else:
            tr = tm.get(key)
            if tr is not None: STATS['hit'].add(key)
        if tr is None:
            miss.setdefault(key, 0); miss[key] += 1
            if u[3][0] == 'B':   # 外層缺譯，內層照樣處理
                out.append(S[pos:s]); last = s
                for (a, b) in u[3][1]: out.append(S[last:a]); out.append(sub(a, b)); last = b
                out.append(S[last:e]); pos = e
            continue
        cap = tr.startswith('\x01'); tr = tr.lstrip('\x01')
        r = render(u, tr, sub)
        if cap: r = re.sub(r'^(\s*)(\w)', lambda m: m.group(1) + m.group(2).upper(), r, count=1)
        out.append(S[pos:s]); out.append(r); pos = e
    out.append(S[pos:e0])
    return ''.join(out)

# ---------- 語言切換列 ----------
SW_CSS = ('<style id="langsw-css">.langsw{display:flex;justify-content:flex-end;gap:4px;margin:0 0 6px;font:13px/1.2 system-ui,-apple-system,"Segoe UI",sans-serif}'
          '.langsw a{padding:4px 10px;border:1px solid currentColor;border-radius:999px;color:inherit;opacity:.65;text-decoration:none}'
          '.langsw a[aria-current=page]{opacity:1;font-weight:700}.langsw a:hover{opacity:1}</style>')

def switcher(lang, page):
    me = next(l for l in LANGS if l['code'] == lang)
    links = []
    for l in LANGS:
        up = '../' if me['dir'] else ''
        href = up + (l['dir'] + '/' if l['dir'] else '') + page
        cur = ' aria-current="page"' if l['code'] == lang else ''
        links.append(f'<a href="{href}" hreflang="{l["code"]}" lang="{l["code"]}" data-lang="{l["code"]}"{cur}>{l["label"]}</a>')
    js = ("<script>document.querySelectorAll('.langsw a').forEach(function(a){a.addEventListener('click',function(){try{localStorage.setItem('lang',a.dataset.lang)}catch(e){}})});</script>")
    return '<nav class="langsw" aria-label="Language">' + ''.join(links) + '</nav>' + js

def redirect_js(page):
    # 只在預設語言頁：之前選過其他語言就自動轉過去
    m = {l['code']: l['dir'] for l in LANGS if not l.get('default')}
    return ("<script>(function(){try{var l=localStorage.getItem('lang'),m=" + json.dumps(m) +
            ";if(l&&m[l]&&!/[?&]lang=/.test(location.search))location.replace(m[l]+'/" + page + "'+location.hash)}catch(e){}})();</script>")

def alt_links(page):
    return ''.join(f'<link rel="alternate" hreflang="{l["code"]}" href="{(l["dir"] + "/") if l["dir"] else ""}{page}">' for l in LANGS)

def add_switcher(S, lang, page):
    S = S.replace('</head>', SW_CSS + '\n</head>', 1)
    sw = switcher(lang, page)
    if page == 'index.html':
        S = S.replace('<header class="mast">\n', '<header class="mast">\n', 1)
        S = re.sub(r'(<header class="mast">.*?<div class="wrap">)', lambda m: m.group(1) + '\n    ' + sw, S, count=1, flags=re.S)
    else:
        S = S.replace('<div class="top">', '<div class="top" style="row-gap:6px">' + sw.replace('class="langsw"', 'class="langsw" style="order:3;flex-basis:100%;margin:0"'), 1)
    return S

def bcast_override(S, lang):
    ns = {}; exec(open(GEN + 'bcast.py', encoding='utf-8').read(), ns)
    txt = ns.get('BCAST_I18N', {}).get(lang)
    if not txt: return S, False
    esc = H.escape(txt, quote=True)
    S = re.sub(r'(<aside class="bcast"[^>]*>.*?<p>).*?(</p>)', lambda m: m.group(1) + tag_text(H.escape(txt, quote=False)) + m.group(2), S, count=1, flags=re.S)
    S = re.sub(r'(<meta (?:name|property)="(?:description|og:description|twitter:description)" content=")[^"]*(")', lambda m: m.group(1) + esc + m.group(2), S)
    return S, True

def strip_i18n(S):
    S = re.sub(r'<style id="langsw-css">.*?</style>\n?', '', S, flags=re.S)
    S = re.sub(r'\n?\s*<nav class="langsw".*?</nav><script>.*?</script>', '', S, flags=re.S)
    S = re.sub(r'<link rel="alternate" hreflang="[^"]*" href="[^"]*">', '', S)
    S = re.sub(r"<script>\(function\(\)\{try\{var l=localStorage.getItem\('lang'\).*?</script>\n?", '', S, flags=re.S)
    return S.replace('<div class="top" style="row-gap:6px">', '<div class="top">')

def build(lang, write=True):
    L = next(l for l in LANGS if l['code'] == lang)
    tm = load_tm(lang); miss = {}; CUR_LANG[0] = lang
    for page in PAGES:
        S = strip_i18n(open(SITE + page, encoding='utf-8').read())
        if L.get('default'):
            S = S.replace('</head>', alt_links(page) + redirect_js(page) + '\n</head>', 1)
            S = add_switcher(S, lang, page)
            if write: open(SITE + page, 'w', encoding='utf-8').write(S)
            continue
        S, ok = bcast_override(S, lang)
        if page == 'index.html' and not ok: print(f'!! bcast.py 沒有 BCAST_I18N["{lang}"]（轉播要依語言另寫時事梗）')
        S = translate(S, tm, miss)
        if L.get('punct') == 'latin':   # 程式拼出來的全形標點改半形（data-* 屬性值不動）
            P = {'（': ' (', '）': ')', '、': ', ', '：': ': ', '，': ', ', '；': '; ', '。': '. ', '\u3000': ' ', '「': '"', '」': '"', '／': '/'}
            parts = re.split(r'(data-[\w-]+="[^"]*")', S)
            S = ''.join(x if x.startswith('data-') else re.sub('|'.join(map(re.escape, P)), lambda m: P[m.group(0)], x) for x in parts)
            S = S.replace(' )', ')').replace('( ', '(')
        S = re.sub(r'<html lang="[^"]*"', f'<html lang="{lang}"', S, count=1)
        S = S.replace("PAGE = 'report'", f"PAGE = '{L['dir']}/report'").replace("PAGE = 'fatool'", f"PAGE = '{L['dir']}/fatool'")
        S = S.replace('href="./"', 'href="index.html"')
        S = S.replace('</head>', alt_links(page).replace('href="', 'href="../') + '\n</head>', 1).replace('href="../' + L['dir'] + '/', 'href="')
        S = add_switcher(S, lang, page)
        if write:
            os.makedirs(SITE + L['dir'], exist_ok=True)
            open(SITE + L['dir'] + '/' + page, 'w', encoding='utf-8').write(S)
        left = sum(1 for _ in CJK.finditer(re.sub(r'<span class="tm[^"]*">[^<]*</span>', '', re.sub(r'<script id="gc-track">.*?</script>', '', S, flags=re.S))))
        print(f'{lang}/{page}: 未翻譯句 {len([k for k in miss])}，殘留中文字 {left}')
    return miss

if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'extract':
        lang = sys.argv[2]; tm = load_tm(lang); miss = {}; CUR_LANG[0] = lang
        for page in PAGES:
            S = strip_i18n(open(SITE + page, encoding='utf-8').read())
            S, _ = bcast_override(S, lang)
            translate(S, tm, miss)
        keys = sorted(miss)
        with open(I18N + f'missing_{lang}.tsv', 'w', encoding='utf-8') as f:
            for i, k in enumerate(keys): f.write(f'{i}\t{k.replace(chr(10), "⏎")}\n')
        print(f'{lang}: 字典沿用 {len(STATS["hit"])} 句（字典共 {len(tm)} 句）')
        print(f'{lang}: 缺 {len(keys)} 句、{sum(len(k) for k in keys)} 字 → i18n/missing_{lang}.tsv')
    elif cmd == 'merge':
        lang, tsv = sys.argv[2], sys.argv[3]
        keys = {}
        for l in open(I18N + f'missing_{lang}.tsv', encoding='utf-8'):
            i, k = l.rstrip('\n').split('\t', 1); keys[i] = k.replace('⏎', '\n')
        tm = load_tm(lang); n = 0
        for l in open(tsv, encoding='utf-8'):
            if '\t' not in l: continue
            i, tr = l.rstrip('\n').split('\t', 1)
            if i in keys:
                ph = lambda x: sorted(re.findall(r'\{(?:[TNLEG]?\d+)\}|</?\d+/?>', x))
                if ph(keys[i]) != ph(tr): print('!! 記號不符', i, keys[i][:60], '→', tr[:60]); continue
                tm[keys[i]] = tr.replace('⏎', '\n'); n += 1
        json.dump(tm, open(I18N + lang + '.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0, sort_keys=True)
        print(f'merged {n}，記憶共 {len(tm)} 句')
    elif cmd == 'apply':
        langs = sys.argv[2:] or [l['code'] for l in LANGS if not l.get('default')]
        for lg in langs: build(lg)
        build(DEFAULT['code'])
