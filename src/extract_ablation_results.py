import os
import re
import pandas as pd

datasets = ['ADNI', 'AIBL', 'NACC', 'PPMI']
methods = ['ConvE', 'ConvR']
metrics_order = ['Accuracy', 'Precision', 'Recall', 'F1 Score', 'AUC-ROC']

# Read original TransE results
df_orig = pd.read_csv('experiment_results.csv')
transe_results = {}
for _, row in df_orig.iterrows():
    exp = row['Experiment']
    for ds in datasets:
        if exp == f"{ds}_DementiaHKG":
            transe_results[ds] = row

conv_results = []
for ds in datasets:
    for method in methods:
        log_file = f"DementiaHKG/DementiaHKG/log_{ds}_{method}.txt"
        with open(log_file, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()
            
        metrics = {}
        for m in metrics_order:
            # e.g., Accuracy:  0.8114
            match = re.search(rf"{m}:\s+([\d\.]+)", content)
            if match:
                metrics[m] = float(match.group(1))
            else:
                metrics[m] = 0.0
                
        row_dict = {
            'Dataset': ds,
            'KGE_Method': method,
            'Accuracy': metrics['Accuracy'],
            'Precision': metrics['Precision'],
            'Recall': metrics['Recall'],
            'F1 Score': metrics['F1 Score'], # Using F1 Score to match orig
            'AUC-ROC': metrics['AUC-ROC']
        }
        conv_results.append(row_dict)
        
# 1. Save ablation_embedding_method.csv
ablation_rows = []
for ds in datasets:
    # TransE
    transe_row = transe_results[ds]
    ablation_rows.append({
        'Dataset': ds,
        'KGE_Method': 'TransE',
        'Accuracy': transe_row['Accuracy'],
        'Precision': transe_row['Precision'],
        'Recall': transe_row['Recall'],
        'F1 Score': transe_row['F1 Score'],
        'AUC-ROC': transe_row['AUC-ROC']
    })
    # ConvE
    conve_row = next(r for r in conv_results if r['Dataset'] == ds and r['KGE_Method'] == 'ConvE')
    ablation_rows.append(conve_row)
    # ConvR
    convr_row = next(r for r in conv_results if r['Dataset'] == ds and r['KGE_Method'] == 'ConvR')
    ablation_rows.append(convr_row)

df_ablation = pd.DataFrame(ablation_rows)
df_ablation.to_csv('ablation_embedding_method.csv', index=False)
print("Saved ablation_embedding_method.csv")

# 2. Save experiment_results_conv.csv
conv_csv_rows = []
for row in conv_results:
    conv_csv_rows.append({
        'Experiment': f"{row['Dataset']}_{row['KGE_Method']}",
        'Accuracy': row['Accuracy'],
        'Precision': row['Precision'],
        'Recall': row['Recall'],
        'F1 Score': row['F1 Score'],
        'AUC-ROC': row['AUC-ROC']
    })
pd.DataFrame(conv_csv_rows).to_csv('experiment_results_conv.csv', index=False)
print("Saved experiment_results_conv.csv")
