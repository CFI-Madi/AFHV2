import re, os

with open('Charlotte_Flight_Academy.html', 'r', encoding='utf-8') as f:
    content = f.read()

# ---------------------------------------------------------------
# Step 1: Report what we find
# ---------------------------------------------------------------
# Look for the 2-character sequence backslash + U followed by 8 hex digits
# (Python-style unicode escapes that are illegal in JS)
# In the regex below we escape the backslash with \\
U8_pattern = re.compile(r'\\U[0-9a-fA-F]{8}')
u4_pattern = re.compile(r'\\u[0-9a-fA-F]{4}')

U8_matches = [(m.start(), m.group()) for m in U8_pattern.finditer(content)]
u4_matches = [(m.start(), m.group()) for m in u4_pattern.finditer(content)]

print(f'Python-style capital-U 8-digit escapes found: {len(U8_matches)}')
for pos, m in U8_matches[:20]:
    ln = content[:pos].count('\n') + 1
    # show context
    snippet = content[max(0,pos-20):pos+20].replace('\n','|')
    print(f'  Line {ln}: ...{snippet}...')

print(f'\nLiteral lowercase-u 4-digit escapes found: {len(u4_matches)}')
for pos, m in u4_matches[:20]:
    ln = content[:pos].count('\n') + 1
    snippet = content[max(0,pos-20):pos+20].replace('\n','|')
    print(f'  Line {ln}: ...{snippet}...')

# ---------------------------------------------------------------
# Step 2: Fix — convert both to actual unicode characters
# ---------------------------------------------------------------
def replace_U8(m):
    cp = int(m.group(0)[2:], 16)   # skip the \U prefix
    return chr(cp)

def replace_u4(m):
    cp = int(m.group(0)[2:], 16)   # skip the \u prefix
    return chr(cp)

fixed = U8_pattern.sub(replace_U8, content)
fixed = u4_pattern.sub(replace_u4, fixed)

# ---------------------------------------------------------------
# Step 3: Verify no stragglers
# ---------------------------------------------------------------
remaining_U8 = U8_pattern.findall(fixed)
remaining_u4 = u4_pattern.findall(fixed)
print(f'\nAfter fix:')
print(f'  Remaining \\U8 escapes: {len(remaining_U8)}')
print(f'  Remaining \\u4 escapes: {len(remaining_u4)}')

# ---------------------------------------------------------------
# Step 4: Write back
# ---------------------------------------------------------------
with open('Charlotte_Flight_Academy.html', 'w', encoding='utf-8') as f:
    f.write(fixed)

# ---------------------------------------------------------------
# Step 5: Brace balance + file size
# ---------------------------------------------------------------
script_start = fixed.find('<script>')
script_end   = fixed.rfind('</script>')
script = fixed[script_start:script_end]
opens  = script.count('{')
closes = script.count('}')
print(f'\nBraces: {opens} open / {closes} close / diff {opens - closes}')
size = os.path.getsize('Charlotte_Flight_Academy.html')
print(f'File size: {size:,} bytes ({size/1024:.1f} KB)')
