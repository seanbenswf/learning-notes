# 📄 学术论文分析工作流

> 基于上下文防火墙原则的论文深度分析方法

**目标读者**: 📚 科研用户
**适用场景**: 需要深入理解论文中的定理、证明、算法等核心内容

---

## 🎯 核心原则

**上下文防火墙规则**：
- ⛔ Claude Sonnet **不直接阅读**大段论文文本
- ✅ 使用工具链：`pdftotext` → `Gemini` → `Claude 总结`
- 💡 **原因**：节省 Sonnet 上下文，Gemini 更擅长知识提取

---

## 📋 工作流程

### 阶段 1: PDF 文本提取

**工具**: `pdftotext` (来自 poppler 包)

```bash
# 提取整个 PDF
pdftotext paper.pdf paper.txt

# 提取特定页面（例如第 5-10 页）
pdftotext -f 5 -l 10 paper.pdf paper_section.txt

# 保持布局格式
pdftotext -layout paper.pdf paper.txt
```

**输出**: 纯文本文件，便于后续处理

---

### 阶段 2: Gemini 分析

**工具**: Gemini 2.5 Flash (通过 MCP)

**任务类型**：
1. **定理提取**: 识别并提取特定定理及其证明
2. **概念解释**: 解释数学概念、符号、术语
3. **结构分析**: 分析论文的逻辑结构和论证链
4. **关键洞察**: 提取核心思想和创新点

**调用方式**：

```javascript
// 在 Claude 对话中调用
mcp__gemini__gemini_query({
  prompt: `请分析以下论文文本，提取 Theorem 3.4 及其证明：

[粘贴 paper.txt 内容]

请提供：
1. 定理的完整数学表述
2. 证明的主要步骤
3. 使用的数学工具（如伽罗瓦理论、组合论等）
4. 定理的意义和应用`
})
```

**Gemini 的优势**：
- 知识库广泛，擅长数学和理论分析
- 成本低（比 Sonnet 便宜 90%+）
- 可以处理长文本

---

### 阶段 3: Claude 总结与报告

**工具**: Claude Sonnet 4.5

**任务**：
1. **理解 Gemini 的分析结果**
2. **深入思考和推理**：
   - 定理的深层含义
   - 与其他理论的联系
   - 潜在的扩展方向
3. **创建结构化文档**：
   - 定理解释
   - 证明思路
   - 关键洞察
   - 实际应用
4. **回答用户的深度问题**

**Claude 的优势**：
- 强大的推理能力
- 擅长结构化写作
- 可以进行深度讨论

---

## 🔄 完整示例

### 案例：分析 Turner et al. 2021 的 Theorem 3.4

**背景**: 用户需要理解 Legendre pair 论文中的关键定理

#### Step 1: 提取 PDF 文本

```bash
pdftotext turner_etal_2021_legendre.pdf turner_2021.txt
```

**输出**: 17 页纯文本

#### Step 2: Gemini 分析

```javascript
mcp__gemini__gemini_query({
  prompt: `请分析以下论文文本，重点关注 Theorem 3.4：

[粘贴 turner_2021.txt 内容]

请提供：
1. Theorem 3.4 的完整表述
2. 证明的数学基础（是组合论还是代数论？）
3. 定理中的关键符号和概念
4. 证明的主要步骤`
})
```

**Gemini 返回**：
- Theorem 3.4 基于伽罗瓦理论
- 使用分圆域 Q(ω) 的自同构
- 证明 PSD 在特定频率集合上的对称性

#### Step 3: Claude 深度分析

基于 Gemini 的结果，Claude 进行：

1. **创建详细文档** (`turner_2021_theorem3.4_correct.md`)：
   - 定理的数学表述
   - 伽罗瓦理论背景
   - 证明思路解析
   - 频率覆盖范围分析

2. **深度讨论**：
   - 用户问：如果压缩长度为 1，PSD 在频率 1 处是有理数，是否所有频率都是有理数？
   - Claude 分析：Theorem 3.4 只保证特定频率集合 F_δ₁ = {kδ₂ : k ∈ Z*_δ₁}
   - 关键洞察：不同的 δ₁ 覆盖互补的频率集合，这就是为什么论文要考虑所有因子

3. **整合到现有笔记**：
   - 将讨论内容添加到文档 Section 5.1
   - 包含具体例子（ℓ=77 的频率覆盖）

---

## ⚠️ 注意事项

### 1. 何时使用此工作流

✅ **适用场景**：
- 需要理解复杂的数学定理和证明
- 分析论文的核心算法
- 提取论文的关键技术细节
- 需要深度讨论和推理

❌ **不适用场景**：
- 简单的文献摘要（用 Cheap LLM CLI）
- 批量处理论文（用 paper_rename_workflow）
- 文献搜索（用 paper_search_workflow）

### 2. 工具选择

| 任务 | 工具 | 原因 |
|------|------|------|
| PDF 提取 | pdftotext | 快速、准确、保持格式 |
| 初步分析 | Gemini | 成本低、知识广、擅长提取 |
| 深度推理 | Claude Sonnet | 推理强、写作好、可讨论 |

### 3. 成本优化

- **Gemini 分析**: ~$0.001-0.01 per paper
- **Claude 总结**: 只处理 Gemini 的结果（通常 <5K tokens）
- **总成本**: 比直接用 Sonnet 阅读全文便宜 **80-90%**

### 4. 质量保证

- Gemini 的分析结果需要 Claude **验证和补充**
- 对于关键定理，Claude 应该**深入思考**，不只是转述
- 如果 Gemini 的结果不清楚，可以**重新提问**或**调整 prompt**

---

## 🛠️ 工具安装

### pdftotext

```bash
# macOS
brew install poppler

# 验证安装
pdftotext -v
```

### Gemini MCP

已配置在 `~/.claude/.claude.json`，无需额外安装。

---

## 📊 效果对比

### 传统方法（Claude 直接阅读）

- ❌ 消耗大量上下文（10-50K tokens）
- ❌ 成本高
- ❌ 可能遗漏细节（长文本理解困难）

### 工具链方法（本工作流）

- ✅ 节省 Sonnet 上下文（只处理摘要）
- ✅ 成本低（80-90% 节省）
- ✅ 质量高（Gemini 提取 + Claude 推理）
- ✅ 可重复（保存中间结果）

---

## 📚 相关文档

- [上下文防火墙规则](../CLAUDE.md#上下文防火墙最高优先级)
- [模型分工策略](./model_division.md)
- [Gemini 配置](./AI_TOOLS_SETUP.md#gemini-mcp-服务器)
- [文献卡片生成](./literature_card_generator.md) - 用于简单摘要

---

## 🔄 更新日志

### 2026-01-13
- ✅ 创建工作流文档
- ✅ 基于 Turner et al. 2021 Theorem 3.4 分析案例
- ✅ 验证工具链有效性

---

**返回**: [AI 工具主页](./README.md)
