import re

md_path = r"d:\Polaris\Documents\work4\Technical_Report_clean.md"

with open(md_path, 'r', encoding='utf-8') as f:
    content = f.read()

conve_code = """
### C.1 ConvE 知识嵌入层代码实现
ConvE 作为本研究的另一套关键知识表示方案，通过将头实体和关系重塑为 2D 矩阵进行拼接，利用静态 2D 卷积提取全局交互特征：

```python
class ConvE(nn.Module):
    def __init__(self, num_entities, num_relations, embedding_dim):
        super(ConvE, self).__init__()
        self.embedding_dim = embedding_dim
        # 实体与关系嵌入初始化
        self.ent_embeddings = nn.Embedding(num_entities, embedding_dim)
        self.rel_embeddings = nn.Embedding(num_relations, embedding_dim)
        
        # 静态 2D 卷积层
        self.conv2d = nn.Conv2d(in_channels=1, out_channels=32, kernel_size=(3, 3), padding=1)
        self.fc = nn.Linear(32 * embedding_dim * 2, embedding_dim)
        self.bn0 = nn.BatchNorm2d(1)
        self.bn1 = nn.BatchNorm2d(32)

    def forward(self, h, r):
        batch_size = h.size(0)
        h_emb = self.ent_embeddings(h).view(batch_size, 1, self.embedding_dim)
        r_emb = self.rel_embeddings(r).view(batch_size, 1, self.embedding_dim)
        
        # 在高度维度拼接头实体与关系 (构成 2D 特征图)
        stacked_inputs = torch.cat([h_emb, r_emb], dim=1)
        stacked_inputs = stacked_inputs.view(batch_size, 1, 2, self.embedding_dim)
        
        x = self.bn0(stacked_inputs)
        # 卷积操作提取实体与关系之间的局部交互
        x = self.conv2d(x)
        x = self.bn1(x)
        x = F.relu(x)
        
        # 展平后进行线性投影
        x = x.view(batch_size, -1)
        out = self.fc(x)
        out = F.relu(out)
        return out
```

"""

# Inject before ConvR (C.1) -> make ConvE C.1 and ConvR C.2, etc.
content = content.replace("### C.1 ConvR", conve_code + "### C.2 ConvR")
content = content.replace("### C.2 多模态", "### C.3 多模态")
content = content.replace("### C.3 工程实现", "### C.4 工程实现")

with open(md_path, 'w', encoding='utf-8') as f:
    f.write(content)

print("Injected ConvE code successfully.")
