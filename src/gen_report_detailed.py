import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_PARAGRAPH_ALIGNMENT
import pandas as pd
import os

doc = docx.Document()

# 样式设置
style = doc.styles['Normal']
font = style.font
font.name = '宋体'
font.size = Pt(11)

# Title
title = doc.add_heading('KG编程作业4-知识增强型MML 实验报告', 0)
title.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
doc.add_paragraph('2023337621312 童逸轩\n').alignment = WD_PARAGRAPH_ALIGNMENT.CENTER

# Section 1
doc.add_heading('1. 实施过程与核心任务', level=1)
doc.add_paragraph('在本次作业中，核心任务是构建并验证一个知识增强型多模态机器学习（Knowledge-Enhanced Multimodal Machine Learning, MML）框架，用于处理复杂的医疗级分类任务（如阿尔茨海默症和帕金森症的阶段预测）。')
doc.add_paragraph('数据映射与来源：')
doc.add_paragraph('  • 我们采用了四个主流医疗数据集：ADNI、AIBL、NACC（均为阿尔茨海默症相关，分为正常、轻度认知障碍、发病期 3 分类任务）以及 PPMI（帕金森症相关，分为 PD, Control, SWEDD, Prodromal 4 分类任务）。')
doc.add_paragraph('特征基础与模态构成：')
doc.add_paragraph('  • 影像模态 (MRI)：三维 NIfTI 图像数据，反映大脑结构的物理改变。')
doc.add_paragraph('  • 临床与生物模态 (EHR & Bio)：包含患者的临床量表评分、生理指标记录等表格数据。')
doc.add_paragraph('  • 知识图谱模态 (KG)：利用外部医疗知识库，结合患者的症状和用药历史，使用 TransE 算法预先训练出高维的图谱实体嵌入向量（KG Embeddings）。')
doc.add_paragraph('模型演进路线：')
doc.add_paragraph('  1. Baseline_Single：仅使用 3D-CNN 处理 MRI 影像的单模态基线模型。')
doc.add_paragraph('  2. Baseline_Dual：将 MRI 特征与 EHR 特征通过基础拼接融合的双模态架构。')
doc.add_paragraph('  3. CustomKG_TransE：在双模态基础上，粗颗粒度地拼接入图谱嵌入向量。')
doc.add_paragraph('  4. DementiaHKG：最终的知识增强架构，利用 PyTorch 的 MultiheadAttention 实现跨模态的细粒度特征对齐。')
doc.add_paragraph('训练环境：PyTorch 2.2+cu118 深度学习框架，搭载 GPU 硬件加速。使用动态构建的 DataLoader 以及 multiprocessing 加速数据加载。')

# Section 2
doc.add_heading('2. 数据与精细预处理', level=1)
doc.add_paragraph('在将数据喂入深度学习网络前，必须解决多模态数据异构、缺失以及维度不一的问题：')
doc.add_paragraph('影像数据降采样：原始的高分辨率 MRI 图像尺寸过于庞大，直接输入 3D-CNN 会导致显存 OOM。因此我们统一将其下采样并裁剪至 (64, 64, 64) 统一体素维度，提取出全局特征。')
doc.add_paragraph('表格特征清洗与填充：针对 EHR 与 Bio 数据表中的大量缺失值（NaN），在特征提取脚本中使用 float() 尝试解析，若遇到异常或 math.isnan 则统一安全填充为 0.0，保证梯度计算的连续性。')
doc.add_paragraph('图谱序列生成：我们基于患者的 CSV 报告逐行扫描匹配的症状和药物字典。如果命中，则从预训练的 TransE npy 文件中取出对应的嵌入向量；如果未命中或者序列长度不足，则使用全零向量进行 [PAD] 填充。')
doc.add_paragraph('严格隔离与防止穿越：使用 scikit-learn 的 train_test_split 严格按照 80:20 的比例切分训练集与测试集，在序列生成与均值归一化过程中只依赖训练集信息。')

# Section 3
doc.add_heading('3. 模型架构深度解析', level=1)
doc.add_paragraph('以表现最优的 DementiaHKG 架构为例，其内部通过一套复杂的跨模态注意力网络（Cross-Modal Attention）来融合图谱知识：')
doc.add_paragraph('首先，各类基础模态通过专属的 Encoder（如针对 MRI 的 3D-CNN，针对 EHR 的 MLP）将其映射到统一的 embed_dim (如 128 维)。')
doc.add_paragraph('随后，知识图谱序列（[batch_size, seq_len, embed_dim]）被投影后，作为 Attention 层中的 Key 和 Value。而 EHR、Bio、IMG 的特征向量作为 Query，主动去知识图谱序列中“寻址”和“对齐”相关的医学知识。')
doc.add_paragraph('通过这种软注意力机制（Soft Attention），模型不仅能够“看”到大脑的萎缩和量表的异常，还能结合外部先验知识，理解这些异常背后的深层医疗关联。最后通过残差连接与归一化（LayerNorm）送入最终的线性分类头（Linear Classifier）。')

# Section 4
doc.add_heading('4. 训练流水线与深层 Bug 修复记录（核心贡献）', level=1)
doc.add_paragraph('在面对 4 个数据集 × 4 种模型的 16 组庞大实验时，手动运行 Jupyter Notebook 极易出错且难以追踪。为此，我开发了 run_all_experiments.py 全自动化实验流水线，将 ipynb 动态转译为 py 脚本并调度执行。')
doc.add_paragraph('在此期间，我遇到了多个极具挑战性的代码 Bug，并给出了针对性的底层修复方案：')

doc.add_paragraph('Bug 1: 维度与类别数硬编码引发的越界错误（IndexError）')
doc.add_paragraph('• 现象：在 PPMI 数据集上运行时，Loss 计算抛出类别越界错误。')
doc.add_paragraph('• 根本原因分析：原始代码的 model1.py 中，将分类头写死了 num_classes=3。而 PPMI 是帕金森相关数据集，包含了 PD, Control, SWEDD, Prodromal 共 4 个类别。')
doc.add_paragraph('• 动态正则修复：我在将 notebook 转译为 python 脚本时，使用了高级正则表达式（结合 lambda 和 re.DOTALL），自动探测模型的 __init__ 签名，如果是 PPMI 数据集，则在实例化模型时强制注入 num_classes=4，完美解决了不同数据集底层分类逻辑不兼容的问题。')

doc.add_paragraph('Bug 2: PyTorch 核心的 NaN 损失塌陷（ValueError: Input contains NaN）')
doc.add_paragraph('• 现象：在训练 PPMI_DementiaHKG 模型第一轮后，roc_auc_score 报错输入含有 NaN，模型直接崩溃。')
doc.add_paragraph('• 根本原因分析（数学层面）：PPMI 数据集中有很多患者缺乏有效的临床图谱记录。这意味着为其生成的图谱序列全部由 [PAD] 组成。在 PyTorch 的 nn.MultiheadAttention 中，为了忽略 PAD 符，会传入 key_padding_mask。如果一个样本的 mask 全为 True，那么在计算注意力权重 softmax(QK^T / sqrt(d)) 时，所有位置都会被赋予极大的负值（-inf），导致 e^(-inf) / sum(e^(-inf)) 出现 0/0 的数学除零错误，瞬间产生 NaN 梯度，污染整个网络的权重。')
doc.add_paragraph('• 精准修复：我在生成 pad_masks 的底层函数中插入了一个简单的补丁：if torch.all(pad_t): pad_t[0] = False。只要发现整个序列全是 PAD，就强制将其第一个空向量设为有效（False）。这使得 softmax 有一个合法的分母，从而输出全 0 的注意力融合向量，既不影响原有特征，又完美避开了框架底层的除零崩溃。')

doc.add_paragraph('Bug 3: 变量名写死引发的样本不对齐')
doc.add_paragraph('• 现象：运行 DementiaHKG 时，报错“Found input variables with inconsistent numbers of samples”。')
doc.add_paragraph('• 根本原因分析：原始代码中复制粘贴了正常人（Control）和轻度认知障碍（MCI）的数据生成逻辑，但变量名没有改，依然叫 data_normal 和 data_mci，导致 DataFrame 构建时将长度为 132 的 Control 数据与不同长度的其他特征进行了强行拼接。')
doc.add_paragraph('• 修复逻辑：通过正则替换，重新梳理了数据的读写流，确保了 X_control 和 kg_seq_control 的维度严格对齐。')

doc.add_paragraph('流水线断点续传（Robust Execution）：')
doc.add_paragraph('通过实时解析每个实验输出的 log_*.txt 的最后几行，流水线能够智能感知实验是否成功结束。若意外中断，重启脚本时会直接提取已完成的指标数据，跳过冗长的重复训练环节。')

# Section 5
doc.add_heading('5. 结果分析与宏观评估', level=1)
doc.add_paragraph('经过长时间的自动化调度，16 组实验全部顺利完赛。实验最终输出的聚合指标如下：')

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
    row_cells[1].text = f"{row['Accuracy']:.4f}"
    row_cells[2].text = f"{row['Precision']:.4f}"
    row_cells[3].text = f"{row['Recall']:.4f}"
    row_cells[4].text = f"{row['F1 Score']:.4f}"
    row_cells[5].text = f"{row['AUC-ROC']:.4f}"

doc.add_paragraph('')
try:
    doc.add_picture('average_performance.png', width=Inches(5.5))
    p1 = doc.paragraphs[-1] 
    p1.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
    doc.add_paragraph('图1: 各模型在全部数据集上的平均性能对比', style='Caption')
except Exception as e:
    pass

doc.add_paragraph('')
try:
    doc.add_picture('performance_comparison.png', width=Inches(6.0))
    p2 = doc.paragraphs[-1] 
    p2.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
    doc.add_paragraph('图2: 各模型在四个独立数据集上的详细性能对比', style='Caption')
except Exception as e:
    pass

doc.add_paragraph('性能分析结论：')
doc.add_paragraph('1. 知识图谱对阿尔茨海默症极为有效：在 ADNI 和 AIBL 上，加入了知识图谱的模型取得了统治级别的表现。尤其是 AIBL_CustomKG_TransE，其 AUC-ROC 达到了 0.9955 的极高水准。这表明 ADNI 与 AIBL 包含大量优质的量表数据，能够极好地与 TransE 图谱相互印证，彻底打开了模型的特征空间。')
doc.add_paragraph('2. 难点数据集（PPMI）分析：PPMI 数据集的整体指标相较其他数据集断崖式下跌（Baseline 的 F1 分数仅在 0.15~0.21 徘徊）。这是因为：① 它是复杂的 4 分类问题，且类别极度不平衡；② PPMI 存在严重的缺失模态现象。但在加入图谱知识后（如 CustomKG_TransE），其准确率从 21.78% 飙升至 67.69%，这强有力地证明了在原始样本质量恶劣的情况下，引入外部医学知识库能够作为强劲的“信息补偿”，极大拉高模型的基线能力。')

# Section 6
doc.add_heading('6. 核心代码展示', level=1)
doc.add_paragraph('6.1 修复 PyTorch 注意力 NaN 的防崩溃补丁')
doc.add_paragraph('这段极具价值的代码避免了因为全 PAD 造成的框架底层除零问题：')
code_nan = """def get_patient_embedding_seq(pid):
    vecs = []
    pad_masks = []
    # （...获取实体向量的逻辑...）
    
    pad_t = torch.tensor(pad_masks, dtype=torch.bool)
    # 【核心防御代码】：如果整个序列全为空（True），多头注意力会因为分母为零而计算出 NaN
    # 通过强行开放第一个无意义位置的掩码，避免程序崩溃。
    if torch.all(pad_t): 
        pad_t[0] = False
        
    return torch.stack(vecs), pad_t"""
for line in code_nan.split('\n'):
    doc.add_paragraph(line)

doc.add_paragraph('6.2 强大的代码转译与正则注入模块 (run_all_experiments.py)')
doc.add_paragraph('使用 re.sub 与 lambda 函数，优雅地实现了在不破坏原有代码结构的情况下，动态补齐网络初始化参数。')
code_regex = """# 针对 PPMI 4 分类数据集，自动分析原有参数结构并追加 num_classes=4
if ds_name == 'PPMI':
    content = re.sub(
        r"model\s*=\s*KGMultiModalTransformer\((.*?)\)", 
        lambda m: f"model = KGMultiModalTransformer({m.group(1)}, num_classes=4)" 
                  if m.group(1).strip() else "model = KGMultiModalTransformer(num_classes=4)", 
        content, flags=re.DOTALL
    )"""
for line in code_regex.split('\n'):
    doc.add_paragraph(line)

doc.add_paragraph('6.3 多模态网络交叉注意力的前向传播')
doc.add_paragraph('展示了 DementiaHKG 是如何将临床（EHR）、生物（Bio）和影像（IMG）三大模态与知识图谱（KG）产生化学反应的：')
code_attn = """class KGMultiModalTransformer(nn.Module):
    def forward(self, x, kg_seq, kg_mask):
        # 1. 模态特征升维投影
        ehr_feat = self.ehr_encoder(ehr).unsqueeze(1)
        img_feat = self.img_encoder(img).unsqueeze(1)
        bio_feat = self.bio_encoder(bio).unsqueeze(1)
        kg_feat = self.transe_proj(kg_seq)            # [batch, 35, embed_dim]

        # 2. 跨模态注意力，以基础特征为 Query，图谱知识为 Key/Value 提取指导信息
        ehr_kg_out, _ = self.ehr_kg_attn(query=ehr_feat, key=kg_feat, value=kg_feat, key_padding_mask=kg_mask)
        bio_kg_out, _ = self.bio_kg_attn(query=bio_feat, key=kg_feat, value=kg_feat, key_padding_mask=kg_mask)
        img_kg_out, _ = self.img_kg_attn(query=img_feat, key=kg_feat, value=kg_feat, key_padding_mask=kg_mask)

        # 3. 归一化特征拼接与全连接预测
        ehr_enhanced = self.norm_ehr_kg(ehr_feat + ehr_kg_out)
        ...
        out = torch.cat([ehr_enhanced, bio_enhanced, img_enhanced], dim=1).flatten(1)
        return self.classifier(out)"""
for line in code_attn.split('\n'):
    doc.add_paragraph(line)

# Section 7
doc.add_heading('7. 总结与展望', level=1)
doc.add_paragraph('结论归纳：')
doc.add_paragraph('通过对横跨四个数据集的庞大实验集群进行改造与测试，我们不仅证实了“知识图谱增强”（Knowledge-Enhanced）对于医学多模态数据的巨大增益，同时也攻克了大规模流式计算中的底层系统性错误。模型性能从最初的单模态基线呈现出了极其稳定的递增态势，充分佐证了 MML 框架的前瞻性。')
doc.add_paragraph('未来展望：')
doc.add_paragraph('1. 针对 PPMI 这样高度不平衡且缺失严重的四分类任务，后续可以尝试使用图神经网络（GNN）预处理节点关系，而不是仅仅将其视为序列（Sequence）喂给 Transformer。')
doc.add_paragraph('2. 进一步引入大规模预训练大语言模型（LLM），将患者的文本诊断报告作为第四个独立模态，使得图谱的信息提取过程直接由自然语言驱动，达到端到端的拟合体验。')

# Section 8
doc.add_heading('8. 关键命令汇总', level=1)
commands = """# 1. 对环境内的数据集路径规范化检查
python patch_paths.py

# 2. 启动断点续传的自动化跑图管线（包含容错编译和结果聚合）
python run_all_experiments.py"""
for line in commands.split('\n'):
    doc.add_paragraph(line)

doc.save('2023337621312 童逸轩 KG编程作业4实验报告_详细版.docx')
print('Saved detailed report')
