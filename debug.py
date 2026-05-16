#!/usr/bin/env python3
# Read the entire file
with open('data/content.js', 'r', encoding='utf-8') as f:
    lines = f.readlines()

# Find where pastPapers export ends (close bracket on its own line)
# It should be around line 123
for i in range(120, min(130, len(lines))):
    print(f"Line {i+1}: {lines[i].rstrip()}")
