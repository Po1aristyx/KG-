# Read and print reference docx structure
import docx
import sys

doc = docx.Document(r"D:\Polaris\Documents\work4\2023337621312 童逸轩 智能理论优化课设.docx")

print("=== STYLES USED ===")
styles_used = set()
for para in doc.paragraphs:
    styles_used.add(para.style.name)
print(styles_used)

print("\n=== PARAGRAPH STRUCTURE (first 80 paragraphs) ===")
for i, para in enumerate(doc.paragraphs[:80]):
    if para.text.strip():
        print(f"[{i}] Style='{para.style.name}' | Text={para.text[:80]}")

print("\n=== PAGE SETUP ===")
section = doc.sections[0]
print(f"Page width: {section.page_width.cm:.2f}cm")
print(f"Page height: {section.page_height.cm:.2f}cm")
print(f"Left margin: {section.left_margin.cm:.2f}cm")
print(f"Right margin: {section.right_margin.cm:.2f}cm")
print(f"Top margin: {section.top_margin.cm:.2f}cm")
print(f"Bottom margin: {section.bottom_margin.cm:.2f}cm")

print("\n=== FONT INFO (first 10 runs) ===")
count = 0
for para in doc.paragraphs:
    for run in para.runs:
        if run.text.strip() and count < 10:
            print(f"Font: {run.font.name}, Size: {run.font.size}, Bold: {run.font.bold}")
            count += 1
