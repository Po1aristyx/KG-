import sys, os
sys.stdout.reconfigure(encoding='utf-8')

experiments_needed = {
    'ADNI_Dual_modal':   r'd:/Polaris/Documents/work4/Baseline_CustomKG/Baseline&CustomKG/Baseline/ADNI/ADNI双模态.py',
    'ADNI_Tri_TransE':   r'd:/Polaris/Documents/work4/Baseline_CustomKG/Baseline&CustomKG/Baseline/ADNI/ADNI三模态+TransE_KG.py',
    'AIBL_Dual_modal':   r'd:/Polaris/Documents/work4/Baseline_CustomKG/Baseline&CustomKG/Baseline/AIBL/AIBL双模态.py',
    'AIBL_Tri_TransE':   r'd:/Polaris/Documents/work4/Baseline_CustomKG/Baseline&CustomKG/Baseline/AIBL/AIBL三模态+TransE-KG.py',
    'NACC_Dual_modal':   r'd:/Polaris/Documents/work4/Baseline_CustomKG/Baseline&CustomKG/Baseline/NACC/NACC双模态.py',
    'NACC_Tri_TransE':   r'd:/Polaris/Documents/work4/Baseline_CustomKG/Baseline&CustomKG/Baseline/NACC/NACC三模态+TransE.py',
    'PPMI_Dual_modal':   r'd:/Polaris/Documents/work4/Baseline_CustomKG/Baseline&CustomKG/Baseline/PPMI/PPMI双模态.py',
    'ADNI_Tri_CustomKG': r'd:/Polaris/Documents/work4/DementiaHKG/DementiaHKG/ADNI三模态+DementiaHKG.py',
    'AIBL_Tri_CustomKG': r'd:/Polaris/Documents/work4/DementiaHKG/DementiaHKG/AIBL三模态+DementiaHKG.py',
    'NACC_Tri_CustomKG': r'd:/Polaris/Documents/work4/DementiaHKG/DementiaHKG/NACC三模态+DementiaHKG.py',
    'PPMI_Tri_CustomKG': r'd:/Polaris/Documents/work4/DementiaHKG/DementiaHKG/PPMI三模态+DementiaHKG.py',
}

for name, path in experiments_needed.items():
    exists = os.path.exists(path)
    status = "OK" if exists else "MISSING"
    print(f'[{status}] {name}: {os.path.basename(path)}')
