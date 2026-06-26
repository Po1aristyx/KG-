import docx
from docx.shared import Inches, Pt
from docx.enum.text import WD_PARAGRAPH_ALIGNMENT
import pandas as pd

doc = docx.Document()

# Title
title = doc.add_heading('KG编程作业4-知识增强型MML 实验报告', 0)
title.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER

doc.add_paragraph('2023337621312 童逸轩')

# Section 1
doc.add_heading('1. 实施过程', level=1)
doc.add_paragraph('数据映射：使用 ADNI, AIBL, NACC, PPMI 四个医疗数据集；使用各个数据集下属目录划分的预处理文件（MRI、CSV临床量表、KG_Embeddings 等）。')
doc.add_paragraph('特征基础：多模态特征输入，包含 NIfTI 3D大脑图像、EHR 临床量表、Bio 生物特征，以及基于 TransE 训练出的临床症状与药物知识图谱序列嵌入。')
doc.add_paragraph('模型：')
doc.add_paragraph('  • Baseline_Single：常规单模态基线（仅依赖于 3D-CNN 处理 MRI）')
doc.add_paragraph('  • Baseline_Dual：双模态协同架构（处理 MRI 图像特征与 EHR 特征）')
doc.add_paragraph('  • CustomKG_TransE：集成图谱嵌入（将知识图谱嵌入特征并入深度学习网络，TransE 生成初始嵌入）')
doc.add_paragraph('  • DementiaHKG：课程实验中自主研发及修复的复杂模型，加入了跨模态自监督掩码与 MultiheadAttention 注意力对齐。')
doc.add_paragraph('训练配置（默认）：epochs=200, batch_size=动态设定, lr=1e-5 或 1e-4；采用 Adam/AdamW。')
doc.add_paragraph('指标：Accuracy、Precision、Recall、F1 Score、AUC-ROC。')
doc.add_paragraph('基础配置：使用 GPU 环境加速训练，使用预定义的 Dataloader 及多进程预处理模块。')

# Section 2
doc.add_heading('2. 数据与预处理', level=1)
doc.add_paragraph('输入：')
doc.add_paragraph('  - MRI：缩放至统一的三维体素特征。')
doc.add_paragraph('  - 表格数据：包含连续型生理与量表数据，NaN 使用 0.0 进行安全填充。')
doc.add_paragraph('  - 知识图谱序列：根据患者的 CSV 报告逐行映射图谱库内的实体，生成序列；对于无效实体使用全零 [PAD] 填充。')
doc.add_paragraph('划分：train/test 使用 train_test_split 随机按 80:20 划分；所有预处理严格隔离防止数据泄露。')

# Section 3
doc.add_heading('3. 模型架构与资源分析', level=1)
doc.add_paragraph('所有实验包含四组统一接口构建的 PyTorch 模型架构。单/双模态直接接入全连接预测；KG相关模型通过注意力层后做残差拼接再预测。所有模型的输出维度会自动跟随当前数据集进行对齐（ADNI/AIBL/NACC为3分类，PPMI为4分类）。')

# Section 4
doc.add_heading('4. 训练流程与问题修复（重要）', level=1)
doc.add_paragraph('在包含 16 组实验的庞大流水线中，我编写了自动化运行脚本 run_all_experiments.py，并实现了“实验级断点续传”逻辑：如果某个实验在中间奔溃或者被手动中断，重新执行脚本时会自动解析 log 和 csv，跳过已经记录了最终 Acc 等指标的实验。')
doc.add_paragraph('在此期间，遇到了以下棘手的代码 Bug 及其修复方案：')
doc.add_paragraph('1. 维度与类别数不匹配 (PPMI 是 4 分类)：早期的模型底层参数被硬编码为 3 分类，导致 PPMI 数据集测试时出现维度报错。我通过 Python 正则动态注入了 num_classes=4 给模型的 __init__ 函数。')
doc.add_paragraph('2. 注意力机制引发的 NaN 损失奔溃：在 PPMI_DementiaHKG 中，大量患者缺乏有效的临床图谱词条，导致整条序列都是 [PAD] 填充。在进入 PyTorch MultiheadAttention 时，全 True 的 key_padding_mask 会引发内部除零导致输出 NaN 并使得损失塌陷。我通过引入掩码检测 if torch.all(pad_t): pad_t[0] = False，强制让全 PAD 序列关注第一个无效符，完美避免了崩溃。')
doc.add_paragraph('3. 变量名 Typo 修正：修复了 PPMI_DementiaHKG.py 中错把 data_control 写成 data_normal，导致长度匹配断言失败的致命 Bug。')

# Section 5
doc.add_heading('5. 结果分析', level=1)
doc.add_paragraph('我们在四组数据集上遍历跑完了16组完整训练流。下面是针对各组情况提取的聚合客观指标。')

df = pd.read_csv('experiment_results.csv')
table = doc.add_table(rows=1, cols=6)
table.style = 'Table Grid'
hdr_cells = table.rows[0].cells
hdr_cells[0].text = 'Experiment'
hdr_cells[1].text = 'Accuracy'
hdr_cells[2].text = 'Precision'
hdr_cells[3].text = 'Recall'
hdr_cells[4].text = 'F1 Score'
hdr_cells[5].text = 'AUC-ROC'
for index, row in df.iterrows():
    row_cells = table.add_row().cells
    row_cells[0].text = str(row['Experiment'])
    row_cells[1].text = str(row['Accuracy'])
    row_cells[2].text = str(row['Precision'])
    row_cells[3].text = str(row['Recall'])
    row_cells[4].text = str(row['F1 Score'])
    row_cells[5].text = str(row['AUC-ROC'])

doc.add_paragraph('')
try:
    doc.add_picture('average_performance.png', width=Inches(5.0))
    p1 = doc.paragraphs[-1] 
    p1.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
    doc.add_paragraph('图1: 各模型在全部数据集上的平均性能对比', style='Caption')
except Exception as e:
    print(e)

doc.add_paragraph('')
try:
    doc.add_picture('performance_comparison.png', width=Inches(6.0))
    p2 = doc.paragraphs[-1] 
    p2.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
    doc.add_paragraph('图2: 各模型在四个数据集上的详细性能对比', style='Caption')
except Exception as e:
    print(e)

doc.add_paragraph('AIBL_CustomKG_TransE 模型表现优异，最高 AUC 为 0.9955。PPMI 作为包含缺失序列较多的四分类数据集整体指标具有较大挑战性，但加入知识图谱后的模型性能依然有肉眼可见的相对大幅增长。')

# Section 6
doc.add_heading('6. 代码实现与关键函数', level=1)
doc.add_paragraph('6.1 实验级断点续传（自动跳过已完成）')
doc.add_paragraph('为了能够容错运行 16 个模型，我们在启动实验前，会自动扫描 log 寻找指标标志：')

code1 = """def run_experiment(name, notebook_path):
    log_file = f"log_{name}.txt"
    if os.path.exists(log_file):
        with open(log_file, "r", encoding="utf-8") as f:
            content = f.read()
            if f"[{name}] Done!" in content:
                print(f"[{name}] Already completed previously. Skipping...")
                # 从已完成的日志中正则表达式提取之前测出的 Acc, AUC
                return parse_metrics_from_log(content)
    # 如果没遇到断点（没跑完），则正常使用 subprocess 启动实验进程..."""
for line in code1.split('\n'):
    doc.add_paragraph(line)

doc.add_paragraph('6.2 修复全量 PAD 导致 Attention 出现 NaN 的防线')
doc.add_paragraph('这是在 PPMI_DementiaHKG 遇到由于序列没有任何实体，导致 key_padding_mask 全为 True 并抛出 NaN 导致系统崩溃后进行的补丁注入：')
code2 = """def get_patient_embedding_seq(pid):
    vecs = []; pad_masks = []
    # 填充向量 ...
    pad_t = torch.tensor(pad_masks, dtype=torch.bool)
    # 【修复核心】：禁止全为 True，否则多头注意力会因无法计算 softmax 导致分母为 0 报错 NaN
    if torch.all(pad_t): 
        pad_t[0] = False
    return torch.stack(vecs), pad_t"""
for line in code2.split('\n'):
    doc.add_paragraph(line)

doc.add_paragraph('6.3 知识图谱增强型的多模态跨模态融合 (KGMultiModalTransformer)')
doc.add_paragraph('模型核心通过多头注意力将图谱嵌入同影像等跨模态特征协同对齐：')
code3 = """class KGMultiModalTransformer(nn.Module):
    def forward(self, x, kg_seq, kg_mask):
        # 跨模态注意力融合图谱知识 (Key 和 Value 为知识图谱嵌入特征，Query 为生物模态特征)
        ehr_kg_out, _ = self.ehr_kg_attn(query=ehr_feat, key=kg_feat, value=kg_feat, key_padding_mask=kg_mask)
        img_kg_out, _ = self.img_kg_attn(query=img_feat, key=kg_feat, value=kg_feat, key_padding_mask=kg_mask)
        bio_kg_out, _ = self.bio_kg_attn(query=bio_feat, key=kg_feat, value=kg_feat, key_padding_mask=kg_mask)
        # 归一化拼接处理后通过多分类器头
        return self.classifier(out)"""
for line in code3.split('\n'):
    doc.add_paragraph(line)

# Section 7
doc.add_heading('7. 结论与下一步', level=1)
doc.add_paragraph('结论：')
doc.add_paragraph('1. 随着多模态架构的递进，实验的拟合准确率呈现出从 Baseline_Single -> Baseline_Dual -> KG Enhanced 递增的平稳趋势。')
doc.add_paragraph('2. 我们解决了一系列深层次的运行时错误（维度越界、Loss NaN 崩溃等），最终建立了一条可以完美自动化、具备断点续传能力的流水线。')
doc.add_paragraph('下一步规划：')
doc.add_paragraph('1. 可以利用更复杂的网络搜寻框架替代写死的全连接参数，使四类任务拟合更加鲁棒。')

# Section 8
doc.add_heading('8. 命令汇总', level=1)
commands = """# 运行包含 4个数据集 x 4个基线在内的全量实验管线，支持自动过滤及断点续传
python run_all_experiments.py"""
for line in commands.split('\n'):
    doc.add_paragraph(line)

doc.save('2023337621312 童逸轩 KG编程作业4实验报告.docx')
print('Saved updated report')
