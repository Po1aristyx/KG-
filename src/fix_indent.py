import glob
import json
import re
import os

base1 = r'd:\Polaris\Documents\work4\Baseline_CustomKG\Baseline&CustomKG\Baseline'
base2 = r'd:\Polaris\Documents\work4\DementiaHKG\DementiaHKG'
all_nbs = glob.glob(os.path.join(base1, '**/*.ipynb'), recursive=True) + glob.glob(os.path.join(base2, '*.ipynb'))

for nb in all_nbs:
    with open(nb, 'r', encoding='utf-8') as f:
        nb_data = json.load(f)
        
    modified = False
    for cell in nb_data.get('cells', []):
        if cell.get('cell_type') != 'code': continue
        new_source = []
        for line in cell.get('source', []):
            # Fix plt.close() indentation
            if 'plt.savefig' in line and 'plt.close()' in line:
                # Find the leading spaces
                leading_spaces = len(line) - len(line.lstrip())
                indent = " " * leading_spaces
                # Remove the existing newline + 4 spaces + plt.close() and replace with matching indent
                # It looks like: "plt.savefig('...', dpi=300)\n    plt.close()"
                line = re.sub(r'plt\.savefig\((.*?)\)\\n\s*plt\.close\(\)', f"plt.savefig(\\1)\\n{indent}plt.close()", line)
                modified = True
                
            # Change print frequency
            if 'print(f"Epoch {epoch' in line and 'if epoch % 10 == 0:' not in line:
                # Replace with one-liner if statement to preserve indentation
                line = line.replace('print(f"Epoch {epoch', 'if epoch % 10 == 0: print(f"Epoch {epoch')
                modified = True
                
            new_source.append(line)
        cell['source'] = new_source
        
    if modified:
        with open(nb, 'w', encoding='utf-8') as f:
            json.dump(nb_data, f, ensure_ascii=False, indent=1)
            
print("Fixed indentations and print frequencies.")
