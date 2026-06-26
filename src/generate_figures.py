import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from math import pi

plt.rcParams['font.sans-serif'] = ['SimHei'] # Use Chinese font
plt.rcParams['axes.unicode_minus'] = False

os.makedirs('figures', exist_ok=True)

# 1. SOTA Comparison Plot
def plot_sota_comparison():
    df_orig = pd.read_csv('experiment_results.csv')
    try:
        df_conv = pd.read_csv('experiment_results_conv.csv')
        df_all = pd.concat([df_orig, df_conv], ignore_index=True)
    except FileNotFoundError:
        df_all = df_orig
        
    datasets = ['ADNI', 'AIBL', 'NACC', 'PPMI']
    methods = [
        ('Baseline_Single', '灰色', 'gray'),
        ('Baseline_Dual', '浅蓝', 'lightblue'),
        ('CustomKG_TransE', '蓝色', 'blue'),
        ('PrimeKG', '橙色', 'orange'),
        ('DementiaHKG', '绿色', 'green'),
        ('ConvE', '红色', 'red'),
        ('ConvR', '深红色', 'darkred'),
        ('Perceiver', '紫色', 'purple')
    ]
    
    # Extract data
    f1_scores = {m_name: [] for m_name, _, _ in methods}
    auc_scores = {m_name: [] for m_name, _, _ in methods}
    
    for ds in datasets:
        for m_name, _, _ in methods:
            # Map method name to experiment name
            if m_name in ['ConvE', 'ConvR']:
                exp_name = f"{ds}_{m_name}"
            else:
                exp_name = f"{ds}_{m_name}"
                
            row = df_all[df_all['Experiment'] == exp_name]
            if not row.empty:
                f1_scores[m_name].append(row['F1 Score'].values[0])
                auc_scores[m_name].append(row['AUC-ROC'].values[0])
            else:
                f1_scores[m_name].append(0.0)
                auc_scores[m_name].append(0.0)
                
    # Plotting F1
    x = np.arange(len(datasets))
    width = 0.1
    
    fig, ax = plt.subplots(figsize=(14, 6))
    for i, (m_name, m_label, m_color) in enumerate(methods):
        offset = (i - len(methods)/2) * width + width/2
        
        # Highlight our proposed methods
        alpha = 1.0 if m_name in ['ConvE', 'ConvR'] else 0.7
        edgecolor = 'black' if m_name in ['ConvE', 'ConvR'] else 'none'
        linewidth = 1.5 if m_name in ['ConvE', 'ConvR'] else 0
        
        # Display name mapping
        display_name = m_name
        if m_name == 'DementiaHKG': display_name = 'DemRKG+TransE'
        elif m_name == 'PrimeKG': display_name = 'PrimeKG+TransE'
        elif m_name == 'CustomKG_TransE': display_name = 'CustomKG+TransE'
        elif m_name == 'ConvE': display_name = 'DemRKG+ConvE (Ours)'
        elif m_name == 'ConvR': display_name = 'DemRKG+ConvR (Ours)'
        
        ax.bar(x + offset, f1_scores[m_name], width, label=display_name, 
               color=m_color, alpha=alpha, edgecolor=edgecolor, linewidth=linewidth)
               
    ax.set_ylabel('F1 Score')
    ax.set_title('SOTA 模型在不同数据集上的 F1 分数横向对比')
    ax.set_xticks(x)
    ax.set_xticklabels(datasets)
    ax.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
    plt.tight_layout()
    plt.savefig('figures/sota_comparison_f1.png', dpi=300)
    plt.close()
    
    # Plotting AUC
    fig, ax = plt.subplots(figsize=(14, 6))
    for i, (m_name, m_label, m_color) in enumerate(methods):
        offset = (i - len(methods)/2) * width + width/2
        alpha = 1.0 if m_name in ['ConvE', 'ConvR'] else 0.7
        edgecolor = 'black' if m_name in ['ConvE', 'ConvR'] else 'none'
        linewidth = 1.5 if m_name in ['ConvE', 'ConvR'] else 0
        
        display_name = m_name
        if m_name == 'DementiaHKG': display_name = 'DemRKG+TransE'
        elif m_name == 'PrimeKG': display_name = 'PrimeKG+TransE'
        elif m_name == 'CustomKG_TransE': display_name = 'CustomKG+TransE'
        elif m_name == 'ConvE': display_name = 'DemRKG+ConvE (Ours)'
        elif m_name == 'ConvR': display_name = 'DemRKG+ConvR (Ours)'
        
        ax.bar(x + offset, auc_scores[m_name], width, label=display_name, 
               color=m_color, alpha=alpha, edgecolor=edgecolor, linewidth=linewidth)
               
    ax.set_ylabel('AUC-ROC')
    ax.set_title('SOTA 模型在不同数据集上的 AUC-ROC 横向对比')
    ax.set_xticks(x)
    ax.set_xticklabels(datasets)
    ax.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
    plt.tight_layout()
    plt.savefig('figures/sota_comparison_auc.png', dpi=300)
    plt.close()

# 2. Knowledge Source Ablation (Radar Chart)
def plot_knowledge_source_ablation():
    df_orig = pd.read_csv('experiment_results.csv')
    datasets = ['ADNI', 'AIBL', 'NACC', 'PPMI']
    sources = ['CustomKG_TransE', 'PrimeKG', 'DementiaHKG']
    source_names = ['CustomKG', 'PrimeKG', 'DemRKG']
    
    # We will plot F1 score on a radar chart
    N = len(datasets)
    angles = [n / float(N) * 2 * pi for n in range(N)]
    angles += angles[:1]
    
    fig, ax = plt.subplots(figsize=(8, 8), subplot_kw=dict(polar=True))
    ax.set_theta_offset(pi / 2)
    ax.set_theta_direction(-1)
    
    plt.xticks(angles[:-1], datasets)
    ax.set_rlabel_position(0)
    plt.yticks([0.4, 0.6, 0.8, 1.0], ["0.4","0.6","0.8","1.0"], color="grey", size=10)
    plt.ylim(0.2, 1.0)
    
    colors = ['#1f77b4', '#ff7f0e', '#2ca02c']
    for i, (src, src_name, color) in enumerate(zip(sources, source_names, colors)):
        values = []
        for ds in datasets:
            row = df_orig[df_orig['Experiment'] == f"{ds}_{src}"]
            if not row.empty:
                values.append(row['F1 Score'].values[0])
            else:
                values.append(0.0)
        values += values[:1]
        
        linewidth = 2.5 if src == 'DementiaHKG' else 1.5
        ax.plot(angles, values, linewidth=linewidth, linestyle='solid', label=src_name, color=color)
        ax.fill(angles, values, color=color, alpha=0.1)
        
    plt.title('知识源消融实验 (F1 Score)', size=16, y=1.1)
    plt.legend(loc='upper right', bbox_to_anchor=(1.3, 1.1))
    plt.tight_layout()
    plt.savefig('figures/ablation_knowledge_source.png', dpi=300)
    plt.close()

# 3. Embedding Method Ablation
def plot_embedding_method_ablation():
    try:
        df = pd.read_csv('ablation_embedding_method.csv')
    except FileNotFoundError:
        print("ablation_embedding_method.csv not found, skipping embedding ablation.")
        return
        
    datasets = ['ADNI', 'AIBL', 'NACC', 'PPMI']
    methods = ['TransE', 'ConvE', 'ConvR']
    
    f1_scores = {m: [] for m in methods}
    for ds in datasets:
        for m in methods:
            row = df[(df['Dataset'] == ds) & (df['KGE_Method'] == m)]
            if not row.empty:
                f1_scores[m].append(row['F1 Score'].values[0])
            else:
                f1_scores[m].append(0.0)
                
    x = np.arange(len(datasets))
    width = 0.25
    
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.bar(x - width, f1_scores['TransE'], width, label='TransE', color='#2ca02c')
    ax.bar(x, f1_scores['ConvE'], width, label='ConvE', color='#d62728', edgecolor='black')
    ax.bar(x + width, f1_scores['ConvR'], width, label='ConvR', color='#8c564b', edgecolor='black')
    
    ax.set_ylabel('F1 Score')
    ax.set_title('知识图谱嵌入方法消融实验 (F1 Score)')
    ax.set_xticks(x)
    ax.set_xticklabels(datasets)
    ax.legend()
    plt.tight_layout()
    plt.savefig('figures/ablation_embedding_method.png', dpi=300)
    plt.close()

if __name__ == '__main__':
    print("Generating SOTA Comparison...")
    plot_sota_comparison()
    print("Generating Knowledge Source Ablation...")
    plot_knowledge_source_ablation()
    print("Generating Embedding Method Ablation...")
    plot_embedding_method_ablation()
    print("All figures generated successfully.")
