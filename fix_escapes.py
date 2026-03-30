import re, sys

filename = sys.argv[1]
with open(filename, 'r', encoding='utf-8') as f:
    content = f.read()

prefix = chr(92) + 'U'
pattern = re.compile(r'\\u\{([0-9a-fA-F]+)\}')
fixed = pattern.sub(lambda m: prefix + m.group(1).zfill(8), content)

with open(filename, 'w', encoding='utf-8') as f:
    f.write(fixed)

print('Fixed', len(pattern.findall(content)), 'occurrences in', filename)
