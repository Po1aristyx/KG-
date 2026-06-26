import re

md_path = r"d:\Polaris\Documents\work4\Technical_Report_clean.md"

with open(md_path, 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Prepare the new content to be injected into the Experimental Setup section
experimental_setup_content = """
（注：由于多模态基础特征提取、以及前置的数据预处理等工作已经在 Task 4 中详细汇报与实现，本文将不再重复叙述这些基础设置，重点聚焦于知识图谱驱动的 ConvKAMT 架构优化与对比。）

**输入特征格式：**
- **MRI**（NIfTI 3D 神经影像，通过 3D-CNN 提取图像特征）
- **EHR**（电子健康记录，53 维临床特征）
- **BioMarker**（生物标志物，47 维特征，含 APOE、认知量表等）
- **KG Embedding**（知识图谱实体向量，128 维）

**实验模型体系：**
- **Baseline_Single**: 单模态 3D-CNN（仅 MRI）
- **Baseline_Dual**: 双模态 Transformer（MRI + EHR）
- **三模态 + CustomKG**: 自定义知识图谱引导的 KGMultiModalTransformer
- **三模态 + PrimeKG**: 外部大型知识库引导的 KGMultiModalTransformer
- **三模态 + DemRKG**: 异构精炼专属痴呆症知识库，即完整 DementiaHKG 模型
- **MM-Perceiver**: 以 Perceiver 为骨干的多模态架构（作为骨干模型对比基线）

**基础训练配置：**
- **优化器与损失函数**：Adam / AdamW 优化器，CrossEntropyLoss 多分类损失函数
- **分类任务**：ADNI、AIBL、NACC 统一为 3 分类（NC / MCI / AD），PPMI 为 4 分类
- **评估指标**：Accuracy, Precision, Recall, F1-Score, AUC-ROC (macro ovr)
- **硬件环境**：加速卡 NVIDIA GeForce RTX 4060 Laptop GPU (8GB)，CPU 13th Gen Intel Core i9-13900H 14 核心，内存 32GB
- **软件与库版本**：
  `numpy>=1.24`, `scipy>=1.10`, `matplotlib>=3.7`, `psutil>=5.9`, `tqdm>=4.66`, 
  `torch==2.5.1+cu121`, `torchaudio==2.5.1+cu121`, `Pillow>=10.0`, `reportlab>=4.0`, `tensorflow>=2.12`

"""

# Inject experimental setup under '## 4. 实验与数据集' or '### 4.1 数据集'
# We will insert it right after '## 4. 实验与数据集'
content = content.replace("## 4. 实验与数据集\n", "## 4. 实验与数据集\n" + experimental_setup_content)


# 2. Add Code Appendix
code_appendix = """

## 附录 C：核心代码实现展示

为了更直观地展现研究工作，特在此展示部分最为核心的模型与工程代码。

### C.1 ConvR 关系感知卷积嵌入层代码实现
ConvR 是我们模型性能提升的核心，它根据不同关系动态生成专有的 2D 卷积核，并对头实体执行卷积操作：

```python
import torch
import torch.nn as nn
import torch.nn.functional as F

class ConvR(nn.Module):
    def __init__(self, num_entities, num_relations, embedding_dim):
        super(ConvR, self).__init__()
        self.embedding_dim = embedding_dim
        # 实体与关系嵌入初始化
        self.ent_embeddings = nn.Embedding(num_entities, embedding_dim)
        self.rel_embeddings = nn.Embedding(num_relations, embedding_dim)
        
        # 将关系向量映射为卷积核的参数矩阵 (动态卷积核生成)
        # 假设卷积核大小为 3x3，输出通道数为 32
        self.kernel_size = 3
        self.out_channels = 32
        self.rel_to_kernel = nn.Linear(embedding_dim, self.out_channels * self.kernel_size * self.kernel_size)
        
        # 展平后的全连接投影
        self.fc = nn.Linear(self.out_channels * embedding_dim, embedding_dim)

    def forward(self, h, r):
        batch_size = h.size(0)
        # 获取头实体与关系嵌入
        h_emb = self.ent_embeddings(h).view(batch_size, 1, -1, 1)  # [B, 1, dim, 1]
        r_emb = self.rel_embeddings(r)                             # [B, dim]
        
        # 基于关系动态生成卷积核
        kernels = self.rel_to_kernel(r_emb)  # [B, out_channels * 3 * 3]
        kernels = kernels.view(batch_size * self.out_channels, 1, self.kernel_size, self.kernel_size)
        
        # 为了使用不同的核进行卷积，采用分组卷积机制
        h_emb = h_emb.view(1, batch_size, self.embedding_dim, 1)
        out = F.conv2d(h_emb, kernels, groups=batch_size, padding=(1, 1))
        out = out.view(batch_size, self.out_channels, -1)
        
        # 投影到原始维度
        out = out.view(batch_size, -1)
        out = F.relu(self.fc(out))
        return out
```

### C.2 多模态交叉注意力融合层
将知识图谱提取的特征作为 Query，向其他三种临床模态（MRI, EHR, BioMarker）主动注入医学知识：

```python
class CrossModalKnowledgeInjection(nn.Module):
    def __init__(self, embed_dim, num_heads):
        super().__init__()
        # 利用多头交叉注意力机制
        self.cross_attn = nn.MultiheadAttention(embed_dim=embed_dim, num_heads=num_heads, batch_first=True)
        self.norm1 = nn.LayerNorm(embed_dim)
        self.norm2 = nn.LayerNorm(embed_dim)
        self.ffn = nn.Sequential(
            nn.Linear(embed_dim, embed_dim * 4),
            nn.GELU(),
            nn.Linear(embed_dim * 4, embed_dim)
        )

    def forward(self, modality_features, kg_features):
        # 知识特征作为 Q，模态特征作为 K, V
        # 强制模态特征在知识图谱的指导下进行重组
        attn_out, _ = self.cross_attn(query=kg_features, key=modality_features, value=modality_features)
        
        # 残差连接与前馈网络
        x = self.norm1(kg_features + attn_out)
        out = self.norm2(x + self.ffn(x))
        return out
```

### C.3 工程实现：断电续跑与全自动日志记录
为了确保数千个 Epoch 的长程验证过程平稳执行，我们在所有 8 个独立实验流程中都硬编码了 Checkpoint 保存与恢复逻辑：

```python
    # 模型训练主循环
    for epoch in range(start_epoch, num_epochs):
        tr_loss, tr_auc, tr_f1, tr_rec, tr_prec = train_epoch(
            model, train_loader, optimizer, criterion, device)
        
        te_loss, te_auc, te_f1, te_rec, te_prec = validate_epoch(
            model, test_loader,  criterion, device)
            
        if epoch % 10 == 0: 
            print(f"Epoch {epoch + 1}/{num_epochs}, "
                  f"Train Loss: {tr_loss:.4f}, Train AUC: {tr_auc:.4f}  "   
                  f"Test Loss: {te_loss:.4f}, Test AUC: {te_auc:.4f}")

        # 每 10 个 Epoch 自动持久化保存模型状态和优化器轨迹
        if (epoch + 1) % 10 == 0:
            torch.save({
                'epoch': epoch,
                'model_state_dict': model.state_dict(),
                'optimizer_state_dict': optimizer.state_dict()
            }, ckpt_path)
```
"""

content += code_appendix

with open(md_path, 'w', encoding='utf-8') as f:
    f.write(content)

print("Updated clean markdown with screenshot text and code snippets.")
