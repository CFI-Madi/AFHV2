import os

with open('C:/claude code/Airplane Flying Handbook/Charlotte_Flight_Academy.html', 'r', encoding='utf-8') as f:
    html = f.read()

with open('C:/claude code/Airplane Flying Handbook/adm_buffer.js', 'r', encoding='utf-8') as f:
    buf = f.read()

INSERT_MARKER = 'GameEngine.init();'
idx = html.find(INSERT_MARKER)
if idx == -1:
    print('ERROR: GameEngine.init() marker not found')
    exit(1)

wrapper = '\n// ============================================================\n// ADM MODULE + EXTRA QUESTIONS\n// ============================================================\n' + buf + '\n// END ADM\n\n'

new_html = html[:idx] + wrapper + html[idx:]

with open('C:/claude code/Airplane Flying Handbook/Charlotte_Flight_Academy.html', 'w', encoding='utf-8') as f:
    f.write(new_html)

size = os.path.getsize('C:/claude code/Airplane Flying Handbook/Charlotte_Flight_Academy.html')
print(f'Inserted {len(buf):,} bytes of JS')
print(f'Final HTML: {size:,} bytes ({size/1024:.1f} KB)')
