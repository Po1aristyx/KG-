import os

def generate_script(ds, method):
    base_file = f"DementiaHKG/DementiaHKG/{ds}_DementiaHKG.py"
    if not os.path.exists(base_file):
        print(f"Base file {base_file} not found. Skipping.")
        return
        
    with open(base_file, 'r', encoding='utf-8') as f:
        content = f.read()
        
    # Replace embedding loading
    content = content.replace(f'"{ds}-DementiaHKG-Embeddings.npy"', f'"{ds}-{method}-Embeddings.npy"')
    content = content.replace(f'"{ds}-DementiaHKG-Entity2ID.json"', f'"{ds}-{method}-Entity2ID.json"')
    
    # Check if already completed to skip
    skip_logic = f"""
import os
import sys
import torch
log_file_check = "log_{ds}_{method}.txt"
if os.path.exists(log_file_check):
    with open(log_file_check, 'r', encoding='utf-8', errors='ignore') as f:
        if "=== Final Validation Metrics ===" in f.read():
            print(f"[{ds} {method}] Already completed. Skipping.")
            sys.exit(0)
            
os.makedirs("checkpoints", exist_ok=True)
ckpt_path = f"checkpoints/ckpt_kamt_{ds}_{method}.pth"

"""
    # Find the beginning of training loop
    train_loop_start = "for epoch in range(num_epochs):"
    
    new_train_loop = f"""start_epoch = 0
if os.path.exists(ckpt_path):
    ckpt = torch.load(ckpt_path, map_location=device)
    model.load_state_dict(ckpt['model_state_dict'])
    optimizer.load_state_dict(ckpt['optimizer_state_dict'])
    start_epoch = ckpt['epoch'] + 1
    print(f"Resumed from epoch {{start_epoch}}")

for epoch in range(start_epoch, num_epochs):"""
    
    content = content.replace(train_loop_start, new_train_loop)
    
    content = content.replace('f"test Loss: {test_loss:.4f}, test AUC: {test_auc:.4f}")', '''f"test Loss: {test_loss:.4f}, test AUC: {test_auc:.4f}")

    if (epoch + 1) % 10 == 0:
        torch.save({
            'epoch': epoch,
            'model_state_dict': model.state_dict(),
            'optimizer_state_dict': optimizer.state_dict()
        }, ckpt_path)''')

    # Add the skip logic near the top
    content = content.replace("import torch", skip_logic, 1)
    
    out_file = f"DementiaHKG/DementiaHKG/{ds}_{method}.py"
    with open(out_file, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"Generated {out_file}")

os.chdir(r"d:\Polaris\Documents\work4")
datasets = ['ADNI', 'AIBL', 'NACC', 'PPMI']
methods = ['ConvE', 'ConvR']
for ds in datasets:
    for method in methods:
        generate_script(ds, method)
