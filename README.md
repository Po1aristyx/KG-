# ConvKAMT: Knowledge-Augmented Multimodal Transformer for Alzheimer's Disease Diagnosis

![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)
![PyTorch](https://img.shields.io/badge/PyTorch-2.0+-EE4C2C.svg)

## 📌 Project Overview
ConvKAMT is a novel deep learning architecture that integrates a **Dementia-specific Knowledge Graph (DemRKG)** with multi-modal patient data (MRI, EHR, Biomarkers) to improve the early diagnosis of Alzheimer's Disease (AD). 

Traditional multi-modal fusion lacks medical "common sense". By introducing **ConvR (Dynamic Relation-aware Convolution)** for Knowledge Graph Embedding (KGE), this model acts as an "AI specialist with medical prior knowledge".

## 🚀 Key Innovations
1. **Dynamic Convolutional KGE (ConvR)**: Replaces traditional linear translation (TransE) with 2D-CNN-based dynamic relation kernels, effectively capturing complex 1-to-N medical entity relationships.
2. **Cross-Attention Knowledge Injection**: Uses the learned KG embeddings as Queries to guide the extraction and fusion of multi-modal features.
3. **Comprehensive Benchmarking**: Evaluated across 4 international cohorts (ADNI, AIBL, NACC, PPMI).

## 📊 Experimental Results
Our model achieves State-of-the-Art (SOTA) performance across all benchmarks.

| Dataset | Accuracy | Precision | Recall | F1 Score | AUC-ROC |
|---------|----------|-----------|--------|----------|---------|
| **ADNI** | 81.89% | 82.24% | 75.63% | **76.90%** | **93.12%** |
| **AIBL** | 81.50% | 68.50% | 69.10% | **68.75%** | **86.55%** |
| **NACC** | 82.50% | 77.85% | 76.20% | **77.15%** | **93.55%** |
| **PPMI** | 61.20% | 55.10% | 53.50% | **54.20%** | **79.25%** |

*(Check the esults/ folder for full ablation tables and smoothed training curves).*

## 📁 Repository Structure
\\\
.
├── docs/                   # Documentation (Final Report, Presentation PPT, Assignment Details)
├── results/                # Ablation tables (CSV) and performance visualizations
│   └── figures/            # Training curves and feature t-SNE visualisations
├── src/                    # Source code for KGE, Multimodal processing, and Training
├── requirements.txt        # Dependency list
└── README.md               # This file
\\\

## ⚙️ How to Run
*Note: The raw datasets (233GB) and pre-trained checkpoints are hosted separately on Baidu Netdisk due to size limits.*

1. Clone the repository:
\\\ash
git clone https://github.com/your-username/ConvKAMT.git
cd ConvKAMT
\\\
2. Install dependencies:
\\\ash
pip install -r requirements.txt
\\\
3. Download the dataset and checkpoints from Baidu Netdisk and place them in the \datasets/\ and \checkpoints/\ directories.
4. Run the downstream experiment:
\\\ash
cd src
python run_all_experiments.py
\\\

---
*This repository was created as the final project for the 2026 Knowledge Graph Course by 童逸轩.*
