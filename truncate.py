#!/usr/bin/env python3
# Truncate file to line 123 (pastPapers export ends)
with open('data/content.js', 'r', encoding='utf-8') as f:
    lines = f.readlines()

# Keep only first 123 lines
with open('data/content.js', 'w', encoding='utf-8') as f:
    f.writelines(lines[:123])

print(f"File truncated to 123 lines")
