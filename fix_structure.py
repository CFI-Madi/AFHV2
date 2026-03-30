"""
Fix structural issues in Charlotte_Flight_Academy.html:
1. Close the MODULES array before 'const m_ch8'
2. Fix chapDone() to handle both 'm_ch2' and 'ch2' ID styles
3. Fix the quizzesCompleted lookup to handle m_ prefix
"""

with open('C:/claude code/Airplane Flying Handbook/Charlotte_Flight_Academy.html', 'r', encoding='utf-8') as f:
    content = f.read()

original_size = len(content)

# Fix 1: Insert ]; before 'const m_ch8'
marker = '\n// ── Ch 8: Airport Traffic Patterns'
if marker in content:
    content = content.replace(marker, '\n];\n' + marker)
    print('Fix 1 applied: closed MODULES array before ch8')
else:
    print('Fix 1 SKIPPED: marker not found')

# Fix 2: Fix chapDone function to handle both ID formats
old_chapDone = "const chapDone = (ch) => {\n      const m = MODULES.find(x => x.id === ch);"
new_chapDone = "const chapDone = (ch) => {\n      const m = MODULES.find(x => x.id === ch || x.id === 'm_' + ch);"
if old_chapDone in content:
    content = content.replace(old_chapDone, new_chapDone, 1)
    print('Fix 2 applied: chapDone handles m_ prefix')
else:
    print('Fix 2 SKIPPED: pattern not found')

# Fix 3: Fix the quizzesCompleted lookup in lesson screen
# The completeQuiz and related calls use m.id which may be 'm_ch2' -
# but the display and achievement checks reference 'ch2' - fix chapDone was the main issue

# Fix 4: Make the modules with m_ prefix also match the achievements
# The achievement IDs are like 'ch2_complete' but they check MODULES by id 'ch2'
# After fix 2, chapDone('ch2') will find m_ch2. But earn('ch2_complete') is correct.
# Also need to fix: MODULES.find(m => m.id==='ch2') calls in checkAchievements preflight/emergency
old_ch2_find = "MODULES.find(m => m.id==='ch2') || {sections:[]})"
new_ch2_find = "MODULES.find(m => m.id==='ch2' || m.id==='m_ch2') || {sections:[]})"
if old_ch2_find in content:
    content = content.replace(old_ch2_find, new_ch2_find)
    print('Fix 4a applied: ch2 find with m_ fallback')

old_ch18_find = "MODULES.find(m => m.id==='ch18') || {sections:[]})"
# ch18 uses id:'ch18' directly, no fix needed

# Fix 5: The getModuleProgress function uses moduleId which comes from m.id
# Since ch8/ch9/ch18 use 'ch8' etc and old ones use 'm_ch2', everything is self-consistent
# except checkAchievements which hardcodes 'ch2' etc.

with open('C:/claude code/Airplane Flying Handbook/Charlotte_Flight_Academy.html', 'w', encoding='utf-8') as f:
    f.write(content)

print(f'File updated: {original_size} -> {len(content)} bytes (+{len(content)-original_size})')
