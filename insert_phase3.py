import os, re

with open('C:/claude code/Airplane Flying Handbook/Charlotte_Flight_Academy.html', 'r', encoding='utf-8') as f:
    html = f.read()

with open('C:/claude code/Airplane Flying Handbook/phase3_buffer.js', 'r', encoding='utf-8') as f:
    buf = f.read()

INSERT_MARKER = '// ============================================================\n// END PHASE 2\n// ============================================================'

idx = html.find(INSERT_MARKER)
if idx == -1:
    print('ERROR: END PHASE 2 marker not found')
    exit(1)

# Insert Phase 3 content AFTER the END PHASE 2 block (and before GameEngine.init())
insert_pos = idx + len(INSERT_MARKER)

wrapper = '\n\n// ============================================================\n// PHASE 3 — TIER 3 + KNOWLEDGE TEST SIMULATOR + MANEUVERS\n// ============================================================\n' + buf + '\n'

new_html = html[:insert_pos] + wrapper + html[insert_pos:]

with open('C:/claude code/Airplane Flying Handbook/Charlotte_Flight_Academy.html', 'w', encoding='utf-8') as f:
    f.write(new_html)

print(f'Phase 3 inserted: {len(buf):,} bytes of JS')
print(f'Final HTML size: {os.path.getsize("C:/claude code/Airplane Flying Handbook/Charlotte_Flight_Academy.html"):,} bytes ({os.path.getsize("C:/claude code/Airplane Flying Handbook/Charlotte_Flight_Academy.html")/1024:.1f} KB)')
