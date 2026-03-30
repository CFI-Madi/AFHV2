"""
Insert Phase 2 buffer content into Charlotte_Flight_Academy.html
immediately before 'GameEngine.init();'
"""

html_path = 'C:/claude code/Airplane Flying Handbook/Charlotte_Flight_Academy.html'
buf_path  = 'C:/claude code/Airplane Flying Handbook/phase2_buffer.js'

with open(html_path, 'r', encoding='utf-8') as f:
    html = f.read()

with open(buf_path, 'r', encoding='utf-8') as f:
    buf = f.read()

INSERT_MARKER = 'GameEngine.init();'
idx = html.find(INSERT_MARKER)
if idx < 0:
    print('ERROR: insert marker not found')
    exit(1)

# Wrap with clear comment markers
wrapper = (
    '\n// ============================================================\n'
    '// PHASE 2 — TIER 2 CHAPTERS\n'
    '// ============================================================\n'
    + buf +
    '\n// ============================================================\n'
    '// END PHASE 2\n'
    '// ============================================================\n'
)

new_html = html[:idx] + wrapper + html[idx:]

with open(html_path, 'w', encoding='utf-8') as f:
    f.write(new_html)

import os
final_size = os.path.getsize(html_path)
print(f'Inserted {len(buf):,} chars of Phase 2 content')
print(f'Final HTML: {final_size:,} bytes ({final_size/1024:.1f} KB)')
print(f'Under 2MB: {final_size < 2*1024*1024}')
