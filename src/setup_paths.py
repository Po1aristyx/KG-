import os
import shutil
import json

def copy_csv_files():
    print("--- Copying CSV files to target directories ---")
    base_dir = "d:/Polaris/Documents/work4"
    csv_source_root = os.path.join(base_dir, "Baseline_CustomKG/Baseline&CustomKG/诊断记录表")
    
    # Destination directories where notebooks are located
    destinations = [
        # Baseline dirs
        os.path.join(base_dir, "Baseline_CustomKG/Baseline&CustomKG/Baseline/ADNI"),
        os.path.join(base_dir, "Baseline_CustomKG/Baseline&CustomKG/Baseline/AIBL"),
        os.path.join(base_dir, "Baseline_CustomKG/Baseline&CustomKG/Baseline/NACC"),
        os.path.join(base_dir, "Baseline_CustomKG/Baseline&CustomKG/Baseline/PPMI"),
        # CustomKG dir
        os.path.join(base_dir, "Baseline_CustomKG/Baseline&CustomKG/CustomKG"),
        # DementiaHKG dir
        os.path.join(base_dir, "DementiaHKG/DementiaHKG"),
        # DementiaHKG KGE construction dirs
        os.path.join(base_dir, "DementiaHKG/DementiaHKG/图谱构建/ADNI"),
        os.path.join(base_dir, "DementiaHKG/DementiaHKG/图谱构建/AIBL"),
        os.path.join(base_dir, "DementiaHKG/DementiaHKG/图谱构建/NACC"),
        os.path.join(base_dir, "DementiaHKG/DementiaHKG/图谱构建/PPMI")
    ]

    datasets = ["ADNI", "AIBL", "NACC", "PPMI"]

    for dataset in datasets:
        src_path = os.path.join(csv_source_root, dataset)
        if not os.path.exists(src_path):
            print(f"Warning: Source {src_path} does not exist!")
            continue
        
        # List all csv files in source
        csv_files = [f for f in os.listdir(src_path) if f.endswith('.csv')]
        
        for dest in destinations:
            # We determine if this destination belongs to this dataset, or if it is a general dir (CustomKG / DementiaHKG / KGE build folders)
            # CustomKG, DementiaHKG, and KGE build folders need all CSVs for that dataset
            # Baseline folders only need their specific dataset CSVs
            is_matching_dest = False
            if f"Baseline/{dataset}" in dest.replace('\\', '/'):
                is_matching_dest = True
            elif "CustomKG" in dest or "DementiaHKG" in dest:
                is_matching_dest = True
            
            if is_matching_dest:
                os.makedirs(dest, exist_ok=True)
                for f in csv_files:
                    src_file = os.path.join(src_path, f)
                    dest_file = os.path.join(dest, f)
                    shutil.copy2(src_file, dest_file)
                    # print(f"Copied {f} to {dest}")
    print("CSV files copying completed.")

def replace_paths_in_notebooks():
    print("--- Modifying paths in notebooks ---")
    base_dir = "d:/Polaris/Documents/work4"
    
    # Path mappings
    replacements = {
        # ADNI
        "'normal_nii_kg/'": "'E:/code/ADNI/normal_nii_kg/'",
        '"normal_nii_kg/"': '"E:/code/ADNI/normal_nii_kg/"',
        "'ad_nii_KG/'": "'E:/code/ADNI/ad_nii_KG/'",
        '"ad_nii_KG/"': '"E:/code/ADNI/ad_nii_KG/"',
        "'NC_nii_KG/'": "'E:/code/ADNI/NC_nii_KG/'",
        '"NC_nii_KG/"': '"E:/code/ADNI/NC_nii_KG/"',
        "'NC_nii_kg/'": "'E:/code/ADNI/NC_nii_KG/'",
        '"NC_nii_kg/"': '"E:/code/ADNI/NC_nii_KG/"',
        # AIBL
        "'NC/'": "'E:/code/AIBL/NC/'",
        '"NC/"': '"E:/code/AIBL/NC/"',
        "'AD/'": "'E:/code/AIBL/AD/'",
        '"AD/"': '"E:/code/AIBL/AD/"',
        "'MCI/'": "'E:/code/AIBL/MCI/'",
        '"MCI/"': '"E:/code/AIBL/MCI/"',
        "extract_mri_features('AD')": "extract_mri_features('E:/code/AIBL/AD')",
        "extract_mri_features('NC')": "extract_mri_features('E:/code/AIBL/NC')",
        "extract_mri_features('MCI')": "extract_mri_features('E:/code/AIBL/MCI')",
        "NiiDataset('AD')": "NiiDataset('E:/code/AIBL/AD')",
        "NiiDataset('NC')": "NiiDataset('E:/code/AIBL/NC')",
        "NiiDataset('MCI')": "NiiDataset('E:/code/AIBL/MCI')",
        "match_ehr_nii(data_ad, 'AD')": "match_ehr_nii(data_ad, 'E:/code/AIBL/AD')",
        "match_ehr_nii(data_normal, 'NC')": "match_ehr_nii(data_normal, 'E:/code/AIBL/NC')",
        "match_ehr_nii(data_mci, 'MCI')": "match_ehr_nii(data_mci, 'E:/code/AIBL/MCI')",
        # PPMI
        "'PD/'": "'E:/code/PPMI/PD/'",
        '"PD/"': '"E:/code/PPMI/PD/"',
        "'Control/'": "'E:/code/PPMI/Control/'",
        '"Control/"': '"E:/code/PPMI/Control/"',
        "'SWEDD/'": "'E:/code/PPMI/SWEDD/'",
        '"SWEDD/"': '"E:/code/PPMI/SWEDD/"',
        "'Prodromal/'": "'E:/code/PPMI/Prodromal/'",
        '"Prodromal/"': '"E:/code/PPMI/Prodromal/"',
        "os.path.join('PD',": "os.path.join('E:/code/PPMI/PD',",
        "os.path.join('Control',": "os.path.join('E:/code/PPMI/Control',",
        "os.path.join('SWEDD',": "os.path.join('E:/code/PPMI/SWEDD',",
        "os.path.join('Prodromal',": "os.path.join('E:/code/PPMI/Prodromal',",
        # NACC
        "'NACC_nii_no/'": "'E:/code/NACC_nii_no/NACC_nii_no/'",
        '"NACC_nii_no/"': '"E:/code/NACC_nii_no/NACC_nii_no/"',
        "'NACC_nii_ad/'": "'E:/code/NACC_nii_ad/NACC_nii_ad/'",
        '"NACC_nii_ad/"': '"E:/code/NACC_nii_ad/NACC_nii_ad/"',
        "'NACC_mci/'": "'E:/code/NACC_mci/NACC_mci/'",
        '"NACC_mci/"': '"E:/code/NACC_mci/NACC_mci/"'
    }

    modified_count = 0

    for root, dirs, files in os.walk(base_dir):
        if '.gemini' in root or '.git' in root:
            continue
        for file in files:
            if file.endswith('.ipynb'):
                nb_path = os.path.join(root, file)
                try:
                    with open(nb_path, 'r', encoding='utf-8') as f:
                        nb = json.load(f)
                    
                    changed = False
                    for cell in nb.get('cells', []):
                        if cell.get('cell_type') == 'code':
                            source_lines = cell.get('source', [])
                            new_source_lines = []
                            for line in source_lines:
                                orig_line = line
                                for old_str, new_str in replacements.items():
                                    line = line.replace(old_str, new_str)
                                if line != orig_line:
                                    changed = True
                                new_source_lines.append(line)
                            cell['source'] = new_source_lines
                    
                    if changed:
                        with open(nb_path, 'w', encoding='utf-8') as f:
                            json.dump(nb, f, ensure_ascii=False, indent=4)
                        print(f"Updated paths in: {os.path.relpath(nb_path, base_dir)}")
                        modified_count += 1
                except Exception as e:
                    print(f"Error updating {nb_path}: {e}")
                    
    print(f"Paths replacement completed. Modified {modified_count} notebooks.")

if __name__ == "__main__":
    copy_csv_files()
    replace_paths_in_notebooks()
