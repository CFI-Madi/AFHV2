import re, sys
sys.stdout.reconfigure(encoding='utf-8')

with open('Charlotte_Flight_Academy.html', 'r', encoding='utf-8') as f:
    lines = f.readlines()

in_script = False
results = []

sq_re = re.compile(r"(?<!\\)'")
dq_re = re.compile(r'(?<!\\)"')

for i, raw in enumerate(lines, 1):
    if '<script>' in raw: in_script = True
    if '</script>' in raw: in_script = False
    if not in_script: continue
    stripped = raw.rstrip('\n')
    if len(stripped) < 10: continue
    if stripped.lstrip().startswith('<'): continue
    if stripped.lstrip().startswith('//'): continue
    sq = len(sq_re.findall(stripped))
    dq = len(dq_re.findall(stripped))
    if sq % 2 == 1 and sq < 10:
        results.append((i, 'SQ', stripped[:130]))
    if dq % 2 == 1 and dq < 6:
        results.append((i, 'DQ', stripped[:130]))

print(f"Lines with odd quote counts: {len(results)}")
for lineno, qtype, txt in results[:40]:
    print(f"  Line {lineno} ({qtype}): {txt.encode('ascii','replace').decode()}")
