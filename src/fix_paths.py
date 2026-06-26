import os
import glob

files = glob.glob(r"d:\Polaris\Documents\work4\DementiaHKG\DementiaHKG\*_Conv*.py")

for f in files:
    with open(f, 'r', encoding='utf-8') as file:
        content = file.read()
    
    new_content = content.replace("E:/code/", "E:/code/dazuoyecode/")
    
    if new_content != content:
        with open(f, 'w', encoding='utf-8') as file:
            file.write(new_content)
        print(f"Fixed paths in {os.path.basename(f)}")
    else:
        print(f"No changes in {os.path.basename(f)}")
