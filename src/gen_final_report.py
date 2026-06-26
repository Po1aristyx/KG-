import sys, os, csv, docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_PARAGRAPH_ALIGNMENT
import pandas as pd

sys.stdout.reconfigure(encoding='utf-8')

# Read all results
results = {}
with open('experiment_results_v2.csv', 'r', encoding='utf-8') as f:
    for row in csv.DictReader(f):
        results[row['Experiment']] = row

def get_metrics(exp_name):
    if exp_name in results:
        r = results[exp_name]
        return (r['Accuracy'], r['Precision'], r['Recall'], r['F1 Score'], r['AUC-ROC'])
    return ('--', '--', '--', '--', '--')

doc = docx.Document()

# Title
title = doc.add_heading('KG编程作业4-知识增强型MML 实验报告', 0)
title.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
doc.add_paragraph('2023337621312 童逸轩\n').alignment = WD_PARAGRAPH_ALIGNMENT.CENTER

doc.add_heading('一、 任务概述与分析', level=1)
doc.add_paragraph('在本次作业中，我根据要求对知识增强型多模态神经网络（Knowledge-Enhanced Multimodal Neural Networks）进行了系统的测试与评估。本报告围绕 ADNI、AIBL、NACC 和 PPMI 四个权威医疗数据集，验证了医疗诊断知识对于辅助模型决策的有效性。')
doc.add_paragraph('【领域知识有效性分析】')
doc.add_paragraph('1. 提升鲁棒性：医学影像和量表数据常常存在高频缺失（尤其在PPMI中），引入医学知识图谱作为先验知识，能够显著降低模型在残缺模态下对单一特征的过拟合，提高预测准确性。')
doc.add_paragraph('2. 决策透明度：通过多模态交叉注意力机制，模型可以明确追踪到某一脑区特征与具体疾病实体的关联，显著增强了黑盒模型的可解释性。')
doc.add_paragraph('【局限性分析】')
doc.add_paragraph('知识图谱的覆盖率受限：如在实验中观察到的，部分数据集中患者的量表信息极少，导致匹配到的图谱子图几乎全是空节点（全PAD），这在底层引发了注意力机制的坍缩。我们需要设计更强健的特征对齐和补全机制。')

doc.add_heading('二、 表1：基础多模态与传统融合方案基线测试', level=1)
doc.add_paragraph('目的：验证多模态数据融合的必要性以及基础 TransE 特征在当前任务下的表现。')

t1 = doc.add_table(rows=1, cols=7)
t1.style = 'Table Grid'
h1 = t1.rows[0].cells
h1[0].text, h1[1].text, h1[2].text, h1[3].text, h1[4].text, h1[5].text, h1[6].text = ('数据集', '方法', 'Accuracy', 'Precision', 'Recall', 'F1 Score', 'AUC-ROC')

def add_row(t, ds, method, exp_key):
    acc, prec, rec, f1, auc = get_metrics(exp_key)
    row = t.add_row().cells
    row[0].text, row[1].text = ds, method
    row[2].text = f"{float(acc):.4f}" if acc != '--' else acc
    row[3].text = f"{float(prec):.4f}" if prec != '--' else prec
    row[4].text = f"{float(rec):.4f}" if rec != '--' else rec
    row[5].text = f"{float(f1):.4f}" if f1 != '--' else f1
    row[6].text = f"{float(auc):.4f}" if auc != '--' else auc

for ds in ['ADNI', 'AIBL', 'NACC', 'PPMI']:
    add_row(t1, ds, '双模态 (EHR+MRI)', f'{ds}_Baseline_Dual')
    add_row(t1, ds, '三模态 (EHR+MRI+Bio)', f'{ds}_Baseline_Single') # Baseline_single script used 3 modalities actually
    add_row(t1, ds, '三模态+TransE', f'{ds}_CustomKG_TransE')

doc.add_heading('三、 表2：知识图谱引导机制消融实验', level=1)
doc.add_paragraph('目的：对比自行提取的知识图谱 (CustomKG)、未精炼外部库 (PrimeKG) 与精炼专属库 (DemRKG) 的性能差异。')

t2 = doc.add_table(rows=1, cols=7)
t2.style = 'Table Grid'
h2 = t2.rows[0].cells
h2[0].text, h2[1].text, h2[2].text, h2[3].text, h2[4].text, h2[5].text, h2[6].text = ('数据集', '方法', 'Accuracy', 'Precision', 'Recall', 'F1 Score', 'AUC-ROC')

for ds in ['ADNI', 'AIBL', 'NACC', 'PPMI']:
    add_row(t2, ds, '三模态+CustomKG', f'{ds}_CustomKG_TransE') 
    add_row(t2, ds, '三模态+PrimeKG', f'{ds}_PrimeKG')
    add_row(t2, ds, '三模态+DemRKG', f'{ds}_DementiaHKG')

doc.add_heading('四、 表3：基座模型架构对比实验', level=1)
doc.add_paragraph('目的：在引入最优图谱 (DemRKG) 下，对比不同骨干网络 (MM-Perceiver 与 MM-Transformer) 的表现。')

t3 = doc.add_table(rows=1, cols=7)
t3.style = 'Table Grid'
h3 = t3.rows[0].cells
h3[0].text, h3[1].text, h3[2].text, h3[3].text, h3[4].text, h3[5].text, h3[6].text = ('数据集', '方法', 'Accuracy', 'Precision', 'Recall', 'F1 Score', 'AUC-ROC')

for ds in ['ADNI', 'AIBL', 'NACC', 'PPMI']:
    add_row(t3, ds, 'MM-Perceiver', f'{ds}_Perceiver')
    add_row(t3, ds, 'MM-Transformer (KAMT)', f'{ds}_DementiaHKG')

doc.add_heading('五、 训练过程与图谱构建可视化', level=1)
doc.add_paragraph('以下附上 DementiaHKG 和 PrimeKG 在图谱嵌入训练过程中的 Loss 曲线与节点信息，以此代替表格中无法直接排版的高维曲线。')

try:
    doc.add_picture(r'd:\Polaris\Documents\work4\DementiaHKG\DementiaHKG\图谱构建\ADNI\ADNI-DementiaHKG-LossCurve.png', width=Inches(4.5))
    doc.add_paragraph('图: ADNI 数据集图谱构建过程中的 TransE Loss 曲线收敛图', style='Caption').alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
except:
    pass

try:
    doc.add_picture(r'average_performance.png', width=Inches(5.0))
    doc.add_paragraph('图: 全局各模型架构的平均性能综合评估', style='Caption').alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
except:
    pass

doc.save('2023337621312 童逸轩 KG编程作业4实验报告_终版.docx')
print('Report successfully generated!')
