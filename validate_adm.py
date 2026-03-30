import re, os, sys
sys.stdout.reconfigure(encoding='utf-8')

with open('Charlotte_Flight_Academy.html', 'r', encoding='utf-8') as f:
    content = f.read()
lines = content.split('\n')

print('=' * 60)
print('ADM + EXTRA QUESTIONS VALIDATION')
print('=' * 60)

# 1. Duplicate const declarations
declarations = {}
for i, line in enumerate(lines, 1):
    m = re.match(r'\s*const\s+([A-Z_][A-Z_0-9]*)\s*=', line)
    if m:
        declarations.setdefault(m.group(1), []).append(i)
dups = {k:v for k,v in declarations.items() if len(v)>1}
print(f'\n1. Duplicate const declarations: {len(dups)}')
if dups:
    for k,v in dups.items(): print(f'   {k}: lines {v}')
else:
    print('   CLEAN')

# 2. Brace balance
script = content[content.find('<script>'):content.rfind('</script>')]
opens  = script.count('{')
closes = script.count('}')
print(f'\n2. Brace balance: {opens} / {closes} / diff {opens-closes}')
print('   ' + ('OK' if opens == closes else 'MISMATCH'))

# 3. Escape sequences
U8_pat = re.compile(r'[\\]U[0-9a-fA-F]{8}')
u4_pat = re.compile(r'[\\]u[0-9a-fA-F]{4}')
problems = []
for i, raw in enumerate(lines, 1):
    for m_e in U8_pat.finditer(raw): problems.append((i, repr(m_e.group(0))))
    for m_e in u4_pat.finditer(raw): problems.append((i, repr(m_e.group(0))))
print(f'\n3. Suspicious escape sequences: {len(problems)}')
if problems:
    for p in problems[:5]: print(f'   Line {p[0]}: {p[1]}')
else:
    print('   CLEAN')

# 4. Total question count (all formats)
q1 = set(re.findall(r"id:'(q_ch\d+_\d+)'", content))
q2 = set(re.findall(r"id:'(ch\d+q\d+)'", content))
q3 = set(re.findall(r"id:`(ch\d+q\d+)`", content))
q4 = set(re.findall(r"id:'(admq\d+)'", content))
q5 = set(re.findall(r"id:`(admq\d+)`", content))
all_q = q1 | q2 | q3 | q4 | q5
print(f'\n4. Total quiz questions: {len(all_q)}')
print(f'   Phase1 (q_chN_N): {len(q1)}')
print(f'   Phase2/3 single: {len(q2)}')
print(f'   Phase2/3 backtick: {len(q3)}')
print(f'   ADM questions: {len(q4|q5)}')

# 5. New questions by chapter
for ch, pat in [('Ch3','q_ch3_'), ('Ch5','q_ch5_'), ('Ch6','q_ch6_'),
                ('Ch9 new','ch9q2'), ('Ch18 new','ch18q2')]:
    matches = [q for q in all_q if pat in q]
    print(f'   {ch} new questions: {len(matches)}')

# 6. ADM module
adm_present = "id:'adm'" in content
adm_secs    = 'adms1' in content and 'adms2' in content and 'adms3' in content
adm_svg     = 'DIAGRAMS.hazardousAttitudes' in content
print(f"\n5. ADM module present: {'YES' if adm_present else 'NO'}")
print(f"   ADM sections: {'YES' if adm_secs else 'MISSING'}")
print(f"   hazardousAttitudes SVG: {'YES' if adm_svg else 'MISSING'}")

# 7. Total modules
mod_s = set(re.findall(r"id:'((?:m_)?ch\d+|adm)'", content))
mod_b = set(re.findall(r"id:`((?:m_)?ch\d+|adm)`", content))
all_mods = sorted(mod_s | mod_b)
print(f"\n6. Total modules: {len(all_mods)}")
print(f"   IDs: {all_mods}")

# 8. File size
size = os.path.getsize('Charlotte_Flight_Academy.html')
print(f'\n7. File size: {size:,} bytes ({size/1024:.1f} KB)')
print('\n' + '=' * 60)
