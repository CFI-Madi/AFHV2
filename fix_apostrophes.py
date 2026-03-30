"""
Fix unescaped apostrophes inside single-quoted JavaScript strings.
Uses a state machine to distinguish:
  - Template literals (backtick strings): apostrophes are SAFE, leave alone
  - Single-quoted JS strings: apostrophes in contractions must be escaped as \'
  - Double-quoted JS strings: apostrophes are SAFE, leave alone
  - Outside strings (JS code / HTML): leave alone

Apostrophe heuristic: when in a single-quoted string, if we see '
followed by a letter (a-z), it's a contraction apostrophe and needs escaping.
If followed by anything else (comma, space, bracket, etc.) it ends the string.
"""

with open('C:/claude code/Airplane Flying Handbook/Charlotte_Flight_Academy.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Only process the <script> block
script_start = content.find('<script>')
script_end   = content.rfind('</script>') + len('</script>')
before = content[:script_start]
script = content[script_start:script_end]
after  = content[script_end:]

# State machine
NORMAL   = 'normal'
SINGLE   = 'single'   # inside '...'
DOUBLE   = 'double'   # inside "..."
TEMPLATE = 'template' # inside `...`
COMMENT_LINE  = 'comment_line'   # inside //
COMMENT_BLOCK = 'comment_block'  # inside /* */

state = NORMAL
out   = []
i     = 0
n     = len(script)
fixes = 0

while i < n:
    ch   = script[i]
    next_ch = script[i+1] if i+1 < n else ''

    if state == NORMAL:
        if ch == '/' and next_ch == '/':
            state = COMMENT_LINE
            out.append(ch)
        elif ch == '/' and next_ch == '*':
            state = COMMENT_BLOCK
            out.append(ch)
        elif ch == "'":
            state = SINGLE
            out.append(ch)
        elif ch == '"':
            state = DOUBLE
            out.append(ch)
        elif ch == '`':
            state = TEMPLATE
            out.append(ch)
        else:
            out.append(ch)

    elif state == COMMENT_LINE:
        out.append(ch)
        if ch == '\n':
            state = NORMAL

    elif state == COMMENT_BLOCK:
        out.append(ch)
        if ch == '*' and next_ch == '/':
            out.append(next_ch)
            i += 1
            state = NORMAL

    elif state == SINGLE:
        if ch == '\\':
            # Already-escaped character — consume two chars
            out.append(ch)
            if next_ch:
                out.append(next_ch)
                i += 1
        elif ch == "'":
            # Is this the end of the string, or a contraction apostrophe?
            # If the next character is a letter (a-z, A-Z), it's a contraction.
            if next_ch and (next_ch.isalpha()):
                # Contraction apostrophe — escape it and stay in SINGLE state
                out.append("\\'")
                fixes += 1
            else:
                # End of string
                out.append(ch)
                state = NORMAL
        elif ch == '\n':
            # Unclosed single-quoted string hit a newline — shouldn't happen in well-formed JS
            # but treat as end of string to avoid runaway
            out.append(ch)
            state = NORMAL
        else:
            out.append(ch)

    elif state == DOUBLE:
        if ch == '\\':
            out.append(ch)
            if next_ch:
                out.append(next_ch)
                i += 1
        elif ch == '"':
            out.append(ch)
            state = NORMAL
        else:
            out.append(ch)

    elif state == TEMPLATE:
        # Template literals can span many lines and contain anything
        # We do NOT modify content inside template literals
        if ch == '\\':
            out.append(ch)
            if next_ch:
                out.append(next_ch)
                i += 1
        elif ch == '`':
            out.append(ch)
            state = NORMAL
        else:
            out.append(ch)

    i += 1

fixed_script = ''.join(out)
new_content = before + fixed_script + after

with open('C:/claude code/Airplane Flying Handbook/Charlotte_Flight_Academy.html', 'w', encoding='utf-8') as f:
    f.write(new_content)

import os
final_size = os.path.getsize('C:/claude code/Airplane Flying Handbook/Charlotte_Flight_Academy.html')
print(f'Apostrophe fixes applied: {fixes}')
print(f'Final file size: {final_size:,} bytes ({final_size/1024:.1f} KB)')
print(f'State at end of script: {state} (should be "normal")')
