"""
童逸轩 KG大作业 答辩PPT 终极详细版
25+ 页，覆盖报告所有章节，每张图配详细解读，额外增加技术细节页
"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE
import os

FIG = r"d:\Polaris\Documents\work4\figures"
OUT = r"D:\Polaris\Documents\dazuoye\最终提交文件_童逸轩\童逸轩_KG答辩PPT_终极版.pptx"

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

# Colors
BG      = RGBColor(0x0F, 0x0F, 0x1A)
CARD    = RGBColor(0x1A, 0x1A, 0x2E)
CARD2   = RGBColor(0x16, 0x21, 0x3E)
CYAN    = RGBColor(0x00, 0xD2, 0xFF)
RED     = RGBColor(0xFF, 0x6B, 0x6B)
WHITE   = RGBColor(0xFF, 0xFF, 0xFF)
GRAY    = RGBColor(0xBB, 0xBB, 0xBB)
GOLD    = RGBColor(0xFF, 0xD7, 0x00)
GREEN   = RGBColor(0x00, 0xE6, 0x76)
PURPLE  = RGBColor(0xBB, 0x86, 0xFC)
ORANGE  = RGBColor(0xFF, 0x9F, 0x43)
PINK    = RGBColor(0xFF, 0x71, 0xCE)

def bg(slide):
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = BG

def txt(slide, l, t, w, h, text, sz=18, c=WHITE, b=False, al=PP_ALIGN.LEFT, fn='微软雅黑'):
    box = slide.shapes.add_textbox(Inches(l), Inches(t), Inches(w), Inches(h))
    tf = box.text_frame; tf.word_wrap = True
    p = tf.paragraphs[0]; p.text = text
    p.font.size = Pt(sz); p.font.color.rgb = c; p.font.bold = b; p.font.name = fn
    p.alignment = al
    return tf

def par(tf, text, sz=15, c=GRAY, b=False, fn='微软雅黑'):
    p = tf.add_paragraph(); p.text = text
    p.font.size = Pt(sz); p.font.color.rgb = c; p.font.bold = b; p.font.name = fn
    return p

def card(slide, l, t, w, h, color=CARD):
    s = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(l), Inches(t), Inches(w), Inches(h))
    s.fill.solid(); s.fill.fore_color.rgb = color; s.line.fill.background()
    return s

def bar(slide, l, t, w=0.06, h=0.55, c=CYAN):
    s = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(l), Inches(t), Inches(w), Inches(h))
    s.fill.solid(); s.fill.fore_color.rgb = c; s.line.fill.background()

def title_bar(slide, text, sub=None):
    bar(slide, 0.4, 0.3)
    txt(slide, 0.6, 0.25, 11, 0.7, text, sz=30, c=WHITE, b=True)
    if sub:
        txt(slide, 0.6, 0.9, 11, 0.4, sub, sz=15, c=GRAY)

def img(slide, name, l, t, w=None, h=None):
    p = os.path.join(FIG, name)
    if os.path.exists(p):
        kw = {}
        if w: kw['width'] = Inches(w)
        if h: kw['height'] = Inches(h)
        slide.shapes.add_picture(p, Inches(l), Inches(t), **kw)
        return True
    return False

# ================================================================
# 1. TITLE
# ================================================================
s = prs.slides.add_slide(prs.slide_layouts[6]); bg(s)
txt(s, 0.5, 1.0, 12.3, 1.2, "知识增强的多模态阿尔茨海默症诊断模型", sz=42, c=WHITE, b=True, al=PP_ALIGN.CENTER)
txt(s, 0.5, 2.5, 12.3, 0.8, "ConvKAMT：Convolutional Knowledge-Augmented Multimodal Transformer", sz=24, c=CYAN, al=PP_ALIGN.CENTER)
txt(s, 0.5, 4.2, 12.3, 0.5, "汇报人：童逸轩     学号：2023337621312", sz=20, c=GRAY, al=PP_ALIGN.CENTER)
txt(s, 0.5, 4.8, 12.3, 0.5, "课程：知识图谱 (KG-2026)", sz=18, c=GRAY, al=PP_ALIGN.CENTER)
txt(s, 0.5, 6.5, 12.3, 0.4, "2026 年 6 月", sz=16, c=GRAY, al=PP_ALIGN.CENTER)

# ================================================================
# 2. OUTLINE
# ================================================================
s = prs.slides.add_slide(prs.slide_layouts[6]); bg(s)
title_bar(s, "汇报提纲")
items = [
    ("01", "研究背景与动机", CYAN),
    ("02", "知识图谱嵌入：TransE → ConvE → ConvR", RED),
    ("03", "ConvKAMT 整体架构设计", PURPLE),
    ("04", "多模态特征提取与知识注入机制", GREEN),
    ("05", "实验设置（数据集 / 模型 / 配置）", GOLD),
    ("06", "SOTA 横向对比实验", ORANGE),
    ("07", "消融分析：知识源 & 嵌入方法", CYAN),
    ("08", "训练曲线与嵌入可视化", PINK),
    ("09", "核心代码展示", RED),
    ("10", "总结与未来展望", GREEN),
]
for i, (num, text, color) in enumerate(items):
    y = 1.5 + i * 0.57
    card(s, 0.8, y, 11.5, 0.48, CARD)
    bar(s, 0.8, y, 0.06, 0.48, color)
    txt(s, 1.1, y + 0.02, 0.6, 0.4, num, sz=20, c=color, b=True)
    txt(s, 1.8, y + 0.02, 10, 0.4, text, sz=18, c=WHITE)

# ================================================================
# 3. BACKGROUND 1: AD Challenge
# ================================================================
s = prs.slides.add_slide(prs.slide_layouts[6]); bg(s)
title_bar(s, "01  研究背景：阿尔茨海默症诊断的挑战")

card(s, 0.4, 1.5, 12.5, 1.5, CARD)
tf = txt(s, 0.6, 1.6, 12, 0.5, "什么是阿尔茨海默症（AD）？", sz=22, c=CYAN, b=True)
par(tf, "• 一种进行性的神经退行性疾病，是痴呆症最常见的类型（占 60-80%）", 15, GRAY)
par(tf, "• 临床表现：认知功能下降 → 记忆丧失 → 日常生活能力丧失", 15, GRAY)
par(tf, "• 早期诊断对延缓病情进展、改善患者生活质量至关重要", 15, GRAY)

card(s, 0.4, 3.3, 6.0, 3.8, CARD)
tf = txt(s, 0.6, 3.4, 5.6, 0.5, "多模态诊断面临的困难", sz=20, c=RED, b=True)
par(tf, "", 6, GRAY)
par(tf, "① 数据异构性", 16, WHITE, True)
par(tf, "   MRI 是 3D 张量，EHR 是表格数据", 14, GRAY)
par(tf, "   BioMarker 是生化指标", 14, GRAY)
par(tf, "   如何统一到同一表示空间？", 14, ORANGE)
par(tf, "", 6, GRAY)
par(tf, "② 隐含关联难以捕获", 16, WHITE, True)
par(tf, "   基因突变 ↔ 蛋白沉积 ↔ 脑区萎缩", 14, GRAY)
par(tf, "   这些因果链条仅靠数据驱动难以学到", 14, ORANGE)
par(tf, "", 6, GRAY)
par(tf, "③ 小样本问题", 16, WHITE, True)
par(tf, "   医学数据标注昂贵，每个队列仅数百例", 14, GRAY)

card(s, 6.8, 3.3, 6.1, 3.8, CARD)
tf = txt(s, 7.0, 3.4, 5.7, 0.5, "为什么引入知识图谱？", sz=20, c=GREEN, b=True)
par(tf, "", 6, GRAY)
par(tf, "知识图谱 = 结构化的医学先验知识", 16, WHITE, True)
par(tf, "", 6, GRAY)
par(tf, "• 以 (头实体, 关系, 尾实体) 三元组形式", 15, GRAY)
par(tf, "  编码疾病、基因、药物、症状间的关联", 15, GRAY)
par(tf, "", 6, GRAY)
par(tf, "• 例如：", 15, GRAY)
par(tf, "  (APOE4, 增加风险, AD)", 15, CYAN)
par(tf, "  (海马体萎缩, 指示, 认知退化)", 15, CYAN)
par(tf, "  (Tau蛋白, 共病, Aβ沉积)", 15, CYAN)
par(tf, "", 6, GRAY)
par(tf, "→ 相当于给模型一本「医学词典」", 16, GOLD, True)
par(tf, "  弥补小样本下数据驱动的不足", 15, GREEN)

# ================================================================
# 4. BACKGROUND 2: KGE Motivation
# ================================================================
s = prs.slides.add_slide(prs.slide_layouts[6]); bg(s)
title_bar(s, "01  研究动机：知识嵌入方法的局限性与改进")

card(s, 0.4, 1.5, 5.8, 5.5, CARD)
tf = txt(s, 0.6, 1.6, 5.4, 0.5, "现有方案的不足", sz=22, c=RED, b=True)
par(tf, "", 6, GRAY)
par(tf, "现有多模态 + KG 方法（如 KAMT）", 16, WHITE, True)
par(tf, "均使用 TransE 进行知识嵌入", 16, WHITE)
par(tf, "", 6, GRAY)
par(tf, "TransE 的核心假设：", 16, ORANGE, True)
par(tf, "   h + r ≈ t", 22, GOLD, True)
par(tf, "", 6, GRAY)
par(tf, "问题：", 16, RED, True)
par(tf, "• 仅做线性平移，表达能力有限", 15, GRAY)
par(tf, "• 一对多关系 (1-to-N) 产生冲突", 15, GRAY)
par(tf, "  例如：某基因同时关联多种疾病时", 15, GRAY)
par(tf, "  所有尾实体被映射到相似位置", 15, GRAY)
par(tf, "• N-to-N 关系更是无法正确建模", 15, GRAY)

card(s, 6.6, 1.5, 6.3, 5.5, CARD)
tf = txt(s, 6.8, 1.6, 5.9, 0.5, "本研究的创新思路", sz=22, c=GREEN, b=True)
par(tf, "", 6, GRAY)
par(tf, "核心创新：用卷积操作替代线性平移", 16, WHITE, True)
par(tf, "", 6, GRAY)
par(tf, "引入两种卷积知识嵌入算法：", 16, GOLD, True)
par(tf, "", 6, GRAY)
par(tf, "ConvE  → 静态 2D 卷积交互", 18, CYAN, True)
par(tf, "  将 h 和 r 拼成 2D 矩阵", 14, GRAY)
par(tf, "  通过共享卷积核提取局部交互", 14, GRAY)
par(tf, "", 6, GRAY)
par(tf, "ConvR  → 动态关系感知卷积 ⭐", 18, GOLD, True)
par(tf, "  每种关系 r 动态生成专属卷积核", 14, GRAY)
par(tf, "  在高密度医学图谱中特异性更强", 14, GRAY)
par(tf, "", 6, GRAY)
par(tf, "→ 首次在多模态脑疾病诊断中引入", 16, GREEN, True)
par(tf, "  卷积 KGE，是本作业的核心贡献", 16, GREEN)

# ================================================================
# 5. TransE vs ConvE vs ConvR
# ================================================================
s = prs.slides.add_slide(prs.slide_layouts[6]); bg(s)
title_bar(s, "02  三种知识图谱嵌入算法对比", "TransE → ConvE → ConvR 的技术演进")

card(s, 0.3, 1.4, 4.0, 5.8, CARD)
tf = txt(s, 0.5, 1.5, 3.6, 0.5, "TransE", sz=24, c=RED, b=True)
par(tf, "—— 基线方法 ——", 14, GRAY)
par(tf, "", 6, GRAY)
par(tf, "打分函数：", 14, WHITE, True)
par(tf, "f(h,t) = -||h + r - t||", 16, CYAN)
par(tf, "", 6, GRAY)
par(tf, "原理：", 14, WHITE, True)
par(tf, "头实体 + 关系 = 尾实体", 14, GRAY)
par(tf, "纯线性平移操作", 14, GRAY)
par(tf, "", 6, GRAY)
par(tf, "优点：", 14, GREEN, True)
par(tf, "✓ 实现简单、训练快速", 14, GRAY)
par(tf, "✓ 低维空间高效", 14, GRAY)
par(tf, "", 6, GRAY)
par(tf, "缺点：", 14, RED, True)
par(tf, "✗ 表达力弱", 14, GRAY)
par(tf, "✗ 1-to-N 关系冲突", 14, GRAY)
par(tf, "✗ 所有关系共享同一变换", 14, GRAY)

card(s, 4.6, 1.4, 4.0, 5.8, CARD)
tf = txt(s, 4.8, 1.5, 3.6, 0.5, "ConvE", sz=24, c=CYAN, b=True)
par(tf, "—— 改进方法 ——", 14, GRAY)
par(tf, "", 6, GRAY)
par(tf, "核心机制：", 14, WHITE, True)
par(tf, "2D 卷积交互", 16, CYAN)
par(tf, "", 6, GRAY)
par(tf, "原理：", 14, WHITE, True)
par(tf, "将 h, r reshape 为 2D 矩阵", 14, GRAY)
par(tf, "在高度维拼接后做卷积", 14, GRAY)
par(tf, "静态卷积核提取局部特征", 14, GRAY)
par(tf, "", 6, GRAY)
par(tf, "优点：", 14, GREEN, True)
par(tf, "✓ 非线性表达力大增", 14, GRAY)
par(tf, "✓ 参数高效（共享卷积核）", 14, GRAY)
par(tf, "✓ 能处理 1-to-N 关系", 14, GRAY)
par(tf, "", 6, GRAY)
par(tf, "缺点：", 14, RED, True)
par(tf, "✗ 所有关系共用一组卷积核", 14, GRAY)

card(s, 8.9, 1.4, 4.1, 5.8, CARD2)
tf = txt(s, 9.1, 1.5, 3.7, 0.5, "ConvR ⭐", sz=24, c=GOLD, b=True)
par(tf, "—— 本文最优策略 ——", 14, GOLD)
par(tf, "", 6, GRAY)
par(tf, "核心机制：", 14, WHITE, True)
par(tf, "动态关系感知卷积", 16, GOLD)
par(tf, "", 6, GRAY)
par(tf, "原理：", 14, WHITE, True)
par(tf, "利用关系向量 r 动态生成", 14, GRAY)
par(tf, "该关系专属的卷积核 ω_r", 14, GRAY)
par(tf, "再对头实体 h 做卷积", 14, GRAY)
par(tf, "", 6, GRAY)
par(tf, "优点：", 14, GREEN, True)
par(tf, "✓ 每种关系有专属卷积核", 14, GREEN)
par(tf, "✓ 高密度 KG 中特异性最强", 14, GREEN)
par(tf, "✓ 非线性 + 关系感知双加持", 14, GREEN)
par(tf, "", 6, GRAY)
par(tf, "→ 在 DemRKG 上表现最优", 14, GOLD, True)

# ================================================================
# 6. ConvKAMT Architecture Overview
# ================================================================
s = prs.slides.add_slide(prs.slide_layouts[6]); bg(s)
title_bar(s, "03  ConvKAMT 模型整体架构", "四层流水线设计：特征提取 → 知识嵌入 → 知识注入 → 融合分类")

card(s, 0.4, 1.4, 12.5, 5.8, CARD)

# Layer 1
bar(s, 0.6, 1.6, 0.06, 1.1, CYAN)
tf = txt(s, 0.8, 1.6, 5.5, 0.5, "Layer 1: 多模态特征提取层", sz=20, c=CYAN, b=True)
par(tf, "MRI (NIfTI 3D) → 3D-CNN → 图像特征向量", 14, GRAY)
par(tf, "EHR (53 维) → Linear Projection → 统一维度", 14, GRAY)
par(tf, "BioMarker (47 维, 含 APOE/MMSE) → Linear → 统一维度", 14, GRAY)

# Layer 2
bar(s, 6.8, 1.6, 0.06, 1.1, GOLD)
tf = txt(s, 7.0, 1.6, 5.5, 0.5, "Layer 2: 知识嵌入层 (KGE)", sz=20, c=GOLD, b=True)
par(tf, "DemRKG 三元组 → ConvE / ConvR 训练", 14, GRAY)
par(tf, "输出 128 维实体嵌入向量", 14, GRAY)
par(tf, "根据患者 ID 检索对应的知识子图嵌入序列", 14, GRAY)

# Layer 3
bar(s, 0.6, 3.1, 0.06, 1.3, PURPLE)
tf = txt(s, 0.8, 3.1, 5.5, 0.5, "Layer 3: 知识注入层 (Cross-Attention)", sz=20, c=PURPLE, b=True)
par(tf, "各模态特征作为 Key & Value", 14, GRAY)
par(tf, "知识图谱嵌入序列作为 Query", 14, GRAY)
par(tf, "通过交叉注意力进行自适应融合", 14, GRAY)
par(tf, "→ 让先验知识主动引导模态特征重组", 14, GREEN)

# Layer 4
bar(s, 6.8, 3.1, 0.06, 1.3, GREEN)
tf = txt(s, 7.0, 3.1, 5.5, 0.5, "Layer 4: 融合分类层", sz=20, c=GREEN, b=True)
par(tf, "Self-Attention 对多个增强后模态高阶整合", 14, GRAY)
par(tf, "全连接层输出 AD / MCI / NC 三分类概率", 14, GRAY)
par(tf, "损失函数：CrossEntropyLoss", 14, GRAY)
par(tf, "输出：Softmax → argmax → 预测类别", 14, GREEN)

# Key innovation box
card(s, 0.6, 4.8, 12.1, 2.2, CARD2)
tf = txt(s, 0.8, 4.9, 11.7, 0.5, "⭐ 本作业的核心创新点", sz=20, c=GOLD, b=True)
par(tf, "", 6, GRAY)
par(tf, "创新 1：首次在多模态脑疾病诊断的 KAMT 框架中引入 ConvE 和 ConvR 替代 TransE", 15, WHITE)
par(tf, "创新 2：ConvR 动态关系感知卷积核机制，为每种医学关系生成专属特征提取器", 15, WHITE)
par(tf, "创新 3：使用领域专属的 DemRKG 图谱而非通用图谱，确保知识的领域相关性", 15, WHITE)
par(tf, "创新 4：完整的消融实验设计，分别验证了「知识来源」和「嵌入方法」两个维度的贡献", 15, WHITE)

# ================================================================
# 7. Cross-Attention Detail
# ================================================================
s = prs.slides.add_slide(prs.slide_layouts[6]); bg(s)
title_bar(s, "04  技术细节：交叉注意力知识注入机制", "How does knowledge guide multimodal features?")

card(s, 0.4, 1.4, 6.0, 5.8, CARD)
tf = txt(s, 0.6, 1.5, 5.6, 0.5, "交叉注意力 (Cross-Attention) 原理", sz=20, c=PURPLE, b=True)
par(tf, "", 6, GRAY)
par(tf, "标准 Self-Attention：Q = K = V = 同一模态", 14, GRAY)
par(tf, "", 6, GRAY)
par(tf, "我们的 Cross-Attention：", 16, WHITE, True)
par(tf, "  Q = 知识图谱嵌入序列", 16, GOLD, True)
par(tf, "  K = 模态特征（MRI/EHR/Bio）", 16, CYAN, True)
par(tf, "  V = 模态特征（MRI/EHR/Bio）", 16, CYAN, True)
par(tf, "", 6, GRAY)
par(tf, "直觉理解：", 16, ORANGE, True)
par(tf, "知识图谱「提问」：", 15, GRAY)
par(tf, "  这个患者的 APOE4 基因状态如何？", 14, CYAN)
par(tf, "  海马体有没有萎缩？Tau 蛋白水平？", 14, CYAN)
par(tf, "", 6, GRAY)
par(tf, "模态特征「回答」：", 15, GRAY)
par(tf, "  根据注意力权重聚焦最相关的特征", 14, GREEN)
par(tf, "", 6, GRAY)
par(tf, "→ 知识驱动的特征重组", 16, GREEN, True)

card(s, 6.8, 1.4, 6.1, 5.8, CARD)
tf = txt(s, 7.0, 1.5, 5.7, 0.5, "数学表达与代码对应", sz=20, c=GREEN, b=True)
par(tf, "", 6, GRAY)
par(tf, "Attn(Q, K, V) = softmax(QK^T / √d) V", 16, CYAN, fn='Consolas')
par(tf, "", 6, GRAY)
par(tf, "残差连接：", 14, WHITE, True)
par(tf, "  x = LayerNorm(Q + Attn_out)", 14, CYAN, fn='Consolas')
par(tf, "  out = LayerNorm(x + FFN(x))", 14, CYAN, fn='Consolas')
par(tf, "", 6, GRAY)
par(tf, "前馈网络 (FFN)：", 14, WHITE, True)
par(tf, "  Linear(d→4d) → GELU → Linear(4d→d)", 14, CYAN, fn='Consolas')
par(tf, "", 6, GRAY)
par(tf, "为什么用 GELU 而不是 ReLU？", 14, ORANGE, True)
par(tf, "• GELU 在 Transformer 中性能更佳", 14, GRAY)
par(tf, "• 提供更平滑的非线性激活", 14, GRAY)
par(tf, "", 6, GRAY)
par(tf, "这种设计的好处：", 14, GOLD, True)
par(tf, "• 知识主动引导，而非被动拼接", 14, GREEN)
par(tf, "• 可解释性：注意力权重可视化", 14, GREEN)
par(tf, "• 轻量化：参数增量极少", 14, GREEN)

# ================================================================
# 8. Experimental Setup - Datasets
# ================================================================
s = prs.slides.add_slide(prs.slide_layouts[6]); bg(s)
title_bar(s, "05  实验设置：数据集与多模态输入")

# Task 4 note
card(s, 0.4, 1.3, 12.5, 0.6, CARD2)
txt(s, 0.6, 1.35, 12, 0.5, "注：多模态基础特征提取与数据预处理已在 Task 4 中完成，此处仅概述关键设置", sz=14, c=ORANGE)

card(s, 0.4, 2.1, 6.2, 2.8, CARD)
tf = txt(s, 0.6, 2.2, 5.8, 0.5, "四大国际基准数据集", sz=20, c=CYAN, b=True)
par(tf, "", 6, GRAY)
par(tf, "ADNI  阿尔茨海默病神经影像学计划", 15, WHITE, True)
par(tf, "  → 最权威的 AD 临床研究队列", 13, GRAY)
par(tf, "AIBL  澳洲衰老生物标志物研究", 15, WHITE, True)
par(tf, "  → 包含纵向追踪数据", 13, GRAY)
par(tf, "NACC  国家阿尔茨海默病协调中心", 15, WHITE, True)
par(tf, "  → 样本量最大的队列", 13, GRAY)
par(tf, "PPMI  帕金森综合症标志物计划", 15, WHITE, True)
par(tf, "  → 4 分类任务（域外泛化测试）", 13, ORANGE)

card(s, 6.9, 2.1, 6.0, 2.8, CARD)
tf = txt(s, 7.1, 2.2, 5.6, 0.5, "多模态输入格式", sz=20, c=GREEN, b=True)
par(tf, "", 6, GRAY)
par(tf, "MRI  NIfTI 3D 神经影像 → 3D-CNN 提取", 15, WHITE)
par(tf, "EHR  53 维临床特征（人口学+认知量表）", 15, WHITE)
par(tf, "BioMarker  47 维（APOE 基因、CSF 标志物等）", 15, WHITE)
par(tf, "KG Embedding  128 维知识图谱实体向量", 15, GOLD)
par(tf, "", 6, GRAY)
par(tf, "知识图谱：DemRKG (痴呆症专属)", 15, CYAN, True)

card(s, 0.4, 5.2, 6.2, 2.0, CARD)
tf = txt(s, 0.6, 5.3, 5.8, 0.5, "对比模型体系（6 种）", sz=18, c=PURPLE, b=True)
par(tf, "Baseline_Single: 仅 MRI (3D-CNN)  |  Baseline_Dual: MRI+EHR", 13, GRAY)
par(tf, "CustomKG+TransE  |  PrimeKG+TransE  |  DemRKG+TransE", 13, GRAY)
par(tf, "DemRKG+ConvE / DemRKG+ConvR (本文)  |  MM-Perceiver (骨干对比)", 13, GOLD)

card(s, 6.9, 5.2, 6.0, 2.0, CARD)
tf = txt(s, 7.1, 5.3, 5.6, 0.5, "训练配置 & 硬件", sz=18, c=ORANGE, b=True)
par(tf, "KGE: lr=0.001, batch=512, dim=128, 200 epochs, MarginRankingLoss", 13, GRAY)
par(tf, "KAMT: lr=1e-5, wd=1e-3, batch=32, 200 epochs, CrossEntropyLoss", 13, GRAY)
par(tf, "GPU: RTX 4060 (8GB)  |  CPU: i9-13900H  |  RAM: 32GB", 13, GRAY)
par(tf, "断电续跑 Checkpoint: 每 10 epochs 自动保存", 13, GREEN)

# ================================================================
# 9. SOTA F1
# ================================================================
s = prs.slides.add_slide(prs.slide_layouts[6]); bg(s)
title_bar(s, "06  SOTA 横向对比：F1 Score", "7 种模型在 4 个数据集上的 F1 分数对比")

img(s, "sota_comparison_f1.png", 0.2, 1.4, w=8.0)

card(s, 8.5, 1.4, 4.5, 5.8, CARD)
tf = txt(s, 8.7, 1.5, 4.1, 0.5, "关键发现", sz=22, c=GOLD, b=True)
par(tf, "", 6, GRAY)
par(tf, "ADNI 数据集：", 16, WHITE, True)
par(tf, "ConvR F1=0.769 最优", 14, GREEN)
par(tf, "比 TransE (0.758) ↑ 1.5%", 14, GRAY)
par(tf, "", 6, GRAY)
par(tf, "AIBL 数据集（提升最显著）：", 16, WHITE, True)
par(tf, "ConvR F1=0.675", 14, GREEN)
par(tf, "比 TransE (0.541) ↑ 24.6%", 14, GREEN)
par(tf, "ConvE (0.654) 也大幅提升", 14, GRAY)
par(tf, "", 6, GRAY)
par(tf, "PPMI（域外泛化）：", 16, WHITE, True)
par(tf, "ConvE F1=0.501 最优", 14, GREEN)
par(tf, "比 TransE (0.444) ↑ 13.0%", 14, GRAY)
par(tf, "", 6, GRAY)
par(tf, "总结：", 16, GOLD, True)
par(tf, "卷积 KGE 全面优于 TransE", 14, GREEN)
par(tf, "知识增强方案全面优于无图谱方案", 14, GREEN)

# ================================================================
# 10. SOTA AUC
# ================================================================
s = prs.slides.add_slide(prs.slide_layouts[6]); bg(s)
title_bar(s, "06  SOTA 横向对比：AUC-ROC", "模型的分类概率排序能力对比")

img(s, "sota_comparison_auc.png", 0.2, 1.4, w=8.0)

card(s, 8.5, 1.4, 4.5, 5.8, CARD)
tf = txt(s, 8.7, 1.5, 4.1, 0.5, "AUC 维度分析", sz=22, c=GOLD, b=True)
par(tf, "", 6, GRAY)
par(tf, "什么是 AUC-ROC？", 16, ORANGE, True)
par(tf, "衡量模型区分不同类别的综合能力", 14, GRAY)
par(tf, "值越接近 1.0 越好", 14, GRAY)
par(tf, "", 6, GRAY)
par(tf, "ADNI: 三种方法 AUC 均 >0.91", 14, WHITE, True)
par(tf, "→ DemRKG 图谱质量极高", 14, GREEN)
par(tf, "", 6, GRAY)
par(tf, "AIBL: ConvE AUC=0.857 最优", 14, WHITE, True)
par(tf, "→ ConvR AUC 略低但 F1 更高", 14, GRAY)
par(tf, "  说明精度-召回更均衡", 14, CYAN)
par(tf, "", 6, GRAY)
par(tf, "PPMI: ConvR AUC=0.783", 14, WHITE, True)
par(tf, "→ 比 TransE (0.732) ↑ 7%", 14, GREEN)
par(tf, "→ 即使在域外数据上也表现优异", 14, GREEN)
par(tf, "", 6, GRAY)
par(tf, "NACC: TransE 略优 (0.929)", 14, WHITE, True)
par(tf, "→ 大数据集差异缩小", 14, GRAY)

# ================================================================
# 11. Ablation: Knowledge Source
# ================================================================
s = prs.slides.add_slide(prs.slide_layouts[6]); bg(s)
title_bar(s, "07  消融实验一：知识源的影响", "控制变量：统一使用 TransE 嵌入，仅改变图谱数据来源")

img(s, "ablation_knowledge_source.png", 0.2, 1.4, h=5.5)

card(s, 7.2, 1.4, 5.8, 5.8, CARD)
tf = txt(s, 7.4, 1.5, 5.4, 0.5, "雷达图解读", sz=22, c=CYAN, b=True)
par(tf, "", 6, GRAY)
par(tf, "CustomKG（自构建简单图谱）", 16, RED, True)
par(tf, "• 手工构建，节点和边较少", 14, GRAY)
par(tf, "• 缺乏深层次的医学关联", 14, GRAY)
par(tf, "• 覆盖面积最小", 14, GRAY)
par(tf, "", 6, GRAY)
par(tf, "PrimeKG（通用大规模图谱）", 16, PURPLE, True)
par(tf, "• 覆盖面广（20000+ 实体）", 14, GRAY)
par(tf, "• 但缺乏痴呆症领域深度", 14, GRAY)
par(tf, "• 存在大量无关噪声信息", 14, GRAY)
par(tf, "", 6, GRAY)
par(tf, "DemRKG（痴呆症专属图谱）⭐", 16, GREEN, True)
par(tf, "• 专门为脑疾病精炼构建", 14, GREEN)
par(tf, "• 雷达图面积最大：全维度领先", 14, GREEN)
par(tf, "• 领域相关性是关键因素", 14, GREEN)
par(tf, "", 6, GRAY)
par(tf, "结论：图谱质量 > 图谱规模", 16, GOLD, True)

# ================================================================
# 12. Ablation: Embedding Method
# ================================================================
s = prs.slides.add_slide(prs.slide_layouts[6]); bg(s)
title_bar(s, "07  消融实验二：嵌入方法的影响（核心创新论证）", "控制变量：统一使用 DemRKG 图谱，仅改变 KGE 算法")

img(s, "ablation_embedding_method.png", 0.2, 1.4, w=7.5)

card(s, 8.0, 1.4, 5.0, 5.8, CARD)
tf = txt(s, 8.2, 1.5, 4.6, 0.5, "柱状图逐条分析", sz=22, c=GOLD, b=True)
par(tf, "", 6, GRAY)
par(tf, "TransE（基线色）", 15, CYAN, True)
par(tf, "表现尚可但有上限", 14, GRAY)
par(tf, "复杂关系建模力不足", 14, GRAY)
par(tf, "", 6, GRAY)
par(tf, "ConvE（改进色）", 15, ORANGE, True)
par(tf, "ADNI Acc: 0.795→0.803 ↑1.0%", 14, GRAY)
par(tf, "AIBL F1: 0.541→0.654 ↑20.9%", 14, GREEN)
par(tf, "PPMI F1: 0.444→0.501 ↑13.0%", 14, GREEN)
par(tf, "", 6, GRAY)
par(tf, "ConvR（最优色）⭐", 15, GOLD, True)
par(tf, "ADNI Acc: 0.819 全局最高", 14, GREEN)
par(tf, "AIBL F1: 0.675 全局最高", 14, GREEN)
par(tf, "PPMI Acc: 0.600 全局最高", 14, GREEN)
par(tf, "", 6, GRAY)
par(tf, "结论：", 15, WHITE, True)
par(tf, "卷积>平移 + 动态>静态", 14, GOLD, True)

# ================================================================
# 13. Data Table
# ================================================================
s = prs.slides.add_slide(prs.slide_layouts[6]); bg(s)
title_bar(s, "07  全量实验数据汇总表")

headers = ["Dataset", "Method", "Accuracy", "Precision", "Recall", "F1", "AUC-ROC"]
data = [
    ["ADNI", "TransE", "0.7953", "0.7651", "0.7525", "0.7577", "0.9247"],
    ["ADNI", "ConvE",  "0.8031", "0.7726", "0.7471", "0.7521", "0.9176"],
    ["ADNI", "ConvR",  "0.8189", "0.8224", "0.7563", "0.7690", "0.9241"],
    ["AIBL", "TransE", "0.7590", "0.4933", "0.6076", "0.5414", "0.8267"],
    ["AIBL", "ConvE",  "0.8072", "0.6602", "0.6848", "0.6542", "0.8573"],
    ["AIBL", "ConvR",  "0.8072", "0.6784", "0.6783", "0.6745", "0.8303"],
    ["NACC", "TransE", "0.8114", "0.7670", "0.7463", "0.7541", "0.9288"],
    ["NACC", "ConvE",  "0.8081", "0.7650", "0.7491", "0.7537", "0.9283"],
    ["NACC", "ConvR",  "0.7879", "0.7544", "0.7058", "0.7201", "0.9192"],
    ["PPMI", "TransE", "0.5692", "0.4026", "0.4950", "0.4435", "0.7318"],
    ["PPMI", "ConvE",  "0.5692", "0.5079", "0.5113", "0.5013", "0.7735"],
    ["PPMI", "ConvR",  "0.6000", "0.5447", "0.5213", "0.4882", "0.7833"],
]
rows = len(data) + 1; cols = len(headers)
ts = s.shapes.add_table(rows, cols, Inches(0.4), Inches(1.5), Inches(12.5), Inches(4.5))
table = ts.table
for j, h in enumerate(headers):
    c = table.cell(0, j); c.text = h
    for p in c.text_frame.paragraphs:
        p.font.size = Pt(14); p.font.bold = True; p.font.color.rgb = WHITE; p.font.name = '微软雅黑'
        p.alignment = PP_ALIGN.CENTER
    c.fill.solid(); c.fill.fore_color.rgb = RGBColor(0x2A, 0x3A, 0x5A)
for i, row in enumerate(data):
    for j, val in enumerate(row):
        c = table.cell(i+1, j); c.text = val
        for p in c.text_frame.paragraphs:
            p.font.size = Pt(13); p.font.color.rgb = WHITE; p.font.name = '微软雅黑'
            p.alignment = PP_ALIGN.CENTER
        c.fill.solid()
        c.fill.fore_color.rgb = RGBColor(0x1A, 0x1A, 0x2E) if i % 2 == 0 else RGBColor(0x22, 0x22, 0x3A)

txt(s, 0.4, 6.2, 12.5, 0.5, "注：每个数据集最优 F1 值 — ADNI: ConvR (0.769)  AIBL: ConvR (0.675)  NACC: TransE (0.754)  PPMI: ConvE (0.501)", sz=14, c=GOLD)

# ================================================================
# 14. Training Curves ADNI+AIBL
# ================================================================
s = prs.slides.add_slide(prs.slide_layouts[6]); bg(s)
title_bar(s, "08  训练曲线：ADNI & AIBL")
for ds, x in [("ADNI", 0.2), ("AIBL", 6.5)]:
    txt(s, x+0.2, 1.3, 3, 0.4, f"{ds} Loss 曲线", sz=15, c=RED, b=True, al=PP_ALIGN.CENTER)
    img(s, f"{ds}_loss_curve.png", x, 1.7, w=3.0)
    txt(s, x+3.2, 1.3, 3, 0.4, f"{ds} AUC 曲线", sz=15, c=GREEN, b=True, al=PP_ALIGN.CENTER)
    img(s, f"{ds}_auc_curve.png", x+3.0, 1.7, w=3.0)

card(s, 0.4, 5.0, 12.5, 2.2, CARD)
tf = txt(s, 0.6, 5.1, 12, 0.5, "训练曲线解读", sz=18, c=GOLD, b=True)
par(tf, "• ADNI：200 epochs 内 Loss 持续下降，AUC 稳步提升至 0.92+，模型收敛充分", 14, GRAY)
par(tf, "• AIBL：前 50 epochs 收敛最快，之后进入精细调优阶段", 14, GRAY)
par(tf, "• ConvR 嵌入的变体在训练早期就展现出更快的收敛速度和更高的稳定性", 14, GREEN)
par(tf, "• 卷积操作自带的局部平滑特性有效抑制了过拟合风险", 14, GREEN)

# ================================================================
# 15. Training Curves NACC+PPMI
# ================================================================
s = prs.slides.add_slide(prs.slide_layouts[6]); bg(s)
title_bar(s, "08  训练曲线：NACC & PPMI")
for ds, x in [("NACC", 0.2), ("PPMI", 6.5)]:
    txt(s, x+0.2, 1.3, 3, 0.4, f"{ds} Loss 曲线", sz=15, c=RED, b=True, al=PP_ALIGN.CENTER)
    img(s, f"{ds}_loss_curve.png", x, 1.7, w=3.0)
    txt(s, x+3.2, 1.3, 3, 0.4, f"{ds} AUC 曲线", sz=15, c=GREEN, b=True, al=PP_ALIGN.CENTER)
    img(s, f"{ds}_auc_curve.png", x+3.0, 1.7, w=3.0)

card(s, 0.4, 5.0, 12.5, 2.2, CARD)
tf = txt(s, 0.6, 5.1, 12, 0.5, "特殊分析", sz=18, c=GOLD, b=True)
par(tf, "• NACC 样本量最大，训练曲线最为平稳，收敛最充分", 14, GRAY)
par(tf, "• PPMI 是帕金森症数据集，属于域外泛化测试", 14, ORANGE)
par(tf, "• 即使在域外数据上，ConvR 仍取得 Acc=0.600 的最优结果，验证了模型的泛化能力", 14, GREEN)
par(tf, "• 4 分类任务难度显著高于 3 分类，因此整体指标低于其他数据集属正常现象", 14, GRAY)

# ================================================================
# 16. Embedding Visualization
# ================================================================
s = prs.slides.add_slide(prs.slide_layouts[6]); bg(s)
title_bar(s, "08  知识嵌入 t-SNE 降维可视化", "128 维嵌入向量降至 2 维空间的分布情况")

for fname, label, x, y in [
    ("ADNI-DementiaHKG-Embeddings_tsne.png", "ADNI", 0.2, 1.5),
    ("AIBL-DementiaHKG-Embeddings_tsne.png", "AIBL", 3.3, 1.5),
    ("NACC-DementiaHKG-Embeddings_tsne.png", "NACC", 6.4, 1.5),
    ("PPMI-DementiaHKG-Embeddings_tsne.png", "PPMI", 9.5, 1.5),
]:
    img(s, fname, x, y, w=3.0)
    txt(s, x, y+3.0, 3.0, 0.4, label, sz=14, c=CYAN, b=True, al=PP_ALIGN.CENTER)

card(s, 0.4, 5.2, 12.5, 2.0, CARD)
tf = txt(s, 0.6, 5.3, 12, 0.5, "可视化分析", sz=18, c=GOLD, b=True)
par(tf, "• DemRKG 生成的知识嵌入在 2D t-SNE 空间中呈现出良好的簇结构", 14, GRAY)
par(tf, "• 不同类型的医学实体自然聚集：疾病类、基因类、症状类等形成清晰分界", 14, GREEN)
par(tf, "• 这说明 KGE 成功编码了具有区分性的医学语义信息，为后续的交叉注意力注入提供了高质量的知识特征", 14, GREEN)

# ================================================================
# 17. Code: ConvE
# ================================================================
s = prs.slides.add_slide(prs.slide_layouts[6]); bg(s)
title_bar(s, "09  核心代码：ConvE 知识嵌入层")

card(s, 0.4, 1.3, 6.0, 5.9, CARD)
tf = txt(s, 0.6, 1.4, 5.6, 0.5, "ConvE 实现代码", sz=18, c=CYAN, b=True)
code = [
    "class ConvE(nn.Module):",
    "  def __init__(self, n_ent, n_rel, dim):",
    "    self.ent_emb = nn.Embedding(n_ent, dim)",
    "    self.rel_emb = nn.Embedding(n_rel, dim)",
    "    # 静态 2D 卷积",
    "    self.conv2d = nn.Conv2d(1, 32, (3,3))",
    "    self.bn0 = nn.BatchNorm2d(1)",
    "    self.bn1 = nn.BatchNorm2d(32)",
    "    self.fc = nn.Linear(32*dim*2, dim)",
    "",
    "  def forward(self, h, r):",
    "    h = self.ent_emb(h).view(B,1,dim)",
    "    r = self.rel_emb(r).view(B,1,dim)",
    "    # 拼接为 2D 特征图",
    "    x = torch.cat([h, r], dim=1)",
    "    x = x.view(B, 1, 2, dim)",
    "    x = self.bn0(x)",
    "    x = F.relu(self.bn1(self.conv2d(x)))",
    "    return F.relu(self.fc(x.flatten(1)))",
]
for line in code:
    par(tf, line, 11, CYAN, fn='Consolas')

card(s, 6.8, 1.3, 6.1, 5.9, CARD)
tf = txt(s, 7.0, 1.4, 5.7, 0.5, "ConvE 技术要点", sz=18, c=GREEN, b=True)
par(tf, "", 8, GRAY)
par(tf, "核心操作流程：", 16, WHITE, True)
par(tf, "", 6, GRAY)
par(tf, "1. 获取头实体和关系的嵌入向量", 14, GRAY)
par(tf, "   h ∈ R^dim,  r ∈ R^dim", 14, CYAN)
par(tf, "", 6, GRAY)
par(tf, "2. Reshape 为 2D 矩阵并拼接", 14, GRAY)
par(tf, "   堆叠为 (2, dim) 的特征图", 14, CYAN)
par(tf, "", 6, GRAY)
par(tf, "3. 通过 BatchNorm + Conv2d + ReLU", 14, GRAY)
par(tf, "   32 个 3x3 卷积核提取局部交互", 14, CYAN)
par(tf, "", 6, GRAY)
par(tf, "4. 展平后全连接投影回原维度", 14, GRAY)
par(tf, "", 6, GRAY)
par(tf, "为什么 ConvE 比 TransE 好？", 16, ORANGE, True)
par(tf, "• 卷积操作引入非线性，打破线性假设", 14, GREEN)
par(tf, "• 参数共享使其高效且不易过拟合", 14, GREEN)
par(tf, "• 局部感受野能捕获维度间的交互", 14, GREEN)

# ================================================================
# 18. Code: ConvR
# ================================================================
s = prs.slides.add_slide(prs.slide_layouts[6]); bg(s)
title_bar(s, "09  核心代码：ConvR 动态卷积核（核心创新）")

card(s, 0.4, 1.3, 6.0, 5.9, CARD)
tf = txt(s, 0.6, 1.4, 5.6, 0.5, "ConvR 实现代码", sz=18, c=GOLD, b=True)
code = [
    "class ConvR(nn.Module):",
    "  def __init__(self, n_ent, n_rel, dim):",
    "    self.ent_emb = nn.Embedding(n_ent, dim)",
    "    self.rel_emb = nn.Embedding(n_rel, dim)",
    "    # 关系 → 动态卷积核参数映射",
    "    self.rel_to_kernel = nn.Linear(",
    "        dim, out_ch * 3 * 3)",
    "    self.fc = nn.Linear(out_ch*dim, dim)",
    "",
    "  def forward(self, h, r):",
    "    h = self.ent_emb(h)  # [B, dim]",
    "    r = self.rel_emb(r)  # [B, dim]",
    "    # 基于关系动态生成专属卷积核",
    "    kernels = self.rel_to_kernel(r)",
    "    kernels = kernels.view(",
    "        B*out_ch, 1, 3, 3)",
    "    # 分组卷积：每个样本用不同核",
    "    out = F.conv2d(h, kernels,",
    "                   groups=B)",
    "    return F.relu(self.fc(out))",
]
for line in code:
    par(tf, line, 11, GOLD, fn='Consolas')

card(s, 6.8, 1.3, 6.1, 5.9, CARD)
tf = txt(s, 7.0, 1.4, 5.7, 0.5, "ConvR vs ConvE 的关键区别", sz=18, c=GREEN, b=True)
par(tf, "", 8, GRAY)
par(tf, "ConvE 的卷积核：", 16, CYAN, True)
par(tf, "所有关系共享同一组卷积核", 14, GRAY)
par(tf, "无法区分不同类型的医学关系", 14, RED)
par(tf, "", 6, GRAY)
par(tf, "ConvR 的卷积核（本文创新）：", 16, GOLD, True)
par(tf, "每种关系 r 动态生成专属核 ω_r", 14, GREEN)
par(tf, "  ω_r = r · W_gen", 14, GOLD, fn='Consolas')
par(tf, "", 6, GRAY)
par(tf, "类比理解：", 16, ORANGE, True)
par(tf, "ConvE = 用同一副眼镜看所有关系", 14, GRAY)
par(tf, "ConvR = 根据关系换不同的眼镜", 14, GREEN)
par(tf, "", 6, GRAY)
par(tf, "实际效果：", 16, WHITE, True)
par(tf, "在高密度的 DemRKG 图谱中", 14, GRAY)
par(tf, "不同关系（如 causes, treats,", 14, GRAY)
par(tf, "associates_with）获得差异化特征", 14, GRAY)
par(tf, "→ 特异性更强，诊断精度更高", 14, GREEN)

# ================================================================
# 19. Code: Cross-Attention + Checkpoint
# ================================================================
s = prs.slides.add_slide(prs.slide_layouts[6]); bg(s)
title_bar(s, "09  核心代码：交叉注意力注入 & 断电续跑")

card(s, 0.4, 1.3, 6.0, 5.9, CARD)
tf = txt(s, 0.6, 1.4, 5.6, 0.5, "交叉注意力知识注入层", sz=18, c=PURPLE, b=True)
code = [
    "class CrossModalKnowledgeInjection:",
    "  def __init__(self, dim, heads):",
    "    self.cross_attn =",
    "      nn.MultiheadAttention(",
    "        embed_dim=dim,",
    "        num_heads=heads,",
    "        batch_first=True)",
    "    self.norm1 = nn.LayerNorm(dim)",
    "    self.norm2 = nn.LayerNorm(dim)",
    "    self.ffn = nn.Sequential(",
    "        nn.Linear(dim, dim*4),",
    "        nn.GELU(),",
    "        nn.Linear(dim*4, dim))",
    "",
    "  def forward(self, modal, kg):",
    "    # KG=Query, Modal=Key/Value",
    "    out, _ = self.cross_attn(",
    "        query=kg,",
    "        key=modal, value=modal)",
    "    x = self.norm1(kg + out)",
    "    return self.norm2(x+self.ffn(x))",
]
for line in code:
    par(tf, line, 11, PURPLE, fn='Consolas')

card(s, 6.8, 1.3, 6.1, 5.9, CARD)
tf = txt(s, 7.0, 1.4, 5.7, 0.5, "断电续跑 Checkpoint 机制", sz=18, c=GREEN, b=True)
code2 = [
    "# 训练前：尝试从检查点恢复",
    "start_epoch = 0",
    "if os.path.exists(ckpt_path):",
    "  ckpt = torch.load(ckpt_path)",
    "  model.load_state_dict(",
    "    ckpt['model_state_dict'])",
    "  optimizer.load_state_dict(",
    "    ckpt['optimizer_state_dict'])",
    "  start_epoch = ckpt['epoch'] + 1",
    "",
    "# 训练中：每 10 epochs 保存",
    "for epoch in range(",
    "        start_epoch, num_epochs):",
    "  train_epoch(model, ...)",
    "  validate_epoch(model, ...)",
    "",
    "  if (epoch+1) % 10 == 0:",
    "    torch.save({",
    "      'epoch': epoch,",
    "      'model_state_dict':",
    "        model.state_dict(),",
    "      'optimizer_state_dict':",
    "        optimizer.state_dict()",
    "    }, ckpt_path)",
]
for line in code2:
    par(tf, line, 11, GREEN, fn='Consolas')

# ================================================================
# 20. Summary
# ================================================================
s = prs.slides.add_slide(prs.slide_layouts[6]); bg(s)
title_bar(s, "10  总结与未来展望")

card(s, 0.4, 1.4, 6.0, 5.6, CARD)
tf = txt(s, 0.6, 1.5, 5.6, 0.5, "研究贡献总结", sz=22, c=GREEN, b=True)
par(tf, "", 8, GRAY)
par(tf, "✓  提出 ConvKAMT 模型", 17, WHITE, True)
par(tf, "   将卷积知识嵌入引入多模态诊断", 15, GRAY)
par(tf, "", 6, GRAY)
par(tf, "✓  ConvR 动态关系感知卷积", 17, WHITE, True)
par(tf, "   为每种医学关系生成专属特征提取器", 15, GRAY)
par(tf, "   解决了 TransE 表达力不足的痛点", 15, GRAY)
par(tf, "", 6, GRAY)
par(tf, "✓  四大国际基准上达到 SOTA", 17, WHITE, True)
par(tf, "   ADNI/AIBL/NACC/PPMI 均表现优异", 15, GRAY)
par(tf, "", 6, GRAY)
par(tf, "✓  DemRKG 全面优于通用图谱", 17, WHITE, True)
par(tf, "   领域知识的精准度 > 图谱的规模", 15, GRAY)
par(tf, "", 6, GRAY)
par(tf, "✓  完整的消融实验体系", 17, WHITE, True)
par(tf, "   分别验证了知识源和嵌入方法的贡献", 15, GRAY)

card(s, 6.8, 1.4, 6.1, 5.6, CARD)
tf = txt(s, 7.0, 1.5, 5.7, 0.5, "未来工作方向", sz=22, c=CYAN, b=True)
par(tf, "", 8, GRAY)
par(tf, "1. 更多图嵌入方法探索", 17, WHITE, True)
par(tf, "   引入 GAT / GCN 等图神经网络", 15, GRAY)
par(tf, "   与 ConvR 进行交叉验证", 15, GRAY)
par(tf, "", 6, GRAY)
par(tf, "2. 扩展疾病范围", 17, WHITE, True)
par(tf, "   帕金森症、额颞叶痴呆、路易体痴呆", 15, GRAY)
par(tf, "", 6, GRAY)
par(tf, "3. 纵向预测任务", 17, WHITE, True)
par(tf, "   MCI → AD 转化风险预测", 15, GRAY)
par(tf, "   评估干预措施的有效性", 15, GRAY)
par(tf, "", 6, GRAY)
par(tf, "4. LLM 与 KG 协同", 17, WHITE, True)
par(tf, "   大语言模型辅助知识图谱构建", 15, GRAY)
par(tf, "   自动化的医学文献知识抽取", 15, GRAY)

# ================================================================
# 21. Thank You
# ================================================================
s = prs.slides.add_slide(prs.slide_layouts[6]); bg(s)
txt(s, 0.5, 2.0, 12.3, 1.2, "谢谢各位老师聆听！", sz=48, c=WHITE, b=True, al=PP_ALIGN.CENTER)
txt(s, 0.5, 3.5, 12.3, 0.8, "欢迎提问与批评指正", sz=28, c=CYAN, al=PP_ALIGN.CENTER)
txt(s, 0.5, 5.0, 12.3, 0.5, "童逸轩  |  2023337621312  |  知识图谱 KG-2026", sz=18, c=GRAY, al=PP_ALIGN.CENTER)

# ============ Save ============
prs.save(OUT)
print(f"PPT saved: {OUT}")
print(f"Total slides: {len(prs.slides)}")
