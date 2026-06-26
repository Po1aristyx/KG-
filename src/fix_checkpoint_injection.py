"""
修复所有 _ConvE.py 和 _ConvR.py 脚本中缺失的 checkpoint 保存逻辑。

问题根因：generate_downstream_scripts.py 中的替换字符串没有匹配上原脚本内容，
         导致 checkpoint 保存代码根本未被注入。

本脚本直接定位训练循环的 print 那一行，在其后插入 checkpoint 保存逻辑。
"""
import os
import re

KAMT_DIR = r"d:\Polaris\Documents\work4\DementiaHKG\DementiaHKG"
datasets = ['ADNI', 'AIBL', 'NACC', 'PPMI']
methods = ['ConvE', 'ConvR']

SAVE_BLOCK = """
    if (epoch + 1) % 10 == 0:
        torch.save({
            'epoch': epoch,
            'model_state_dict': model.state_dict(),
            'optimizer_state_dict': optimizer.state_dict()
        }, ckpt_path)
"""

for ds in datasets:
    for method in methods:
        fname = os.path.join(KAMT_DIR, f"{ds}_{method}.py")
        if not os.path.exists(fname):
            print(f"SKIP (not found): {fname}")
            continue

        with open(fname, 'r', encoding='utf-8') as f:
            content = f.read()

        # Check if checkpoint save already correctly injected
        if "'model_state_dict': model.state_dict()" in content and SAVE_BLOCK.strip() in content:
            print(f"OK (already fixed): {ds}_{method}.py")
            continue

        # Find the epoch print line inside the training loop and inject after it
        # Pattern: the print inside the for epoch loop
        pattern = r"(    if epoch % 10 == 0: print\(f\"Epoch \{epoch\+1\}/\{num_epochs\}.*?\"\))"
        replacement = r"\1" + "\n" + SAVE_BLOCK

        new_content, n = re.subn(pattern, replacement, content, flags=re.DOTALL)
        if n == 0:
            # Try alternate pattern (some scripts may differ)
            pattern2 = r'(    if epoch % 10 == 0: print.*?AUC \{te_auc:.4f\}"[)])'
            new_content, n = re.subn(pattern2, r"\1\n" + SAVE_BLOCK, content, flags=re.DOTALL)

        if n > 0:
            with open(fname, 'w', encoding='utf-8') as f:
                f.write(new_content)
            print(f"FIXED: {ds}_{method}.py  (injected checkpoint save)")
        else:
            print(f"WARNING: Could not find injection point in {ds}_{method}.py — manual check needed")
