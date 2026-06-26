import docx
from docx.shared import Pt, Inches
import os
import re

# File paths
md_path = r"C:\Users\Polaris\.gemini\antigravity\brain\6c3d014b-c0c0-4cdb-82e8-556ec89d6da8\Technical_Report.md"
doc_path = r"D:\Polaris\Documents\work4\2023337621312 童逸轩 智能理论优化课设.docx"
out_path = r"D:\Polaris\Documents\dazuoye\最终提交文件_童逸轩\2023337621312_童逸轩_KG实验报告.docx"

# Load existing docx
doc = docx.Document(doc_path)

# Add a page break to separate old content from new content
doc.add_page_break()

# Helper function to add styled headings without relying on built-in style names
def add_custom_heading(text, size_pt, bold=True, center=False):
    p = doc.add_paragraph()
    if center:
        p.alignment = 1 # Center
    run = p.add_run(text)
    run.font.size = Pt(size_pt)
    run.font.bold = bold

# Add a title for the new section
add_custom_heading('KG大作业实验报告 (ConvKAMT)', 18, center=True)

# Read markdown content
with open(md_path, 'r', encoding='utf-8') as f:
    md_lines = f.readlines()

for line in md_lines:
    line = line.strip()
    if not line:
        continue
    
    # Check for headings
    if line.startswith('# '):
        add_custom_heading(line[2:], 16)
    elif line.startswith('## '):
        add_custom_heading(line[3:], 14)
    elif line.startswith('### '):
        add_custom_heading(line[4:], 12)
    # Check for images
    elif line.startswith('![') and '](' in line:
        match = re.search(r'!\[.*?\]\((.*?)\)', line)
        if match:
            img_url = match.group(1)
            # Remove file:/// prefix if exists
            if img_url.startswith('file:///'):
                img_url = img_url[8:]
            # Ensure path separators are correct
            img_url = os.path.normpath(img_url)
            
            try:
                doc.add_picture(img_url, width=Inches(6.0))
                # Add a caption
                caption_text = re.search(r'!\[(.*?)\]', line).group(1)
                caption = doc.add_paragraph(caption_text)
                caption.alignment = 1 # Center
            except Exception as e:
                p = doc.add_paragraph()
                p.add_run(f"[Image missing: {img_url}]").italic = True
    # Check for bold text lines (often used for short descriptions)
    elif line.startswith('**') and line.endswith('**'):
        p = doc.add_paragraph()
        p.add_run(line[2:-2]).bold = True
    # Check for lists
    elif line.startswith('- ') or line.startswith('* '):
        try:
            doc.add_paragraph(line[2:], style='List Bullet')
        except:
            doc.add_paragraph(f"• {line[2:]}")
    elif re.match(r'^\d+\.\s', line):
        doc.add_paragraph(re.sub(r'^\d+\.\s', '', line))
    # Normal paragraphs
    else:
        # Simple bold/italic parsing inside the paragraph (basic support)
        p = doc.add_paragraph()
        parts = re.split(r'(\*\*.*?\*\*|\*.*?\*)', line)
        for part in parts:
            if part.startswith('**') and part.endswith('**'):
                p.add_run(part[2:-2]).bold = True
            elif part.startswith('*') and part.endswith('*'):
                p.add_run(part[1:-1]).italic = True
            else:
                p.add_run(part)

# Save the updated document
doc.save(out_path)
print(f"Successfully generated DOCX report at: {out_path}")
