import re, os

with open('Charlotte_Flight_Academy.html', 'r', encoding='utf-8') as f:
    content = f.read()
lines = content.split('\n')

print('=' * 60)
print('PHASE 3 VALIDATION')
print('=' * 60)

# 1. Duplicate const declarations
declarations = {}
for i, line in enumerate(lines, 1):
    m = re.match(r'\s*const\s+([A-Z_][A-Z_0-9]*)\s*=', line)
    if m:
        name = m.group(1)
        declarations.setdefault(name, []).append(i)
dups = {k:v for k,v in declarations.items() if len(v)>1}
print(f'\n1. Duplicate const declarations: {len(dups)} found')
for k,v in dups.items():
    print(f'   {k}: lines {v}')
if not dups:
    print('   CLEAN')

# 2. Brace balance
script_start = content.find('<script>')
script_end   = content.rfind('</script>')
script = content[script_start:script_end]
opens  = script.count('{')
closes = script.count('}')
print(f'\n2. Brace balance: {opens} open / {closes} close / diff {opens-closes}')
print('   ' + ('OK' if opens == closes else 'MISMATCH'))

# 3. Escape sequence scan (using scan_escapes.py approach)
U8_pat = re.compile(r'[\\]U[0-9a-fA-F]{8}')
u4_pat = re.compile(r'[\\]u[0-9a-fA-F]{4}')
problems = []
for i, raw in enumerate(lines, 1):
    for m_esc in U8_pat.finditer(raw):
        problems.append((i, m_esc.start()+1, repr(m_esc.group(0))))
    for m_esc in u4_pat.finditer(raw):
        problems.append((i, m_esc.start()+1, repr(m_esc.group(0))))
print(f'\n3. Suspicious escape sequences: {len(problems)}')
for p in problems[:10]:
    print(f'   Line {p[0]} col {p[1]}: {p[2]}')
if not problems:
    print('   CLEAN')

# 4. Module count
mod_ids = re.findall(r"id:'((?:m_)?ch\d+)'", content)
unique_mods = sorted(set(mod_ids))
print(f'\n4. Total modules: {len(unique_mods)}')
print(f'   IDs: {unique_mods}')

# 5. Quiz question count — count unique question ids
q_ids = re.findall(r"id:'((?:m_)?ch\d+q\d+)'", content)
print(f'\n5. Quiz questions: {len(set(q_ids))} unique (by id pattern)')

# 6. SVG diagram count
svg_keys = re.findall(r'DIAGRAMS[.](\w+)\s*=', content)
print(f'\n6. SVG diagrams: {len(svg_keys)}')
print(f'   Keys: {svg_keys}')

# 7. NTSB case count
case_ids = re.findall(r"id:'(case\d+)'", content)
print(f'\n7. NTSB cases: {len(case_ids)}')
print(f'   IDs: {case_ids}')

# 8. Phase 3 feature presence
features = {
    'Ch13 module':     "id:'ch13'",
    'Ch14 module':     "id:'ch14'",
    'Ch15 module':     "id:'ch15'",
    'Ch16 module':     "id:'ch16'",
    'Ch17 module':     "id:'ch17'",
    'Test simulator':  'Screens._testState',
    'Maneuver cards':  'Screens.maneuvers',
    'Dashboard patch': '_p3OrigDash',
    'Router patch':    '_p3OrigNav',
    'Ach override':    '_p3OrigCheckAch',
}
print('\n8. Phase 3 features:')
for label, term in features.items():
    print(f'   {label}: {"OK" if term in content else "MISSING"}')

# 9. File size
size = os.path.getsize('Charlotte_Flight_Academy.html')
print(f'\n9. File size: {size:,} bytes ({size/1024:.1f} KB)')
print('\n' + '=' * 60)
