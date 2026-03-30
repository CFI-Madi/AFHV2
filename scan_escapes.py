import re, os

with open('Charlotte_Flight_Academy.html', 'r', encoding='utf-8') as f:
    lines = f.readlines()

problems = []
for i, raw in enumerate(lines, 1):
    for m in re.finditer(r'\\(.)', raw):
        ch = m.group(1)
        col = m.start() + 1
        context = raw[max(0, m.start()-15):m.start()+15].rstrip()
        # Flag Python-style \U (capital) — always wrong in JS
        if ch == 'U':
            problems.append((i, col, repr(m.group(0)), repr(context)))
        # Flag \u not followed by 4 hex digits or {
        elif ch == 'u':
            after = raw[m.end():m.end()+4]
            if not re.match(r'[0-9a-fA-F]{4}', after) and raw[m.end():m.end()+1] != '{':
                problems.append((i, col, repr(m.group(0) + after[:4]), repr(context)))

print(f"Suspicious escape sequences: {len(problems)}")
for lineno, col, esc, ctx in problems:
    print(f"  Line {lineno} col {col}: {esc}  in  {ctx}")

# Brace balance
content = ''.join(lines)
script_start = content.find('<script>')
script_end   = content.rfind('</script>')
script = content[script_start:script_end]
opens  = script.count('{')
closes = script.count('}')
print(f"\nBraces: {opens} open / {closes} close / diff {opens-closes}")
size = os.path.getsize('Charlotte_Flight_Academy.html')
print(f"File size: {size:,} bytes ({size/1024:.1f} KB)")
