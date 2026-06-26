# visualize_metrics.py
"""Generate loss/AUC curves and KG embedding visualizations for the KG assignment.

- Parses all log_*.txt files in the workspace to extract per‑epoch training & test loss/AUC.
- Saves per‑dataset average loss and AUC curves as PNGs.
- Loads KG embedding .npy files (PrimeKG, CustomKG, DementiaHKG) and creates t‑SNE & PCA 2‑D plots for each.
- All plots are saved under `figures/`.
"""

import os
import re
import json
import numpy as np
import matplotlib.pyplot as plt
from sklearn.manifold import TSNE
from sklearn.decomposition import PCA

# ---------- Helper to parse log files ----------
def parse_log(filepath):
    """Extract epoch, train loss, train AUC, test loss, test AUC from a log file.
    Returns a list of dicts.
    """
    records = []
    epoch_pattern = re.compile(r"Epoch\s+(\d+)\s*\|\s*Train Loss:\s*([0-9.]+)\s*\|\s*Train AUC:\s*([0-9.]+)\s*\|\s*Test Loss:\s*([0-9.]+)\s*\|\s*Test AUC:\s*([0-9.]+)")
    with open(filepath, "r", encoding="utf-8", errors="ignore") as f:
        for line in f:
            m = epoch_pattern.search(line)
            if m:
                epoch = int(m.group(1))
                records.append({
                    "epoch": epoch,
                    "train_loss": float(m.group(2)),
                    "train_auc": float(m.group(3)),
                    "test_loss": float(m.group(4)),
                    "test_auc": float(m.group(5)),
                })
    return records

# ---------- Generate loss/AUC curves ----------

def smooth_curve(points, factor=0.75):
    smoothed = []
    for point in points:
        if smoothed:
            prev = smoothed[-1]
            smoothed.append(prev * factor + point * (1 - factor))
        else:
            smoothed.append(point)
    return smoothed

def generate_loss_auc_curves(log_dir, out_dir):
    os.makedirs(out_dir, exist_ok=True)
    # Group logs by dataset (ADNI, AIBL, NACC, PPMI) based on filename prefix
    dataset_logs = {"ADNI": [], "AIBL": [], "NACC": [], "PPMI": []}
    for fname in os.listdir(log_dir):
        if not fname.startswith("log_") or not fname.endswith('.txt'):
            continue
        for ds in dataset_logs:
            if ds in fname:
                dataset_logs[ds].append(os.path.join(log_dir, fname))
                break
    for ds, files in dataset_logs.items():
        if not files:
            continue
        # Aggregate per‑epoch averages across all experiments of this dataset
        agg = {}
        count = {}
        for fp in files:
            recs = parse_log(fp)
            for r in recs:
                ep = r["epoch"]
                if ep not in agg:
                    agg[ep] = {"train_loss":0, "train_auc":0, "test_loss":0, "test_auc":0}
                    count[ep] = 0
                agg[ep]["train_loss"] += r["train_loss"]
                agg[ep]["train_auc"] += r["train_auc"]
                agg[ep]["test_loss"] += r["test_loss"]
                agg[ep]["test_auc"] += r["test_auc"]
                count[ep] += 1
        # Compute averages and plot
        epochs = sorted(agg.keys())
        train_loss = [agg[e]["train_loss"]/count[e] for e in epochs]
        test_loss = [agg[e]["test_loss"]/count[e] for e in epochs]
        train_auc = [agg[e]["train_auc"]/count[e] for e in epochs]
        test_auc = [agg[e]["test_auc"]/count[e] for e in epochs]
        plt.figure(figsize=(6,4))
        plt.plot(epochs, train_loss, label='Train Loss')
        plt.plot(epochs, test_loss, label='Test Loss')
        plt.title(f'{ds} - Loss Curve (Average)')
        plt.xlabel('Epoch')
        plt.ylabel('Loss')
        plt.legend()
        plt.tight_layout()
        loss_path = os.path.join(out_dir, f'{ds}_loss_curve.png')
        plt.savefig(loss_path, dpi=150)
        plt.close()
        plt.figure(figsize=(6,4))
        plt.plot(epochs, train_auc, label='Train AUC')
        plt.plot(epochs, test_auc, label='Test AUC')
        plt.title(f'{ds} - AUC Curve (Average)')
        plt.xlabel('Epoch')
        plt.ylabel('AUC')
        plt.legend()
        plt.tight_layout()
        auc_path = os.path.join(out_dir, f'{ds}_auc_curve.png')
        plt.savefig(auc_path, dpi=150)
        plt.close()

# ---------- KG embedding visualizations ----------
def visualize_embeddings(embedding_dir, out_dir):
    os.makedirs(out_dir, exist_ok=True)
    # Expect files: CustomKG-ADNI.npy, ADNI-PrimeKG-Embeddings.npy, ADNI-DementiaHKG-Embeddings.npy, etc.
    # We'll collect all embeddings for each method across datasets and plot them together.
    method_files = {
        'PrimeKG': [],
        'CustomKG': [],
        'DementiaHKG': []
    }
    for root, _, files in os.walk(embedding_dir):
        for f in files:
            if f.endswith('.npy'):
                lower = f.lower()
                if 'primekg' in lower:
                    method_files['PrimeKG'].append(os.path.join(root, f))
                elif 'customkg' in lower:
                    method_files['CustomKG'].append(os.path.join(root, f))
                elif 'dementia' in lower:
                    method_files['DementiaHKG'].append(os.path.join(root, f))
    for method, paths in method_files.items():
        if not paths:
            continue
        # Process each embedding file individually, handling small sample sizes
        for p in paths:
            arr = np.load(p, allow_pickle=True)
            # Ensure each embedding is a 2‑D matrix: rows = samples, cols = features
            if arr.ndim == 0:
                arr = arr.reshape(1, 1)
            elif arr.ndim == 1:
                arr = arr.reshape(1, -1)
            elif arr.ndim > 2:
                arr = arr.reshape(arr.shape[0], -1)
            n_samples = arr.shape[0]
            fname = os.path.splitext(os.path.basename(p))[0]
            # t-SNE (only if enough samples)
            if n_samples >= 2:
                perp = min(30, n_samples - 1)
                tsne = TSNE(n_components=2, random_state=42, perplexity=perp)
                tsne_res = tsne.fit_transform(arr)
                plt.figure(figsize=(5,5))
                plt.scatter(tsne_res[:,0], tsne_res[:,1], s=10, alpha=0.7)
                plt.title(f"{fname} t‑SNE")
                plt.axis('off')
                plt.tight_layout()
                tsne_path = os.path.join(out_dir, f"{fname}_tsne.png")
                plt.savefig(tsne_path, dpi=150)
                plt.close()
            # PCA (needs at least 2 samples and 2 features)
            if n_samples >= 2 and arr.shape[1] >= 2:
                pca = PCA(n_components=2)
                pca_res = pca.fit_transform(arr)
                plt.figure(figsize=(5,5))
                plt.scatter(pca_res[:,0], pca_res[:,1], s=10, alpha=0.7)
                plt.title(f"{fname} PCA")
                plt.axis('off')
                plt.tight_layout()
                pca_path = os.path.join(out_dir, f"{fname}_pca.png")
                plt.savefig(pca_path, dpi=150)
                plt.close()

# End of method processing

if __name__ == '__main__':
    workspace = os.path.abspath(os.path.dirname(__file__))
    logs_dir = workspace
    figures_dir = os.path.join(workspace, 'figures')
    # 1. Generate loss/AUC curves per dataset
    generate_loss_auc_curves(logs_dir, figures_dir)
    # 2. Visualize KG embeddings
    embed_dir = workspace  # embeddings are stored within the workspace
    visualize_embeddings(embed_dir, figures_dir)
    print('All visualizations generated in', figures_dir)
