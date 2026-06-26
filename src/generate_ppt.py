from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
import os

def create_presentation():
    prs = Presentation()
    
    # Define slide layouts
    title_slide_layout = prs.slide_layouts[0]
    bullet_slide_layout = prs.slide_layouts[1]
    blank_slide_layout = prs.slide_layouts[6]
    
    # 1. Title Slide
    slide = prs.slides.add_slide(title_slide_layout)
    title = slide.shapes.title
    subtitle = slide.placeholders[1]
    title.text = "知识增强的多模态阿尔茨海默症诊断模型"
    subtitle.text = "ConvKAMT 的设计与实现\n\n汇报人：童逸轩\n课程：知识图谱 (KG-2026)"
    
    # 2. Background & Motivation
    slide = prs.slides.add_slide(bullet_slide_layout)
    shapes = slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]
    title_shape.text = "研究背景与动机"
    tf = body_shape.text_frame
    tf.text = "脑疾病多模态诊断的挑战："
    p = tf.add_paragraph()
    p.text = "传统多模态融合（EHR、MRI、生物标志物）容易忽略隐性因果关联"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "不同模态异构性强，难以在统一空间对齐"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "知识图谱引入的意义："
    p = tf.add_paragraph()
    p.text = "提供医学先验知识（如基因、疾病、临床表型关系）作为“背景词典”"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "传统 TransE 表示法难以处理高阶的一对多关系"
    p.level = 1
    
    # 3. Proposed Method
    slide = prs.slides.add_slide(bullet_slide_layout)
    shapes = slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]
    title_shape.text = "核心创新：ConvKAMT 模型"
    tf = body_shape.text_frame
    tf.text = "Convolutional Knowledge-Augmented Multimodal Transformer"
    p = tf.add_paragraph()
    p.text = "知识嵌入层 (KGE)：引入 ConvE 和 ConvR"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "通过 2D 卷积捕获实体与关系的高阶交互"
    p.level = 2
    p = tf.add_paragraph()
    p.text = "ConvR 动态生成特定关系专属卷积核，在复杂医学图谱中表现更佳"
    p.level = 2
    p = tf.add_paragraph()
    p.text = "知识注入层 (Knowledge Injection)："
    p.level = 1
    p = tf.add_paragraph()
    p.text = "利用 Cross-Attention，将图谱特征自适应注入到各模态（EHR, MRI, BIO）"
    p.level = 2
    p = tf.add_paragraph()
    p.text = "分类层：Self-Attention 高阶融合并输出 AD/MCI/NC 三分类"
    p.level = 1
    
    # 4. Experimental Setup
    slide = prs.slides.add_slide(bullet_slide_layout)
    shapes = slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]
    title_shape.text = "实验设置与数据集"
    tf = body_shape.text_frame
    tf.text = "四大国际权威脑疾病队列数据集："
    p = tf.add_paragraph()
    p.text = "ADNI (阿尔茨海默病神经影像学计划)"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "AIBL (澳洲衰老与生物标志物研究)"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "NACC (国家阿尔茨海默病协调中心)"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "PPMI (帕金森综合症，用于泛化性测试)"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "知识图谱："
    p.level = 0
    p = tf.add_paragraph()
    p.text = "使用针对痴呆症构建的专属图谱 DemRKG"
    p.level = 1
    
    # 5. SOTA F1
    slide = prs.slides.add_slide(blank_slide_layout)
    txBox = slide.shapes.add_textbox(Inches(0.5), Inches(0.2), Inches(9), Inches(0.8))
    tf = txBox.text_frame
    p = tf.paragraphs[0]
    p.text = "SOTA 对比结果：F1 Score"
    p.font.size = Pt(32)
    p.font.bold = True
    img_path = 'figures/sota_comparison_f1.png'
    if os.path.exists(img_path):
        slide.shapes.add_picture(img_path, Inches(0.5), Inches(1.2), width=Inches(9))
        
    # 6. SOTA AUC
    slide = prs.slides.add_slide(blank_slide_layout)
    txBox = slide.shapes.add_textbox(Inches(0.5), Inches(0.2), Inches(9), Inches(0.8))
    tf = txBox.text_frame
    p = tf.paragraphs[0]
    p.text = "SOTA 对比结果：AUC-ROC"
    p.font.size = Pt(32)
    p.font.bold = True
    img_path = 'figures/sota_comparison_auc.png'
    if os.path.exists(img_path):
        slide.shapes.add_picture(img_path, Inches(0.5), Inches(1.2), width=Inches(9))
        
    # 7. Ablation - Knowledge Source
    slide = prs.slides.add_slide(blank_slide_layout)
    txBox = slide.shapes.add_textbox(Inches(0.5), Inches(0.2), Inches(9), Inches(0.8))
    tf = txBox.text_frame
    p = tf.paragraphs[0]
    p.text = "消融实验一：知识源的影响"
    p.font.size = Pt(32)
    p.font.bold = True
    img_path = 'figures/ablation_knowledge_source.png'
    if os.path.exists(img_path):
        # Center image
        slide.shapes.add_picture(img_path, Inches(2), Inches(1.2), height=Inches(6))
        
    # 8. Ablation - Embedding Method
    slide = prs.slides.add_slide(blank_slide_layout)
    txBox = slide.shapes.add_textbox(Inches(0.5), Inches(0.2), Inches(9), Inches(0.8))
    tf = txBox.text_frame
    p = tf.paragraphs[0]
    p.text = "消融实验二：知识图谱嵌入方法的影响"
    p.font.size = Pt(32)
    p.font.bold = True
    img_path = 'figures/ablation_embedding_method.png'
    if os.path.exists(img_path):
        slide.shapes.add_picture(img_path, Inches(1), Inches(1.5), width=Inches(8))
        
    # 9. Conclusion
    slide = prs.slides.add_slide(bullet_slide_layout)
    shapes = slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]
    title_shape.text = "总结与未来工作"
    tf = body_shape.text_frame
    tf.text = "研究总结："
    p = tf.add_paragraph()
    p.text = "ConvKAMT 通过引入高阶卷积 KGE，成功解决了多模态医学数据缺乏知识指导的痛点。"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "DemRKG 结合 ConvR 在四个国际基准队列上达到了 SOTA 诊断性能。"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "未来工作方向："
    p = tf.add_paragraph()
    p.text = "探索 GNN（图神经网络）等其他先进图谱表示学习算法。"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "泛化到其他神经退行性疾病队列及纵向预测任务中。"
    p.level = 1

    # End
    slide = prs.slides.add_slide(title_slide_layout)
    title = slide.shapes.title
    title.text = "谢谢答辩聆听！"
    subtitle = slide.placeholders[1]
    subtitle.text = "欢迎各位老师批评指正"
    
    prs.save('d:/Polaris/Documents/童逸轩_答辩PPT.pptx')
    print("PPT generation complete: 童逸轩_答辩PPT.pptx")

if __name__ == "__main__":
    create_presentation()
