import os
import glob
import json

base1 = r'd:\Polaris\Documents\work4\Baseline_CustomKG\Baseline&CustomKG\Baseline'
base2 = r'd:\Polaris\Documents\work4\DementiaHKG\DementiaHKG'
all_nbs = glob.glob(os.path.join(base1, '**/*.ipynb'), recursive=True) + glob.glob(os.path.join(base2, '*.ipynb'))

datasets = ['ADNI', 'AIBL', 'NACC', 'PPMI']

def get_english_name(path, ds):
    bn = os.path.basename(path)
    if 'Step' in bn: return None
    if 'DementiaHKG' in bn: return f'{ds}_DementiaHKG.ipynb'
    if 'TransE' in bn or 'TranE' in bn: return f'{ds}_CustomKG_TransE.ipynb'
    if '单模态' in bn or '' in bn and not '˫' in bn and not '双模态' in bn:
        # Check if it's dual or single based on size or fallback
        if '˫' in bn or '双模态' in bn: return f'{ds}_Baseline_Dual.ipynb'
        return f'{ds}_Baseline_Single.ipynb'
    if '双模态' in bn or '˫' in bn:
        return f'{ds}_Baseline_Dual.ipynb'
    return None

for nb in all_nbs:
    ds_name = None
    for d in datasets:
        if d in os.path.basename(nb):
            ds_name = d
            break
    if not ds_name: continue
    
    eng_name = get_english_name(nb, ds_name)
    if not eng_name: continue
    
    new_path = os.path.join(os.path.dirname(nb), eng_name)
    print(f'Renaming {os.path.basename(nb)} -> {eng_name}')
    
    with open(nb, 'r', encoding='utf-8') as f:
        try:
            nb_data = json.load(f)
        except:
            print(f'Failed to load {nb}')
            continue
            
    # Process cells
    for cell in nb_data.get('cells', []):
        if cell.get('cell_type') != 'code': continue
        new_source = []
        for line in cell.get('source', []):
            # Fix ADNI paths
            if ds_name == 'ADNI':
                line = line.replace("get_nii_file_list('E:/code/ADNI/AD')", "get_nii_file_list('E:/code/ADNI/ad_nii_KG')")
                line = line.replace("get_nii_file_list('AD')", "get_nii_file_list('E:/code/ADNI/ad_nii_KG')")
                line = line.replace("get_nii_file_list('E:/code/ADNI/NC')", "get_nii_file_list('E:/code/ADNI/normal_nii_kg')")
                line = line.replace("get_nii_file_list('NC')", "get_nii_file_list('E:/code/ADNI/normal_nii_kg')")
                line = line.replace("get_nii_file_list('E:/code/ADNI/MCI')", "get_nii_file_list('E:/code/ADNI/NC_nii_KG')")
                line = line.replace("get_nii_file_list('MCI')", "get_nii_file_list('E:/code/ADNI/NC_nii_KG')")
            
            # Fix CustomKG embeddings dummy code
            if 'CustomKG_TransE' in eng_name:
                line = line.replace("open('entity2id.txt', 'r')", f"open(r'd:/Polaris/Documents/work4/Baseline_CustomKG/Baseline&CustomKG/CustomKG/CustomKG-{ds_name}.txt', 'r', encoding='utf-8')")
                line = line.replace("torch.randn(len(entity2id), 32)", f"torch.from_numpy(np.load(r'd:/Polaris/Documents/work4/Baseline_CustomKG/Baseline&CustomKG/CustomKG/CustomKG-{ds_name}.npy')).float()")
            
            # Replace plt.show()
            if 'plt.show()' in line:
                plot_name = eng_name.replace('.ipynb', '')
                line = line.replace('plt.show()', f"plt.savefig('{plot_name}_plot.png', dpi=300)\n    plt.close()")
                
            new_source.append(line)
        cell['source'] = new_source
        
    with open(new_path, 'w', encoding='utf-8') as f:
        json.dump(nb_data, f, ensure_ascii=False, indent=1)
        
    if new_path != nb:
        os.remove(nb)

print('All code files fixed and renamed to English.')
