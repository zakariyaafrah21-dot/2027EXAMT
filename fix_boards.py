#!/usr/bin/env python3
import sys

# Read the file
with open('data/content.js', 'r', encoding='utf-8') as f:
    content = f.read()

# Replace all AQA boards with Edexcel
new_content = content.replace("board: 'AQA'", "board: 'Edexcel'")

# Write back
with open('data/content.js', 'w', encoding='utf-8') as f:
    f.write(new_content)

print("Done! All AQA boards changed to Edexcel")
