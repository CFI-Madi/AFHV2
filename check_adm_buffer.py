import re, sys, os
sys.stdout.reconfigure(encoding='utf-8')

with open('adm_buffer.js', 'r', encoding='utf-8') as f:
    content = f.read()

# Find all MODULES.find() calls
finds = re.findall(r"MODULES\.find\([^)]+\)", content)
print("MODULES.find() calls:")
for f in finds:
    print(" ", f.encode('ascii','replace').decode())

# Check for literal backslash-U or backslash-u{ patterns
U8_pat = re.compile(r'[\\]U[0-9a-fA-F]{8}')
u4_pat = re.compile(r'[\\]u[0-9a-fA-F]{4}')
bad_U8 = U8_pat.findall(content)
bad_u4 = u4_pat.findall(content)
print(f"\nBackslash-U8 patterns: {len(bad_U8)}")
print(f"Backslash-u4 patterns: {len(bad_u4)}")

# Check module IDs used
mod_ids = re.findall(r"m\.id\s*===\s*['\"]([^'\"]+)['\"]", content)
print(f"\nModule IDs referenced: {mod_ids}")

print(f"\nFile size: {os.path.getsize('adm_buffer.js'):,} bytes ({os.path.getsize('adm_buffer.js')/1024:.1f} KB)")
