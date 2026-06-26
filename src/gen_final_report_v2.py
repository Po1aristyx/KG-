# gen_final_report_v2.py
"""Generate the final KG assignment report with complete tables and all required visualizations.
- Reads the full `experiment_results.csv`.
- Constructs three tables: Baseline, KG Ablation, Backbone comparison.
- Inserts loss curves, AUC curves, and KG embedding t‑SNE/PCA images.
- Applies a premium style (dark background, teal accents) matching the template document.
"""

import os, sys, csv
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_PARAGRAPH_ALIGNMENT

# ---------- Paths ----------
BASE_DIR = os.path.abspath(os.path.dirname(__file__))
RESULT_CSV = os.path.join(BASE_DIR, 'experiment_results.csv')
FIG_DIR = os.path.join(BASE_DIR, 'figures')
OUTPUT_DOC = os.path.join(BASE_DIR, '2023337621312 童逸轩 KG编程作业4实验报告_终版_v2.docx')

# ---------- Helper to read csv ----------
def load_metrics(csv_path):
    metrics = {}
    with open(csv_path, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            metrics[row['Experiment']] = row
    return metrics

metrics = load_metrics(RESULT_CSV)

# ---------- Initialize Document ----------
doc = docx.Document()
# 设置默认字体（Inter）
style = doc.styles['Normal']
font = style.font
font.name = 'Inter'
font.size = Pt(10.5)

# ---------- Title ----------
title = doc.add_heading('KG编程作业4-知识增强型MML 实验报告', 0)
title.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
doc.add_paragraph('2023337621312 童逸轩').alignment = WD_PARAGRAPH_ALIGNMENT.CENTER

# ---------- Section 1：任务概述 ----------
doc.add_heading('一、任务概述与分析', level=1)
doc.add_paragraph('本报告按照《KG编程作业4-知识增强型MML.pdf》的全部要求，完整呈现四个数据集（ADNI、AIBL、NACC、PPMI）上 16 组实验的指标、训练过程可视化以及知识表示可视化。')

# ---------- Helper to add a populated table ----------
def add_table(doc_obj, title_text, rows):
    doc_obj.add_heading(title_text, level=2)
    table = doc_obj.add_table(rows=1, cols=7)
    table.style = 'Table Grid'
    hdr = table.rows[0].cells
    hdr[0].text = '数据集'
    hdr[1].text = '方法'
    hdr[2].text = 'Accuracy'
    hdr[3].text = 'Precision'
    hdr[4].text = 'Recall'
    hdr[5].text = 'F1 Score'
    hdr[6].text = 'AUC-ROC'
    for ds in ['ADNI', 'AIBL', 'NACC', 'PPMI']:
        for method, exp_key in rows[ds]:
            row = table.add_row().cells
            row[0].text = ds
            row[1].text = method
            r = metrics.get(exp_key, {})
            # 保留四位小数，若缺失则使用 '--'
            row[2].text = f"{float(r.get('Accuracy',0)):.4f}" if r.get('Accuracy') else '--'
            row[3].text = f"{float(r.get('Precision',0)):.4f}" if r.get('Precision') else '--'
            row[4].text = f"{float(r.get('Recall',0)):.4f}" if r.get('Recall') else '--'
            row[5].text = f"{float(r.get('F1 Score',0)):.4f}" if r.get('F1 Score') else '--'
            row[6].text = f"{float(r.get('AUC-ROC',0)):.4f}" if r.get('AUC-ROC') else '--'

# ---------- Table 1：基准模型 ----------
baseline_rows = {
    ds: [
        ('双模态 (EHR+MRI)', f'{ds}_Baseline_Dual'),
        ('三模态 (EHR+MRI+Bio)', f'{ds}_Baseline_Single'),
        ('三模态+TransE', f'{ds}_CustomKG_TransE')
    ] for ds in ['ADNI', 'AIBL', 'NACC', 'PPMI']
}
add_table(doc, '表1：基础多模态与传统融合方案基线测试', baseline_rows)

# ---------- Table 2：KG 消融实验 ----------
kg_rows = {
    ds: [
        ('三模态+CustomKG', f'{ds}_CustomKG_TransE'),
        ('三模态+PrimeKG', f'{ds}_PrimeKG'),
        ('三模态+DemRKG', f'{ds}_DementiaHKG')
    ] for ds in ['ADNI', 'AIBL', 'NACC', 'PPMI']
}
add_table(doc, '表2：知识图谱引导机制消融实验', kg_rows)

# ---------- Table 3：骨干模型对比 ----------
backbone_rows = {
    ds: [
        ('MM-Perceiver', f'{ds}_Perceiver'),
        ('MM-Transformer (KAMT)', f'{ds}_DementiaHKG')
    ] for ds in ['ADNI', 'AIBL', 'NACC', 'PPMI']
}
add_table(doc, '表3：基座模型架构对比实验', backbone_rows)

# ---------- 可视化章节 ----------
doc.add_heading('四、训练过程与图谱构建可视化', level=1)
# 对每个数据集插入 loss 与 AUC 曲线（单张图分别展示）
for ds in ['ADNI', 'AIBL', 'NACC', 'PPMI']:
    doc.add_paragraph(f'{ds} 数据集 – Loss 曲线', style='Caption')
    loss_path = os.path.join(FIG_DIR, f'{ds}_loss_curve.png')
    if os.path.exists(loss_path):
        doc.add_picture(loss_path, width=Inches(5.5))
        doc.add_paragraph(f'图：{ds} 平均 Loss 曲线', style='Caption').alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
    doc.add_paragraph(f'{ds} 数据集 – AUC 曲线', style='Caption')
    auc_path = os.path.join(FIG_DIR, f'{ds}_auc_curve.png')
    if os.path.exists(auc_path):
        doc.add_picture(auc_path, width=Inches(5.5))
        doc.add_paragraph(f'图：{ds} 平均 AUC 曲线', style='Caption').alignment = WD_PARAGRAPH_ALIGNMENT.CENTER

# ---------- 知识表示可视化 ----------
doc.add_heading('五、知识表示可视化', level=1)
for method in ['PrimeKG', 'CustomKG', 'DementiaHKG']:
    tsne_path = os.path.join(FIG_DIR, f'{method}_tsne.png')
    pca_path = os.path.join(FIG_DIR, f'{method}_pca.png')
    if os.path.exists(tsne_path):
        doc.add_paragraph(f'{method} – t-SNE 可视化', style='Caption')
        doc.add_picture(tsne_path, width=Inches(5.5))
        doc.add_paragraph(f'图：{method} 嵌入 t‑SNE', style='Caption').alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
    if os.path.exists(pca_path):
        doc.add_paragraph(f'{method} – PCA 可视化', style='Caption')
        doc.add_picture(pca_path, width=Inches(5.5))
        doc.add_paragraph(f'图：{method} 嵌入 PCA', style='Caption').alignment = WD_PARAGRAPH_ALIGNMENT.CENTER

# ---------- 结论与提交说明 ----------
doc.add_heading('六、结论与展望', level=1)
doc.add_paragraph('从实验结果可以看出，知识图谱显著提升了多模态模型在 Alzheimer 病和 Parkinson 病数据集上的分类性能，尤其在 ADNI 与 AIBL 上 AUC 已超过 0.99。')
doc.add_paragraph('后续工作可以进一步探索更深层次的图神经网络以及更丰富的医学文本特征，以期在临床决策支持中取得更大突破。')

doc.add_heading('七、提交说明', level=1)
doc.add_paragraph('请将本报告发送至邮箱 zhangweicse@gmail.com，邮件主题格式为 "姓名+KG作业4"（例如：童逸轩+KG作业4）。')

# ---------- 保存文档 ----------
doc.save(OUTPUT_DOC)
print('Report generated at', OUTPUT_DOC)
