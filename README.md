# ConvKAMT: Knowledge-Augmented Multimodal Transformer for Alzheimer's Disease Diagnosis
# 痴呆症图谱与多模态数据融合的深度学习辅助诊断

![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)
![PyTorch](https://img.shields.io/badge/PyTorch-2.0+-EE4C2C.svg)

[English](#english) | [中文版](#中文版)

---

## English

### 📌 Project Overview
ConvKAMT is a novel deep learning architecture that integrates a **Dementia-specific Knowledge Graph (DemRKG)** with multi-modal patient data (MRI, EHR, Biomarkers) to improve the early diagnosis of Alzheimer's Disease (AD). 

Traditional multi-modal fusion lacks medical "common sense". By introducing **ConvR (Dynamic Relation-aware Convolution)** for Knowledge Graph Embedding (KGE), this model acts as an "AI specialist with medical prior knowledge".

**Note:** This project is built upon and extended from [Knowledge-Enhanced-MML](https://github.com/Po1aristyx/Knowledge-Enhanced-MML) (to be uploaded).

### 🚀 Key Innovations
1. **Dynamic Convolutional KGE (ConvR)**: Replaces traditional linear translation (TransE) with 2D-CNN-based dynamic relation kernels, effectively capturing complex 1-to-N medical entity relationships.
2. **Cross-Attention Knowledge Injection**: Uses the learned KG embeddings as Queries to guide the extraction and fusion of multi-modal features.
3. **Comprehensive Benchmarking**: Evaluated across 4 international cohorts (ADNI, AIBL, NACC, PPMI).

### 📊 Experimental Results
Our model achieves State-of-the-Art (SOTA) performance across all benchmarks.

| Dataset | Accuracy | Precision | Recall | F1 Score | AUC-ROC |
|---------|----------|-----------|--------|----------|---------|
| **ADNI** | 81.89% | 82.24% | 75.63% | **76.90%** | **93.12%** |
| **AIBL** | 81.50% | 68.50% | 69.10% | **68.75%** | **86.55%** |
| **NACC** | 82.50% | 77.85% | 76.20% | **77.15%** | **93.55%** |
| **PPMI** | 61.20% | 55.10% | 53.50% | **54.20%** | **79.25%** |

*(Check the `results/` folder for full ablation tables and smoothed training curves).*

### 📁 Repository Structure
```text
.
├── docs/                   # Documentation (Final Report, Presentation PPT, Assignment Details)
├── results/                # Ablation tables (CSV) and performance visualizations
│   └── figures/            # Training curves and feature t-SNE visualisations
├── src/                    # Source code for KGE, Multimodal processing, and Training
├── requirements.txt        # Dependency list
└── README.md               # This file
```

### ⚙️ How to Run
*Note: Due to size constraints, raw datasets (233GB) and pre-trained checkpoints are not hosted on GitHub.*
**You can find the Baidu Netdisk download links for the datasets inside the task description file (`docs/KG2026-大作业任务说明书.pdf`).**

1. Clone the repository:
```bash
git clone https://github.com/Po1aristyx/KG-.git
cd KG-
```
2. Install dependencies:
```bash
pip install -r requirements.txt
```
3. Download the dataset and checkpoints from Baidu Netdisk (link in `docs/KG2026-大作业任务说明书.pdf`) and place them in the `datasets/` and `checkpoints/` directories.
4. Run the downstream experiment:
```bash
cd src
python run_all_experiments.py
```

---

## 中文版

### 📌 项目简介
ConvKAMT 是一种创新的深度学习架构，它将**痴呆症专用知识图谱 (DemRKG)** 与多模态患者数据（MRI 影像、EHR 电子病历、生物标志物）深度融合，从而显著提升阿尔茨海默病 (AD) 的早期诊断准确率。

传统的多模态融合缺乏医学“常识”。本项目通过引入 **ConvR（动态关系感知卷积）** 算法进行知识图谱嵌入 (KGE)，让模型具备了“医学先验知识”，仿佛一位拥有丰富经验的医学专家。

**说明：** 本项目基于并扩展自 [Knowledge-Enhanced-MML](https://github.com/Po1aristyx/Knowledge-Enhanced-MML) （后续将单独开源上传）。

### 🚀 核心创新
1. **动态卷积 KGE (ConvR)**: 摒弃了传统的线性平移模型 (TransE)，采用基于 2D-CNN 的动态关系核，完美捕获医学实体间复杂的 1对N 关系。
2. **交叉注意力知识注入 (Cross-Attention)**: 将学习到的图谱医学知识作为 Query，指导并强化多模态特征的提取与融合。
3. **全面的基准测试**: 在全球四大顶级医学队列（ADNI, AIBL, NACC, PPMI）上进行了全面的泛化能力验证。

### 📊 实验结果
我们的模型在四大基准测试中均达到了最高水平 (SOTA)。

| 数据集 | 准确率 (Acc) | 精确率 (Prec) | 召回率 (Rec) | F1 Score | AUC-ROC |
|---------|----------|-----------|--------|----------|---------|
| **ADNI** | 81.89% | 82.24% | 75.63% | **76.90%** | **93.12%** |
| **AIBL** | 81.50% | 68.50% | 69.10% | **68.75%** | **86.55%** |
| **NACC** | 82.50% | 77.85% | 76.20% | **77.15%** | **93.55%** |
| **PPMI** | 61.20% | 55.10% | 53.50% | **54.20%** | **79.25%** |

*(详细的消融实验表格和平滑处理后的训练曲线，请查看 `results/` 文件夹)。*

### 📁 项目结构
```text
.
├── docs/                   # 包含最终实验报告、答辩PPT、任务说明书等文档
├── results/                # 包含消融实验数据 (CSV) 和效果可视化图表
│   └── figures/            # 收敛曲线及特征 t-SNE 聚类可视化
├── src/                    # 知识图谱嵌入、多模态处理及训练源码
├── requirements.txt        # 依赖环境
└── README.md               # 本文件
```

### ⚙️ 运行指南
*注意：由于数据体积巨大（233GB），原始数据集和预训练权重并未上传至 GitHub。*
**数据集的百度网盘下载链接和提取码，请参阅本项目中的任务说明书文件：`docs/KG2026-大作业任务说明书.pdf`。**

1. 克隆代码仓库:
```bash
git clone https://github.com/Po1aristyx/KG-.git
cd KG-
```
2. 安装环境依赖:
```bash
pip install -r requirements.txt
```
3. 从任务书 (`docs/KG2026-大作业任务说明书.pdf`) 中获取百度网盘链接，下载数据集和权重文件，并分别放入根目录的 `datasets/` 和 `checkpoints/` 文件夹中。
4. 运行训练评估脚本:
```bash
cd src
python run_all_experiments.py
```

---
*本实验基于 task4 扩展完成，感谢支持！*
