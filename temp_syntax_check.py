from pathlib import Path
import re

path = Path('data/content.js')
text = path.read_text(encoding='utf-8')
lines = text.splitlines()

isolated = [(i+1, line) for i, line in enumerate(lines) if line.strip() == ':']

patterns = {
    'bad_object_colon_separator': re.compile(r'}\s*,\s*\n\s*:\s*\n\s*{'),
    'double_comma': re.compile(r',\s*,+'),
    'colon_missing_value': re.compile(r"\b[a-zA-Z0-9_]+\s*:\s*(?:,|\}|\]|$)"),
}

print('isolated_colon_lines:', isolated)
for name, pat in patterns.items():
    hits = list(pat.finditer(text))
    print(f'{name}: {len(hits)}')
    for hit in hits[:5]:
        start = hit.start()
        line_no = text.count('\n', 0, start) + 1
        print('  line', line_no, repr(hit.group(0)))

stack = []
openers = {'{': '}', '[': ']', '(': ')'}
closers = {v: k for k, v in openers.items()}

in_string = None
escape = False
line = 1
col = 0
for ch in text:
    if ch == '\n':
        line += 1
        col = 0
        continue
    col += 1
    if in_string:
        if escape:
            escape = False
        elif ch == '\\':
            escape = True
        elif ch == in_string:
            in_string = None
        continue
    if ch in ('"', "'", '`'):
        in_string = ch
        continue
    if ch in openers:
        stack.append((ch, line, col))
    elif ch in closers:
        if not stack:
            stack.append(('UNMATCHED', line, col))
            break
        last, l, c = stack[-1]
        if last == closers[ch]:
            stack.pop()
        else:
            stack.append(('MISMATCH', line, col))
            break

print('unmatched_stack_len:', len(stack))
for item in stack[:10]:
    print(item)
