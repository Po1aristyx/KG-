import os
import re

md_path = r"C:\Users\Polaris\.gemini\antigravity\brain\6c3d014b-c0c0-4cdb-82e8-556ec89d6da8\Technical_Report.md"
out_md = r"d:\Polaris\Documents\work4\Technical_Report_clean.md"

with open(md_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Fix image paths for Pandoc: remove 'file:///'
content = content.replace("file:///", "")

# Remove the markdown link to ConvKAMT_architecture.md since it is not a valid image
content = re.sub(r'!\[.*?\]\(.*?ConvKAMT_architecture\.md\)', '', content)
# Also standard markdown links to .md files
content = re.sub(r'\[.*?\]\(.*?\.md\)', '', content)

# Pandoc math formatting: ensure display math is properly spaced
# Pandoc prefers math blocks to be separated by newlines
content = content.replace("\\[", "\n$$\n")
content = content.replace("\\]", "\n$$\n")

# Add a title block for Pandoc
title_block = """---
title: KG大作业实验报告 (ConvKAMT)
author: 童逸轩 (2023337621312)
---

"""
content = title_block + content

with open(out_md, 'w', encoding='utf-8') as f:
    f.write(content)

print(f"Clean markdown written to {out_md}")
