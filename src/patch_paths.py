import os
import glob

base1 = r'd:\Polaris\Documents\work4\Baseline_CustomKG\Baseline&CustomKG\Baseline'
base2 = r'd:\Polaris\Documents\work4\DementiaHKG\DementiaHKG'
all_nbs = glob.glob(os.path.join(base1, '**/*.ipynb'), recursive=True) + glob.glob(os.path.join(base2, '*.ipynb'))

datasets = ['ADNI', 'AIBL', 'NACC', 'PPMI']

for nb in all_nbs:
    # Skip non-target notebooks
    if 'Step' in nb: continue
    
    ds_name = None
    for d in datasets:
        if d in nb:
            ds_name = d
            break
    if not ds_name: continue
    
    with open(nb, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # We want to replace get_nii_file_list('AD') with get_nii_file_list('E:/code/AIBL/AD') etc.
    if ds_name == 'NACC':
        content = content.replace("get_nii_file_list('AD')", "get_nii_file_list('E:/code/NACC_nii_ad')")
        content = content.replace("get_nii_file_list('NC')", "get_nii_file_list('E:/code/NACC_nii_no')")
        content = content.replace("get_nii_file_list('MCI')", "get_nii_file_list('E:/code/NACC_mci')")
        content = content.replace("get_nii_file_list('NACC_ad')", "get_nii_file_list('E:/code/NACC_nii_ad')")
        content = content.replace("get_nii_file_list('NACC_normal')", "get_nii_file_list('E:/code/NACC_nii_no')")
        content = content.replace("get_nii_file_list('NACC_mci')", "get_nii_file_list('E:/code/NACC_mci')")
    else:
        content = content.replace("get_nii_file_list('AD')", f"get_nii_file_list('E:/code/{ds_name}/AD')")
        content = content.replace("get_nii_file_list('NC')", f"get_nii_file_list('E:/code/{ds_name}/NC')")
        content = content.replace("get_nii_file_list('MCI')", f"get_nii_file_list('E:/code/{ds_name}/MCI')")
    
    with open(nb, 'w', encoding='utf-8') as f:
        f.write(content)

print('Patched NII paths in all downstream model notebooks.')
