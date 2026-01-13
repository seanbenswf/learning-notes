# 文献批量重命名工作流

> 使用 Cheap LLM 自动提取信息并统一文献命名格式

**最后更新**: 2026-01-13
**状态**: ✅ 已验证

---

## 核心原则

**符合上下文防火墙**：
- Claude 不读取文献内容
- 只设计结构和调度工具
- Cheap LLM 负责实际的信息提取
- 成本节省：90-95%

---

## 工作流程概述

```
1. 设计提示词模板（Claude）
   ↓
2. Cheap LLM 批量提取信息
   ↓
3. 生成重命名映射（Python 脚本）
   ↓
4. 执行重命名（PDF + 卡片 + 幻灯片 + 书籍）
   ↓
5. 更新索引文件（INDEX.md）
```

---

## 命名规范

### 格式规则

```
作者_年份_关键词.扩展名
```

### 具体规则

1. **文章**：`作者_年份_关键词.pdf`
   - 单作者：`jedwab_2024_quaternary.pdf`
   - 双作者：`jedwab_pender_2024_quaternary.pdf`
   - 多作者（3+）：`kotsireas_etal_2025_quaternary.pdf`

2. **幻灯片**：`作者_年份_slide.pdf`
   - 例如：`kotsireas_2024_slide.pdf`
   - 如有多个：`kotsireas_2024_slide_2.pdf`

3. **书籍**：`作者_年份_book.pdf`
   - 例如：`wallis_etal_1972_book.pdf`

4. **卡片**：与对应文件同名（.md 扩展名）
   - 例如：`jedwab_2024_quaternary.md`

### 命名要求

- 作者姓氏：小写，ASCII 字符（đ→d, ð→d, ć→c）
- 年份：4位数字（1900-2030）
- 关键词：从标题提取，优先使用领域关键词
- 所有部分用下划线连接

---

## 使用的工具

### 1. Cheap LLM CLI

**位置**：`ai_tools/scripts/cheap-llm-cli.py`

**功能**：
- 批量处理文献卡片
- 提取作者、年份、关键词
- 输出 JSON 格式

### 2. 提示词模板

**位置**：`ai_tools/scripts/templates/extract_paper_info.txt`

**关键占位符**：`{{TEXT}}`（必须包含）

### 3. 重命名执行脚本

**位置**：`ai_tools/scripts/apply-rename.py`

**功能**：
- 读取 Cheap LLM 输出的 JSON
- 生成新文件名
- 执行重命名
- 更新索引文件

---

## 详细步骤

### 步骤 1：准备提示词模板

创建文件：`ai_tools/scripts/templates/extract_paper_info.txt`

**关键要点**：
- 必须包含 `{{TEXT}}` 占位符
- 指定输出 JSON 格式
- 明确提取字段：作者、年份、关键词、类型

### 步骤 2：使用 Cheap LLM 批量提取信息

**命令**：
```bash
cd ~/learning-notes/ai_tools/scripts

python3 cheap-llm-cli.py batch \
  /path/to/papers/cards \
  /tmp/paper_info_output \
  -t templates/extract_paper_info.txt \
  --json
```

**输出**：每个卡片对应一个 JSON 文件

**预期结果**：
```
成功: 20 | 失败: 0
```

### 步骤 3：执行重命名

**命令**：
```bash
python3 apply-rename.py \
  /tmp/paper_info_output \
  /path/to/papers
```

**功能**：
- 读取所有 JSON 文件
- 生成新文件名
- 重命名 PDF、卡片、幻灯片、书籍
- 更新 INDEX.md

**输出示例**：
```
将重命名 16 个 PDF 和 20 个卡片
  old_name.pdf -> author_year_keyword.pdf
✓ INDEX.md 已更新
✓ 重命名完成！
```

### 步骤 4：修复问题（如需要）

**常见问题及解决方案**：

1. **文件重名冲突**：
```bash
mv duplicate.pdf duplicate_2.pdf
```

2. **包含 null 或拼写错误**：
```bash
mv author_null_year.pdf author_etal_year.pdf
```

3. **更新索引链接**：
```bash
sed -i '' 's|old_name|new_name|g' INDEX.md
```

---

## 注意事项

### 1. 提示词模板要求

- **必须包含** `{{TEXT}}` 占位符
- 指定清晰的输出格式（JSON）
- 明确字段要求和约束

### 2. 文件备份

**重要**：重命名前建议备份或使用 git

```bash
# 如果使用 git
git add -A
git commit -m "Backup before rename"
```

### 3. 检查重名

- 幻灯片文件可能重名（如多个 slide）
- 需要手动添加区分标识（_2, _3）

### 4. 特殊字符处理

- Cheap LLM 会自动转换特殊字符
- 验证：đ→d, ð→d, ć→c

---

## 故障排查

### 问题 1：Cheap LLM 返回空内容

**原因**：提示词模板缺少 `{{TEXT}}` 占位符

**解决**：
```bash
# 检查模板
grep "{{TEXT}}" templates/extract_paper_info.txt
```

### 问题 2：网络错误

**原因**：API 调用失败（SSL 错误）

**解决**：重新运行，已处理的文件会被跳过

### 问题 3：文件覆盖

**原因**：多个文件生成相同的新文件名

**解决**：
- 检查 JSON 输出，找出重名原因
- 手动添加区分标识

---

## 成本分析

**使用 Cheap LLM 的优势**：

| 项目 | 传统方式 | Cheap LLM 方式 | 节省 |
|------|---------|---------------|------|
| 处理 20 个卡片 | Claude Sonnet | qwen-turbo/gpt-5-nano | 90-95% |
| 上下文消耗 | 大量 | 零（不读取内容） | 100% |
| 处理时间 | 手动逐个 | 批量自动 | 80%+ |

**符合上下文防火墙原则**：
- Claude 只设计结构和调度
- 不读取文献内容
- 保护上下文资源

---

## 相关文档

- [Cheap LLM 配置](./cheap_llm_config.md) - 低成本模型使用指南
- [模型分工策略](./model_division.md) - 多模型协同原则
- [文献搜索工作流](./paper_search_workflow.md) - 文献检索规范

---

## 总结

**核心要点**：
1. 使用 Cheap LLM 批量提取信息
2. 符合上下文防火墙原则
3. 统一命名格式：`作者_年份_关键词.扩展名`
4. 自动更新索引文件

**适用场景**：
- 文献管理系统重命名
- 批量文件规范化
- 任何需要从文本提取结构化信息的场景

---

**最后更新**: 2026-01-13
