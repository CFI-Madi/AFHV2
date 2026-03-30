import sys
sys.stdout.reconfigure(encoding='utf-8')

with open('Charlotte_Flight_Academy.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Find the script block
script_start = content.find('<script>')
script_end   = content.rfind('</script>')
script = content[script_start:script_end]

# State machine: track single/double-quoted strings that span lines
# Report any line where we're still inside a ' or " string at the newline
NORMAL = 0; SINGLE = 1; DOUBLE = 2; BACKTICK = 3; LINE_COMMENT = 4; BLOCK_COMMENT = 5

state = NORMAL
i = 0
n = len(script)
line_num = script_start  # just for context
problems = []

# Track line numbers
lines_in_script = script.split('\n')
char_pos = 0
line_idx = 0

for line_idx, line in enumerate(lines_in_script):
    state_at_start = state
    j = 0
    while j < len(line):
        ch = line[j]
        nch = line[j+1] if j+1 < len(line) else ''

        if state == NORMAL:
            if ch == '/' and nch == '/':
                state = LINE_COMMENT
            elif ch == '/' and nch == '*':
                state = BLOCK_COMMENT
                j += 1
            elif ch == "'":
                state = SINGLE
            elif ch == '"':
                state = DOUBLE
            elif ch == '`':
                state = BACKTICK
        elif state == SINGLE:
            if ch == '\\':
                j += 1  # skip escaped char
            elif ch == "'":
                state = NORMAL
        elif state == DOUBLE:
            if ch == '\\':
                j += 1
            elif ch == '"':
                state = NORMAL
        elif state == BACKTICK:
            if ch == '\\':
                j += 1
            elif ch == '`':
                state = NORMAL
            # ${...} in template literals — simplified: don't track nested
        elif state == LINE_COMMENT:
            pass  # ends at newline (handled below)
        elif state == BLOCK_COMMENT:
            if ch == '*' and nch == '/':
                state = NORMAL
                j += 1
        j += 1

    # At end of line: if in SINGLE or DOUBLE state, that's a problem
    if state == SINGLE:
        abs_line = script[:script.find(line)].count('\n') + 1 if line_idx < 5000 else line_idx
        problems.append((line_idx + 1, 'SINGLE', line[:120]))
        # Treat newline as ending the string to continue scanning
        state = NORMAL
    elif state == DOUBLE:
        problems.append((line_idx + 1, 'DOUBLE', line[:120]))
        state = NORMAL

    # LINE_COMMENT ends at newline
    if state == LINE_COMMENT:
        state = NORMAL

print(f"Multi-line single/double-quoted strings found: {len(problems)}")
for lineno, qtype, txt in problems[:20]:
    actual_line = script_start // 1 + lineno  # approximate
    print(f"  Script line {lineno} ({qtype}): {txt.encode('ascii','replace').decode()}")
