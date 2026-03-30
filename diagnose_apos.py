import re, sys
sys.stdout.reconfigure(encoding='utf-8')

with open('Charlotte_Flight_Academy.html', 'r', encoding='utf-8') as f:
    lines = f.readlines()

line = lines[6363]
print(f"Line 6364 length: {len(line)}")
print(f"Context around col 869: {repr(line[855:900])}")
print(f"Full line snippet: {repr(line[800:950])}")

# Simple single-quote tracker across new content (lines 6000+)
# Track opens/closes with escape awareness
problems = []
for i, raw in enumerate(lines[5999:], 6000):
    state = 'normal'
    j = 0
    while j < len(raw):
        ch = raw[j]
        if state == 'normal':
            if ch == "'":
                state = 'single'
            elif ch == '"':
                state = 'double'
            elif ch == '`':
                state = 'template'
        elif state == 'single':
            if ch == '\\':
                j += 1  # skip escaped char
            elif ch == "'":
                state = 'normal'
        elif state == 'double':
            if ch == '\\':
                j += 1
            elif ch == '"':
                state = 'normal'
        elif state == 'template':
            if ch == '\\':
                j += 1
            elif ch == '`':
                state = 'normal'
        j += 1
    if state == 'single':
        problems.append((i, raw.rstrip()))

print(f"\nUnclosed single-quoted strings in lines 6000+: {len(problems)}")
for lineno, content in problems[:30]:
    ctx = content[max(0,850):950] if len(content) > 850 else content[:150]
    print(f"  Line {lineno}: {ctx.encode('ascii','replace').decode()}")
