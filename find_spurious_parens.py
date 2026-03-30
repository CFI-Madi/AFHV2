import re, sys
sys.stdout.reconfigure(encoding='utf-8')

with open('Charlotte_Flight_Academy.html', 'r', encoding='utf-8') as f:
    lines = f.readlines()

# Look for the pattern: backtick followed by `)},` or `)`
# This would be a template literal incorrectly closed with an extra paren
# Only in quiz/question content (lines with admq or q_ch)
problems = []
for i, raw in enumerate(lines, 1):
    # Pattern: closing backtick followed by ) before }, or );
    # i.e. "`)" which is wrong — should be "`}" or "`," or "`);"
    matches = re.findall(r'`\)', raw)
    if matches:
        # Check if it's in a JS context (not HTML)
        if any(kw in raw for kw in ['admq', 'q_ch', 'ch9q', 'ch18q', 'explanation:`', 'question:`', 'options:[']):
            problems.append((i, raw.rstrip()))

print(f"Lines with spurious backtick-paren pattern: {len(problems)}")
for lineno, txt in problems:
    # Show context around the pattern
    idx = txt.find('`)')
    ctx = txt[max(0,idx-30):idx+30]
    print(f"  Line {lineno}: ...{ctx.encode('ascii','replace').decode()}...")

# Also check for apostrophes in single-quoted strings in ADM content
print("\nChecking for apostrophes in single-quoted strings (lines 6100+)...")
sq_apos = []
for i, raw in enumerate(lines[6099:], 6100):
    # Find single-quoted strings and check for unescaped apostrophes inside
    # Pattern: value between single quotes that contains a letter-apostrophe-letter
    for m in re.finditer(r"(?<![\\])'([^'\\]*(?:\\.[^'\\]*)*)'", raw):
        val = m.group(1)
        if re.search(r"[a-zA-Z]'[a-zA-Z]", val):
            sq_apos.append((i, val[:60]))
if sq_apos:
    for lineno, val in sq_apos[:10]:
        print(f"  Line {lineno}: '{val}'")
else:
    print("  None found")
