import pandas as pd

md_path = r"d:\Polaris\Documents\work4\Technical_Report_clean.md"
csv_path = r"d:\Polaris\Documents\work4\ablation_embedding_method.csv"

# Load CSV
df = pd.read_csv(csv_path)

# Generate Markdown table
md_table = "## 附录 A：全量模型评估指标表\n\n"
md_table += "以下表格展示了三种知识图谱嵌入方案（TransE, ConvE, ConvR）在四个多模态数据集上的最终指标结果：\n\n"
md_table += df.to_markdown(index=False)
md_table += "\n\n"

# Generate Markdown for curves
curves_md = "## 附录 B：各数据集训练曲线 (Loss 与 AUC)\n\n"
curves_md += "以下图表展示了模型在训练过程中的 Loss 下降情况以及在验证集上的 AUC 提升过程：\n\n"

datasets = ['ADNI', 'AIBL', 'NACC', 'PPMI']
for ds in datasets:
    curves_md += f"### {ds} 数据集训练曲线\n\n"
    curves_md += f"**{ds} Loss 曲线**：\n\n"
    curves_md += f"![{ds} Loss](d:/Polaris/Documents/work4/figures/{ds}_loss_curve.png)\n\n"
    curves_md += f"**{ds} AUC-ROC 曲线**：\n\n"
    curves_md += f"![{ds} AUC](d:/Polaris/Documents/work4/figures/{ds}_auc_curve.png)\n\n"

# Append to the clean MD file
with open(md_path, 'a', encoding='utf-8') as f:
    f.write("\n\n" + md_table + curves_md)

print("Appended tables and curves to markdown.")
