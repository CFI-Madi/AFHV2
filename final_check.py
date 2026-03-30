import re, os

with open('C:/claude code/Airplane Flying Handbook/Charlotte_Flight_Academy.html', 'r', encoding='utf-8') as f:
    content = f.read()
lines = content.split('\n')

# Real contraction pattern: a LETTER immediately before the apostrophe
# e.g. aircraft's, don't, it's, pilot's
# NOT: opening quotes like 'text' which have comma/colon/bracket before the quote
# Pattern: [a-zA-Z]'[a-zA-Z] NOT preceded by backslash
contraction_re = re.compile(r"[a-zA-Z]'[a-zA-Z]")
escaped_re     = re.compile(r"[a-zA-Z]\\'[a-zA-Z]")

# Only look in lines that are JS property lines (not template literal HTML content)
# Heuristic: skip lines whose stripped form starts with HTML/SVG/comment markers
html_line = re.compile(r'^\s*(<|//|/\*|\*|`)')

problems_out = open('C:/claude code/Airplane Flying Handbook/problems_found.txt', 'w', encoding='utf-8')
problems_count = 0

for i, line in enumerate(lines, 1):
    if html_line.match(line):
        continue
    # Check for unescaped contractions (letter'letter, not preceded by \)
    matches = contraction_re.findall(line)
    escaped = escaped_re.findall(line)
    real_problems = [m for m in matches if m not in [e.replace('\\','') for e in escaped]]
    if real_problems:
        problems_count += 1
        problems_out.write(f'Line {i}: {line.rstrip()[:150]}\n')

problems_out.close()

if problems_count:
    # Show first 20 in a file-safe way
    with open('C:/claude code/Airplane Flying Handbook/problems_found.txt', 'r', encoding='utf-8') as pf:
        preview = pf.readlines()[:20]
    for pl in preview:
        print(pl.rstrip()[:120].encode('ascii','replace').decode('ascii'))
    print(f'... total: {problems_count} lines')
else:
    print('CLEAN: No remaining unescaped contractions in JS lines')

# Brace check
script_start = content.find('<script>')
script_end = content.rfind('</script>')
script = content[script_start:script_end]
opens  = script.count('{')
closes = script.count('}')
print(f'\nBraces: {opens} open / {closes} close / diff {opens-closes}')
size = os.path.getsize('C:/claude code/Airplane Flying Handbook/Charlotte_Flight_Academy.html')
print(f'File size: {size:,} bytes ({size/1024:.1f} KB)')
