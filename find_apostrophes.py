import re, sys
sys.stdout = open('apostrophe_report.txt', 'w', encoding='utf-8')

with open('Charlotte_Flight_Academy.html', 'r', encoding='utf-8') as f:
    lines = f.readlines()

contractions = [
    "it's", "don't", "won't", "can't", "isn't", "doesn't", "that's",
    "pilot's", "aircraft's", "student's", "engine's", "here's", "there's",
    "you'll", "they'll", "we'll", "you've", "they've", "let's", "who's",
    "what's", "we're", "you're", "they're", "aren't", "wasn't", "weren't",
    "hadn't", "couldn't", "wouldn't", "shouldn't", "didn't", "hasn't",
    "haven't", "it'll", "he's", "she's", "plane's", "system's",
    "propeller's", "governor's", "instructor's", "airport's", "runway's",
    "checklist's", "aircraft's"
]

# Only flag lines that are JS object property values (quiz options/questions/explanations)
# These are the dangerous ones - inside single-quoted JS strings
js_property_pattern = re.compile(r"^\s+\{id:'|options:\[|question:'|explanation:'|correct:|options:\['|title:'|subtitle:'|desc:'")

hits = []
for i, line in enumerate(lines, 1):
    line_lower = line.lower()
    for c in contractions:
        if c in line_lower:
            hits.append((i, c, line.rstrip()))
            break

print(f'Total suspect lines: {len(hits)}\n')
for ln, c, txt in hits:
    print(f'Line {ln:5} [{c:15}]: {txt[:150]}')

sys.stdout.close()
print("Report written to apostrophe_report.txt", file=sys.stderr)
