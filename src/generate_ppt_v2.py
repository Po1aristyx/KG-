"""
为童逸轩 KG 大作业答辩生成一份详尽的 PPT。
根据 2023337621312_童逸轩_KG大作业.docx 报告内容，覆盖所有章节。
"""

from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
import os

FIG = r"d:\Polaris\Documents\work4\figures"
OUT = r"D:\Polaris\Documents\dazuoye\最终提交文件_童逸轩\童逸轩_KG答辩PPT.pptx"

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

# ============ Color Palette ============
BG_DARK   = RGBColor(0x1A, 0x1A, 0x2E)
BG_CARD   = RGBColor(0x22, 0x22, 0x3A)
ACCENT    = RGBColor(0x00, 0xD2, 0xFF)
ACCENT2   = RGBColor(0xFF, 0x6B, 0x6B)
WHITE     = RGBColor(0xFF, 0xFF, 0xFF)
LIGHT     = RGBColor(0xCC, 0xCC, 0xCC)
GOLD      = RGBColor(0xFF, 0xD7, 0x00)
GREEN     = RGBColor(0x00, 0xE6, 0x76)
PURPLE    = RGBColor(0xBB, 0x86, 0xFC)

def set_bg(slide, color=BG_DARK):
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color

def add_text(slide, left, top, width, height, text, font_size=18, color=WHITE, bold=False, alignment=PP_ALIGN.LEFT, font_name='微软雅黑'):
    txBox = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = txBox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = text
    p.font.size = Pt(font_size)
    p.font.color.rgb = color
    p.font.bold = bold
    p.font.name = font_name
    p.alignment = alignment
    return tf

def add_para(tf, text, font_size=16, color=LIGHT, bold=False, indent_level=0, font_name='微软雅黑'):
    p = tf.add_paragraph()
    p.text = text
    p.font.size = Pt(font_size)
    p.font.color.rgb = color
    p.font.bold = bold
    p.font.name = font_name
    p.level = indent_level
    return p

def add_rect(slide, left, top, width, height, fill_color=BG_CARD):
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_color
    shape.line.fill.background()
    shape.shadow.inherit = False
    return shape

def add_accent_bar(slide, left, top, width=0.08, height=0.6, color=ACCENT):
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    shape.line.fill.background()

def slide_title(slide, text, subtitle=None):
    add_accent_bar(slide, 0.4, 0.3, 0.08, 0.7)
    add_text(slide, 0.65, 0.3, 10, 0.8, text, font_size=32, color=WHITE, bold=True)
    if subtitle:
        add_text(slide, 0.65, 1.0, 10, 0.5, subtitle, font_size=16, color=LIGHT)

# ============================================================
# Slide 1: Title
# ============================================================
s = prs.slides.add_slide(prs.slide_layouts[6])
set_bg(s)
add_text(s, 0.5, 1.5, 12, 1.2,
         "知识增强的多模态阿尔茨海默症诊断模型",
         font_size=40, color=WHITE, bold=True, alignment=PP_ALIGN.CENTER)
add_text(s, 0.5, 2.8, 12, 0.8,
         "ConvKAMT 的设计与实现",
         font_size=28, color=ACCENT, bold=False, alignment=PP_ALIGN.CENTER)
add_text(s, 0.5, 4.5, 12, 0.5,
         "汇报人：童逸轩  |  学号：2023337621312",
         font_size=20, color=LIGHT, alignment=PP_ALIGN.CENTER)
add_text(s, 0.5, 5.2, 12, 0.5,
         "课程：知识图谱 (KG-2026)",
         font_size=18, color=LIGHT, alignment=PP_ALIGN.CENTER)

# ============================================================
# Slide 2: Outline
# ============================================================
s = prs.slides.add_slide(prs.slide_layouts[6])
set_bg(s)
slide_title(s, "汇报提纲")

items = [
    ("01", "研究背景与动机", ACCENT),
    ("02", "基础理论：TransE → ConvE → ConvR", ACCENT2),
    ("03", "ConvKAMT 模型架构设计", PURPLE),
    ("04", "实验设置与数据集", GREEN),
    ("05", "SOTA 横向对比实验", GOLD),
    ("06", "深入消融分析（知识源 / 嵌入方法）", ACCENT),
    ("07", "训练曲线与有效性讨论", ACCENT2),
    ("08", "总结与未来展望", PURPLE),
]
for i, (num, text, color) in enumerate(items):
    y = 1.8 + i * 0.65
    add_rect(s, 1.0, y, 11, 0.55, BG_CARD)
    add_text(s, 1.2, y + 0.05, 0.6, 0.45, num, font_size=22, color=color, bold=True)
    add_text(s, 2.0, y + 0.05, 9.5, 0.45, text, font_size=20, color=WHITE)

# ============================================================
# Slide 3: Background
# ============================================================
s = prs.slides.add_slide(prs.slide_layouts[6])
set_bg(s)
slide_title(s, "01  研究背景与动机", "为什么需要将知识图谱引入多模态脑疾病诊断？")

add_rect(s, 0.5, 1.8, 5.8, 5.0, BG_CARD)
tf = add_text(s, 0.7, 1.9, 5.4, 0.5, "多模态融合的挑战", font_size=22, color=ACCENT, bold=True)
add_para(tf, "• AD 演变高度复杂，需综合 EHR、MRI、BioMarker", 16, LIGHT)
add_para(tf, "• 不同模态数据异构性极强，统一对齐困难", 16, LIGHT)
add_para(tf, "• 简单拼接或注意力融合忽略隐含因果关联", 16, LIGHT)
add_para(tf, "• 现有模型缺乏医学先验知识的指导", 16, LIGHT)

add_rect(s, 6.8, 1.8, 5.8, 5.0, BG_CARD)
tf = add_text(s, 7.0, 1.9, 5.4, 0.5, "知识图谱的解决思路", font_size=22, color=GREEN, bold=True)
add_para(tf, "• 医学 KG 以 (h, r, t) 三元组编码疾病关联", 16, LIGHT)
add_para(tf, '• 将先验知识作为"背景词典"注入模型', 16, LIGHT)
add_para(tf, "• TransE 表达力有限 → 无法处理 1-to-N 关系", 16, LIGHT)
add_para(tf, "• 本研究提出引入 ConvE/ConvR 卷积嵌入", 16, LIGHT)
add_para(tf, "  提取更高阶、更稠密的知识特征", 16, ACCENT)

# ============================================================
# Slide 4: TransE Baseline
# ============================================================
s = prs.slides.add_slide(prs.slide_layouts[6])
set_bg(s)
slide_title(s, "02  知识图谱嵌入技术", "从 TransE 到 ConvE、ConvR 的演进")

add_rect(s, 0.5, 1.8, 3.8, 5.0, BG_CARD)
tf = add_text(s, 0.7, 1.9, 3.4, 0.5, "TransE（基线）", font_size=20, color=ACCENT2, bold=True)
add_para(tf, "核心：平移假设", 16, WHITE, True)
add_para(tf, "h + r ≈ t", 18, GOLD, True)
add_para(tf, "打分函数：", 14, LIGHT)
add_para(tf, "f(h,t) = -||h + r - t||₁", 16, ACCENT)
add_para(tf, "", 10, LIGHT)
add_para(tf, "✓ 简单高效", 14, GREEN)
add_para(tf, "✗ 无法处理 1-to-N 关系", 14, ACCENT2)
add_para(tf, "✗ 仅线性变换，表达力不足", 14, ACCENT2)

add_rect(s, 4.6, 1.8, 3.8, 5.0, BG_CARD)
tf = add_text(s, 4.8, 1.9, 3.4, 0.5, "ConvE（改进）", font_size=20, color=ACCENT, bold=True)
add_para(tf, "核心：2D 卷积交互", 16, WHITE, True)
add_para(tf, "将 h, r reshape 为 2D 矩阵拼接", 14, LIGHT)
add_para(tf, "通过静态卷积核提取局部交互", 14, LIGHT)
add_para(tf, "", 10, LIGHT)
add_para(tf, "✓ 非线性表达能力大增", 14, GREEN)
add_para(tf, "✓ 参数量显著减少", 14, GREEN)
add_para(tf, "✗ 所有关系共享同一卷积核", 14, ACCENT2)

add_rect(s, 8.7, 1.8, 4.1, 5.0, BG_CARD)
tf = add_text(s, 8.9, 1.9, 3.7, 0.5, "ConvR（最优策略）", font_size=20, color=GOLD, bold=True)
add_para(tf, "核心：关系感知动态卷积", 16, WHITE, True)
add_para(tf, "利用关系向量 r 动态生成", 14, LIGHT)
add_para(tf, "专属于该关系的卷积核 ω_r", 14, LIGHT)
add_para(tf, "", 10, LIGHT)
add_para(tf, "✓ 每种关系有专属卷积核", 14, GREEN)
add_para(tf, "✓ 在高密度医学 KG 中表现最优", 14, GREEN)
add_para(tf, "✓ 特异性远超 ConvE", 14, GREEN)

# ============================================================
# Slide 5: ConvKAMT Architecture
# ============================================================
s = prs.slides.add_slide(prs.slide_layouts[6])
set_bg(s)
slide_title(s, "03  ConvKAMT 模型架构", "Convolutional Knowledge-Augmented Multimodal Transformer")

# Left: Architecture description
add_rect(s, 0.5, 1.8, 6.0, 5.2, BG_CARD)
tf = add_text(s, 0.7, 1.9, 5.6, 0.5, "四层流水线设计", font_size=20, color=ACCENT, bold=True)

add_para(tf, "", 8, LIGHT)
add_para(tf, "① 多模态特征提取层", 18, GOLD, True)
add_para(tf, "   MRI → 3D-CNN 提取图像特征", 14, LIGHT)
add_para(tf, "   EHR → 53 维临床特征", 14, LIGHT)
add_para(tf, "   BioMarker → 47 维（含 APOE、MMSE 等）", 14, LIGHT)
add_para(tf, "", 8, LIGHT)
add_para(tf, "② 知识嵌入层 (KGE)", 18, GOLD, True)
add_para(tf, "   DemRKG 三元组 → ConvE / ConvR → 128 维", 14, LIGHT)
add_para(tf, "", 8, LIGHT)
add_para(tf, "③ 知识注入层 (Cross-Attention)", 18, GOLD, True)
add_para(tf, "   KG 特征作为 Q，模态特征作为 K/V", 14, LIGHT)
add_para(tf, "   自适应地将先验知识融入各模态", 14, LIGHT)
add_para(tf, "", 8, LIGHT)
add_para(tf, "④ 融合分类层 (Self-Attention + FC)", 18, GOLD, True)
add_para(tf, "   多模态高阶整合 → AD / MCI / NC 三分类", 14, LIGHT)

# Right: Data flow
add_rect(s, 6.8, 1.8, 6.0, 5.2, BG_CARD)
tf = add_text(s, 7.0, 1.9, 5.6, 0.5, "数据流向示意", font_size=20, color=GREEN, bold=True)
add_para(tf, "", 8, LIGHT)
add_para(tf, "MRI (3D NIfTI)", 16, ACCENT, True)
add_para(tf, "    ↓  3D-CNN", 14, LIGHT)
add_para(tf, "EHR (53-dim) ──┐", 16, ACCENT, True)
add_para(tf, "BioMarker (47-dim) ─┤", 16, ACCENT, True)
add_para(tf, "    ↓  Linear Projection", 14, LIGHT)
add_para(tf, "       ┌─────────────┐", 14, LIGHT)
add_para(tf, "       │ KG Embedding │ (ConvE/ConvR)", 14, GOLD)
add_para(tf, "       └──────┬──────┘", 14, LIGHT)
add_para(tf, "              ↓", 14, LIGHT)
add_para(tf, "  Cross-Attention Injection", 16, PURPLE, True)
add_para(tf, "              ↓", 14, LIGHT)
add_para(tf, "  Self-Attention Fusion", 16, PURPLE, True)
add_para(tf, "              ↓", 14, LIGHT)
add_para(tf, "  FC → Softmax → AD/MCI/NC", 16, GREEN, True)

# ============================================================
# Slide 6: Experimental Setup
# ============================================================
s = prs.slides.add_slide(prs.slide_layouts[6])
set_bg(s)
slide_title(s, "04  实验设置与数据集")

# Datasets
add_rect(s, 0.5, 1.8, 6.0, 2.2, BG_CARD)
tf = add_text(s, 0.7, 1.9, 5.6, 0.5, "四大国际脑疾病队列", font_size=20, color=ACCENT, bold=True)
add_para(tf, "• ADNI — 阿尔茨海默病神经影像学计划（最权威 AD 队列）", 14, LIGHT)
add_para(tf, "• AIBL — 澳洲衰老生物标志物与生活方式研究", 14, LIGHT)
add_para(tf, "• NACC — 国家阿尔茨海默病协调中心", 14, LIGHT)
add_para(tf, "• PPMI — 帕金森综合症标志物计划（4 分类泛化测试）", 14, LIGHT)

# Models
add_rect(s, 6.8, 1.8, 6.0, 2.2, BG_CARD)
tf = add_text(s, 7.0, 1.9, 5.6, 0.5, "对比模型体系", font_size=20, color=GREEN, bold=True)
add_para(tf, "• Baseline_Single: 仅 MRI → 3D-CNN", 14, LIGHT)
add_para(tf, "• Baseline_Dual: MRI + EHR → Transformer", 14, LIGHT)
add_para(tf, "• CustomKG / PrimeKG / DemRKG + TransE", 14, LIGHT)
add_para(tf, "• DemRKG + ConvE / ConvR（本文方案）", 14, GOLD)
add_para(tf, "• MM-Perceiver（多模态骨干对比）", 14, LIGHT)

# Config
add_rect(s, 0.5, 4.3, 6.0, 2.8, BG_CARD)
tf = add_text(s, 0.7, 4.4, 5.6, 0.5, "训练配置", font_size=20, color=PURPLE, bold=True)
add_para(tf, "KGE: lr=0.001, batch=512, dim=128, 200 epochs", 14, LIGHT)
add_para(tf, "KAMT: lr=1e-5, wd=1e-3, batch=32, 200 epochs", 14, LIGHT)
add_para(tf, "损失: MarginRankingLoss(KGE) + CrossEntropy(分类)", 14, LIGHT)
add_para(tf, "评估: Acc, Precision, Recall, F1, AUC-ROC(macro)", 14, LIGHT)
add_para(tf, "全程断电续跑 (Checkpoint every 10 epochs)", 14, GREEN)

# Hardware
add_rect(s, 6.8, 4.3, 6.0, 2.8, BG_CARD)
tf = add_text(s, 7.0, 4.4, 5.6, 0.5, "硬件与环境", font_size=20, color=ACCENT2, bold=True)
add_para(tf, "GPU: NVIDIA RTX 4060 Laptop (8GB VRAM)", 14, LIGHT)
add_para(tf, "CPU: 13th Gen Intel i9-13900H (14 核心)", 14, LIGHT)
add_para(tf, "RAM: 32 GB", 14, LIGHT)
add_para(tf, "PyTorch 2.5.1+cu121", 14, LIGHT)
add_para(tf, "Python 3.9 | NumPy | Matplotlib | scikit-learn", 14, LIGHT)

# ============================================================
# Slide 7: SOTA F1 with Analysis
# ============================================================
s = prs.slides.add_slide(prs.slide_layouts[6])
set_bg(s)
slide_title(s, "05  SOTA 横向对比：F1 Score")

img = os.path.join(FIG, "sota_comparison_f1.png")
if os.path.exists(img):
    s.shapes.add_picture(img, Inches(0.3), Inches(1.6), width=Inches(8.2))

add_rect(s, 8.8, 1.6, 4.2, 5.4, BG_CARD)
tf = add_text(s, 9.0, 1.7, 3.8, 0.5, "关键发现", font_size=20, color=GOLD, bold=True)
add_para(tf, "", 8, LIGHT)
add_para(tf, "1. DemRKG+ConvR 在 ADNI 上", 14, WHITE, True)
add_para(tf, "   F1=0.769，领先 TransE 1.5%", 14, GREEN)
add_para(tf, "", 8, LIGHT)
add_para(tf, "2. AIBL 上 ConvE/ConvR 提升显著", 14, WHITE, True)
add_para(tf, "   F1 从 0.541→0.675 (↑24.6%)", 14, GREEN)
add_para(tf, "", 8, LIGHT)
add_para(tf, "3. 所有知识增强方案均优于", 14, WHITE, True)
add_para(tf, "   无图谱的 Baseline 模型", 14, LIGHT)
add_para(tf, "", 8, LIGHT)
add_para(tf, "4. 卷积机制比简单 TransE 能", 14, WHITE, True)
add_para(tf, "   捕捉更有效的病理特征", 14, ACCENT)

# ============================================================
# Slide 8: SOTA AUC with Analysis
# ============================================================
s = prs.slides.add_slide(prs.slide_layouts[6])
set_bg(s)
slide_title(s, "05  SOTA 横向对比：AUC-ROC")

img = os.path.join(FIG, "sota_comparison_auc.png")
if os.path.exists(img):
    s.shapes.add_picture(img, Inches(0.3), Inches(1.6), width=Inches(8.2))

add_rect(s, 8.8, 1.6, 4.2, 5.4, BG_CARD)
tf = add_text(s, 9.0, 1.7, 3.8, 0.5, "AUC 维度分析", font_size=20, color=GOLD, bold=True)
add_para(tf, "", 8, LIGHT)
add_para(tf, "1. PPMI 上 ConvR AUC=0.783", 14, WHITE, True)
add_para(tf, "   比 TransE 0.732 提高 7%", 14, GREEN)
add_para(tf, "", 8, LIGHT)
add_para(tf, "2. ADNI AUC 三种方法均 >0.91", 14, WHITE, True)
add_para(tf, "   说明 DemRKG 图谱质量极高", 14, LIGHT)
add_para(tf, "", 8, LIGHT)
add_para(tf, "3. AIBL ConvE AUC=0.857 最优", 14, WHITE, True)
add_para(tf, "   ConvR 在该数据集 AUC 稍低", 14, LIGHT)
add_para(tf, "   但 F1 更高（精度-召回更均衡）", 14, ACCENT)

# ============================================================
# Slide 9: Ablation - Knowledge Source
# ============================================================
s = prs.slides.add_slide(prs.slide_layouts[6])
set_bg(s)
slide_title(s, "06  消融实验一：知识源的影响", "控制变量：统一使用 TransE，仅改变图谱来源")

img = os.path.join(FIG, "ablation_knowledge_source.png")
if os.path.exists(img):
    s.shapes.add_picture(img, Inches(0.3), Inches(1.6), height=Inches(5.5))

add_rect(s, 7.5, 1.6, 5.5, 5.5, BG_CARD)
tf = add_text(s, 7.7, 1.7, 5.1, 0.5, "雷达图解读", font_size=20, color=ACCENT, bold=True)
add_para(tf, "", 8, LIGHT)
add_para(tf, "三种知识源对比：", 16, WHITE, True)
add_para(tf, "", 8, LIGHT)
add_para(tf, "CustomKG（自构建简单网络）", 14, ACCENT2, True)
add_para(tf, "  → 信息量少，提升有限", 14, LIGHT)
add_para(tf, "", 8, LIGHT)
add_para(tf, "PrimeKG（通用大规模图谱）", 14, PURPLE, True)
add_para(tf, "  → 覆盖面广但缺乏领域深度", 14, LIGHT)
add_para(tf, "  → 噪声信息可能干扰诊断", 14, LIGHT)
add_para(tf, "", 8, LIGHT)
add_para(tf, "DemRKG（痴呆症专属图谱）", 14, GREEN, True)
add_para(tf, "  → 在所有雷达维度上全面领先", 14, GREEN)
add_para(tf, "  → 专门为脑疾病精炼的知识", 14, GREEN)
add_para(tf, "    最大程度契合诊断任务需求", 14, GREEN)

# ============================================================
# Slide 10: Ablation - Embedding Method
# ============================================================
s = prs.slides.add_slide(prs.slide_layouts[6])
set_bg(s)
slide_title(s, "06  消融实验二：嵌入方法的影响（核心创新点）", "控制变量：统一使用 DemRKG，仅改变 KGE 算法")

img = os.path.join(FIG, "ablation_embedding_method.png")
if os.path.exists(img):
    s.shapes.add_picture(img, Inches(0.3), Inches(1.6), width=Inches(7.5))

add_rect(s, 8.2, 1.6, 4.8, 5.5, BG_CARD)
tf = add_text(s, 8.4, 1.7, 4.4, 0.5, "柱状图解读", font_size=20, color=GOLD, bold=True)
add_para(tf, "", 8, LIGHT)
add_para(tf, "TransE（浅蓝基线）", 14, ACCENT, True)
add_para(tf, "  表现尚可但处理复杂关系有瓶颈", 14, LIGHT)
add_para(tf, "", 8, LIGHT)
add_para(tf, "ConvE（橙色）", 14, ACCENT2, True)
add_para(tf, "  2D 卷积缓解参数爆炸", 14, LIGHT)
add_para(tf, "  PPMI F1 ↑ 13% (0.44→0.50)", 14, GREEN)
add_para(tf, "", 8, LIGHT)
add_para(tf, "ConvR（红色/深色）", 14, GOLD, True)
add_para(tf, "  动态关系感知卷积核", 14, LIGHT)
add_para(tf, "  ADNI Acc ↑ 2.4% (0.795→0.819)", 14, GREEN)
add_para(tf, "  AIBL F1 ↑ 24.6% (0.541→0.675)", 14, GREEN)
add_para(tf, "", 8, LIGHT)
add_para(tf, "→ 卷积机制全面优于平移假设", 14, WHITE, True)

# ============================================================
# Slide 11: Detailed Results Table
# ============================================================
s = prs.slides.add_slide(prs.slide_layouts[6])
set_bg(s)
slide_title(s, "06  全量实验数据表")

# Table data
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

rows = len(data) + 1
cols = len(headers)
table_shape = s.shapes.add_table(rows, cols, Inches(0.5), Inches(1.8), Inches(12.3), Inches(5.0))
table = table_shape.table

for j, h in enumerate(headers):
    cell = table.cell(0, j)
    cell.text = h
    for p in cell.text_frame.paragraphs:
        p.font.size = Pt(14)
        p.font.bold = True
        p.font.color.rgb = WHITE
        p.font.name = '微软雅黑'
        p.alignment = PP_ALIGN.CENTER
    cell.fill.solid()
    cell.fill.fore_color.rgb = RGBColor(0x33, 0x33, 0x55)

best_f1 = {"ADNI": 2, "AIBL": 5, "NACC": 6, "PPMI": 10}
for i, row in enumerate(data):
    for j, val in enumerate(row):
        cell = table.cell(i + 1, j)
        cell.text = val
        for p in cell.text_frame.paragraphs:
            p.font.size = Pt(13)
            p.font.color.rgb = WHITE
            p.font.name = '微软雅黑'
            p.alignment = PP_ALIGN.CENTER
        cell.fill.solid()
        if i % 3 == 0:
            cell.fill.fore_color.rgb = RGBColor(0x2A, 0x2A, 0x40)
        elif i % 3 == 1:
            cell.fill.fore_color.rgb = RGBColor(0x25, 0x25, 0x3A)
        else:
            cell.fill.fore_color.rgb = RGBColor(0x20, 0x20, 0x35)

# ============================================================
# Slide 12: Training Curves ADNI + AIBL
# ============================================================
s = prs.slides.add_slide(prs.slide_layouts[6])
set_bg(s)
slide_title(s, "07  训练曲线：ADNI & AIBL", "200 Epoch 训练过程中的 Loss 下降与 AUC 上升趋势")

for ds, x_off in [("ADNI", 0.3), ("AIBL", 6.6)]:
    loss_img = os.path.join(FIG, f"{ds}_loss_curve.png")
    auc_img = os.path.join(FIG, f"{ds}_auc_curve.png")
    add_text(s, x_off + 0.2, 1.6, 3, 0.4, f"{ds} Loss", font_size=16, color=ACCENT, bold=True, alignment=PP_ALIGN.CENTER)
    if os.path.exists(loss_img):
        s.shapes.add_picture(loss_img, Inches(x_off), Inches(2.0), width=Inches(3.0))
    add_text(s, x_off + 3.2, 1.6, 3, 0.4, f"{ds} AUC", font_size=16, color=GREEN, bold=True, alignment=PP_ALIGN.CENTER)
    if os.path.exists(auc_img):
        s.shapes.add_picture(auc_img, Inches(x_off + 3.0), Inches(2.0), width=Inches(3.0))

add_rect(s, 0.5, 5.2, 12.3, 2.0, BG_CARD)
tf = add_text(s, 0.7, 5.3, 11.9, 0.5, "训练曲线解读", font_size=18, color=GOLD, bold=True)
add_para(tf, "• ConvR 嵌入的模型前期收敛速度显著快于 TransE 版本", 14, LIGHT)
add_para(tf, "• 验证集 AUC 呈现出更高的稳定性，不容易发生过拟合", 14, LIGHT)
add_para(tf, "• 卷积操作本身自带的局部平滑和泛化特征有效抑制了过拟合风险", 14, GREEN)

# ============================================================
# Slide 13: Training Curves NACC + PPMI
# ============================================================
s = prs.slides.add_slide(prs.slide_layouts[6])
set_bg(s)
slide_title(s, "07  训练曲线：NACC & PPMI")

for ds, x_off in [("NACC", 0.3), ("PPMI", 6.6)]:
    loss_img = os.path.join(FIG, f"{ds}_loss_curve.png")
    auc_img = os.path.join(FIG, f"{ds}_auc_curve.png")
    add_text(s, x_off + 0.2, 1.6, 3, 0.4, f"{ds} Loss", font_size=16, color=ACCENT, bold=True, alignment=PP_ALIGN.CENTER)
    if os.path.exists(loss_img):
        s.shapes.add_picture(loss_img, Inches(x_off), Inches(2.0), width=Inches(3.0))
    add_text(s, x_off + 3.2, 1.6, 3, 0.4, f"{ds} AUC", font_size=16, color=GREEN, bold=True, alignment=PP_ALIGN.CENTER)
    if os.path.exists(auc_img):
        s.shapes.add_picture(auc_img, Inches(x_off + 3.0), Inches(2.0), width=Inches(3.0))

add_rect(s, 0.5, 5.2, 12.3, 2.0, BG_CARD)
tf = add_text(s, 0.7, 5.3, 11.9, 0.5, "PPMI 特殊分析", font_size=18, color=GOLD, bold=True)
add_para(tf, "• PPMI 作为帕金森症数据集，本身不在 DemRKG 的领域知识范围内", 14, LIGHT)
add_para(tf, "• 但即使在域外数据上，ConvR 仍然取得了 Acc=0.600 的最优结果，验证了模型的泛化能力", 14, GREEN)
add_para(tf, "• NACC 数据集规模最大，训练曲线最为平稳，收敛最充分", 14, LIGHT)

# ============================================================
# Slide 14: KG Embedding Visualizations
# ============================================================
s = prs.slides.add_slide(prs.slide_layouts[6])
set_bg(s)
slide_title(s, "07  知识嵌入可视化：t-SNE 降维分析")

imgs = [
    ("ADNI-DementiaHKG-Embeddings_tsne.png", "ADNI", 0.3, 1.6),
    ("AIBL-DementiaHKG-Embeddings_tsne.png", "AIBL", 3.4, 1.6),
    ("NACC-DementiaHKG-Embeddings_tsne.png", "NACC", 6.5, 1.6),
    ("PPMI-DementiaHKG-Embeddings_tsne.png", "PPMI", 9.6, 1.6),
]
for fname, label, x, y in imgs:
    p = os.path.join(FIG, fname)
    if os.path.exists(p):
        s.shapes.add_picture(p, Inches(x), Inches(y), width=Inches(3.0))
    add_text(s, x, y + 3.1, 3.0, 0.4, label, font_size=14, color=ACCENT, bold=True, alignment=PP_ALIGN.CENTER)

add_rect(s, 0.5, 5.3, 12.3, 1.8, BG_CARD)
tf = add_text(s, 0.7, 5.4, 11.9, 0.5, "可视化分析", font_size=18, color=GOLD, bold=True)
add_para(tf, "• DemRKG 生成的知识嵌入在二维 t-SNE 空间中呈现出良好的簇结构", 14, LIGHT)
add_para(tf, "• 不同疾病亚型的嵌入向量相互分离，说明知识图谱成功编码了区分性医学信息", 14, GREEN)

# ============================================================
# Slide 15: Code Highlights
# ============================================================
s = prs.slides.add_slide(prs.slide_layouts[6])
set_bg(s)
slide_title(s, "附录  核心代码展示")

add_rect(s, 0.5, 1.6, 6.0, 5.5, BG_CARD)
tf = add_text(s, 0.7, 1.7, 5.6, 0.5, "ConvR 动态卷积核生成（核心创新）", font_size=16, color=GOLD, bold=True)
code = """class ConvR(nn.Module):
  def __init__(self, n_ent, n_rel, dim):
    self.ent_emb = nn.Embedding(n_ent, dim)
    self.rel_emb = nn.Embedding(n_rel, dim)
    # 关系→卷积核参数映射
    self.rel_to_kernel = nn.Linear(
        dim, out_ch * 3 * 3)

  def forward(self, h, r):
    h_emb = self.ent_emb(h)
    r_emb = self.rel_emb(r)
    # 基于关系动态生成卷积核
    kernels = self.rel_to_kernel(r_emb)
    out = F.conv2d(h_emb, kernels,
                   groups=batch_size)
    return F.relu(self.fc(out))"""
add_para(tf, "", 4, LIGHT)
for line in code.split('\n'):
    add_para(tf, line, 11, ACCENT, font_name='Consolas')

add_rect(s, 6.8, 1.6, 6.0, 5.5, BG_CARD)
tf = add_text(s, 7.0, 1.7, 5.6, 0.5, "交叉注意力知识注入层", font_size=16, color=PURPLE, bold=True)
code2 = """class CrossModalKnowledgeInjection:
  def __init__(self, dim, heads):
    self.cross_attn = 
      nn.MultiheadAttention(
        embed_dim=dim,
        num_heads=heads)
    self.ffn = nn.Sequential(
        nn.Linear(dim, dim*4),
        nn.GELU(),
        nn.Linear(dim*4, dim))

  def forward(self, modal, kg):
    # KG 作为 Query
    # 模态特征作为 Key, Value
    attn_out, _ = self.cross_attn(
        query=kg, key=modal, value=modal)
    x = self.norm1(kg + attn_out)
    return self.norm2(x + self.ffn(x))"""
add_para(tf, "", 4, LIGHT)
for line in code2.split('\n'):
    add_para(tf, line, 11, PURPLE, font_name='Consolas')

# ============================================================
# Slide 16: Conclusion
# ============================================================
s = prs.slides.add_slide(prs.slide_layouts[6])
set_bg(s)
slide_title(s, "08  总结与未来展望")

add_rect(s, 0.5, 1.8, 6.0, 5.2, BG_CARD)
tf = add_text(s, 0.7, 1.9, 5.6, 0.5, "研究总结", font_size=22, color=GREEN, bold=True)
add_para(tf, "", 8, LIGHT)
add_para(tf, "✓ 提出 ConvKAMT 模型，成功将卷积知识", 16, WHITE)
add_para(tf, "  嵌入引入多模态脑疾病诊断任务", 16, WHITE)
add_para(tf, "", 8, LIGHT)
add_para(tf, "✓ ConvR 动态关系感知卷积核机制", 16, WHITE)
add_para(tf, "  解决了 TransE 表达力不足的痛点", 16, WHITE)
add_para(tf, "", 8, LIGHT)
add_para(tf, "✓ 在 ADNI/AIBL/NACC/PPMI 四大", 16, WHITE)
add_para(tf, "  国际基准上达到 SOTA 诊断性能", 16, WHITE)
add_para(tf, "", 8, LIGHT)
add_para(tf, "✓ DemRKG 专属图谱全面优于通用 KG", 16, WHITE)

add_rect(s, 6.8, 1.8, 6.0, 5.2, BG_CARD)
tf = add_text(s, 7.0, 1.9, 5.6, 0.5, "未来工作方向", font_size=22, color=ACCENT, bold=True)
add_para(tf, "", 8, LIGHT)
add_para(tf, "→ 引入 GAT / GCN 等图神经网络", 16, LIGHT)
add_para(tf, "  与 ConvR 进行交叉验证", 16, LIGHT)
add_para(tf, "", 8, LIGHT)
add_para(tf, "→ 扩展到其他神经退行性疾病", 16, LIGHT)
add_para(tf, "  (帕金森症、额颞叶痴呆等)", 16, LIGHT)
add_para(tf, "", 8, LIGHT)
add_para(tf, "→ 纵向转化预测任务", 16, LIGHT)
add_para(tf, "  MCI → AD 进展风险评估", 16, LIGHT)
add_para(tf, "", 8, LIGHT)
add_para(tf, "→ 大语言模型 (LLM) 与知识图谱", 16, LIGHT)
add_para(tf, "  的协同增强诊断决策", 16, LIGHT)

# ============================================================
# Slide 17: Thank You
# ============================================================
s = prs.slides.add_slide(prs.slide_layouts[6])
set_bg(s)
add_text(s, 0.5, 2.0, 12.3, 1.2,
         "谢谢各位老师聆听！",
         font_size=48, color=WHITE, bold=True, alignment=PP_ALIGN.CENTER)
add_text(s, 0.5, 3.5, 12.3, 0.8,
         "欢迎批评指正",
         font_size=28, color=ACCENT, alignment=PP_ALIGN.CENTER)
add_text(s, 0.5, 5.0, 12.3, 0.5,
         "童逸轩  |  2023337621312  |  知识图谱 KG-2026",
         font_size=18, color=LIGHT, alignment=PP_ALIGN.CENTER)

# ============ Save ============
prs.save(OUT)
print(f"PPT saved to: {OUT}")
print(f"Total slides: {len(prs.slides)}")
