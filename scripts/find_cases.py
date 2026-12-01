#!/usr/bin/env python3
"""在《滴天髓阐微》513 命例里找相似盘或按方法标签查例。
用法:
  python3 find_cases.py 戊寅 己未 辛巳 壬辰        # 相似盘：同日干+同月支优先，再按共同干支/五行打分
  python3 find_cases.py --tag 从弱                  # 按方法标签
  python3 find_cases.py --id 142                    # 打印某例全文笔记
"""
import re, sys, glob, os
D = os.path.join(os.path.dirname(__file__), '..', 'references', 'cases')
H = re.compile(r'^#{2,4} #(\d+) (.+?)｜(.+?)｜(.*)$')
WX = dict(zip('甲乙丙丁戊己庚辛壬癸子丑寅卯辰巳午未申酉戌亥', '木木火火土土金金水水水土木木土火火土金金土水'))

def load():
    cs = {}
    for f in sorted(glob.glob(os.path.join(D, 'chanwei-*.md'))):
        cur = None
        for ln, line in enumerate(open(f, encoding='utf-8'), 1):
            m = H.match(line.rstrip())
            if m:
                cur = dict(id=int(m[1]), sec=m[2], pillars=m[3].split(), title=m[4], file=os.path.basename(f), line=ln, body=[], tags=[])
                cs[cur['id']] = cur; continue
            if line.startswith('## ') and cur: cur = None
            if cur:
                cur['body'].append(line)
                if '标签' in line: cur['tags'] += re.findall(r'#([^\s#]+)', line)
    return cs

def score(a, b):
    if len(b) < 4: return -1
    s = 0
    if a[2][0] == b[2][0]: s += 10
    if a[1][1] == b[1][1]: s += 8
    elif WX[a[1][1]] == WX[b[1][1]]: s += 3
    s += 2 * len(set(a) & set(b))
    s += sum(1 for x, y in zip(''.join(a), ''.join(b)) if x == y)
    return s

cs = load(); args = sys.argv[1:]
if not args: print(__doc__); sys.exit()
if args[0] == '--id':
    c = cs[int(args[1])]; print(f"#{c['id']} {c['sec']}｜{' '.join(c['pillars'])}｜{c['title']}\n" + ''.join(c['body'])); sys.exit()
if args[0] == '--tag':
    hit = [c for c in cs.values() if any(args[1] in t for t in c['tags'])]
    print(f"{len(hit)} 例")
    for c in hit: print(f"#{c['id']} {' '.join(c['pillars'])}｜{c['title']}  ({c['file']}:{c['line']})")
    sys.exit()
q = args[:4]
for c in sorted(cs.values(), key=lambda c: -score(q, c['pillars']))[:12]:
    print(f"[{score(q, c['pillars'])}] #{c['id']} {c['sec']}｜{' '.join(c['pillars'])}｜{c['title']}  ({c['file']}:{c['line']})")
