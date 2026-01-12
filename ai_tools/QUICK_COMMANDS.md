# 🚀 快速命令参考

> Claude Code 常用工具快速调用指令

---

## 📚 文献卡片生成

**触发指令**：
```
"为 papers/ 目录生成文献卡片"
"批量生成文献卡片"
"为这些 PDF 生成卡片"
```

**Claude 会自动**：
1. 检查 PyPDF2 是否安装
2. 提取 PDF 文本（不经过主控上下文）
3. 调用 Gemini 生成卡片
4. 规范化文件命名
5. 报告生成统计

**详细文档**: [literature_card_generator.md](./literature_card_generator.md)

---

## 🔍 文献搜索

**触发指令**：
```
"搜索关于 Golay pairs 的文献"
"查找 Hadamard matrices 的最新进展"
```

**使用工具**: Gemini（知识查询）

---

## 💡 代码优化

**触发指令**：
```
"优化这段代码的性能"
"审查代码并给出改进建议"
```

**使用工具**: Codex（代码审查）

---

## 🌐 网页查询

**触发指令**：
```
"获取这个网页的内容并总结"
"查询最新的 Python 文档"
```

**使用工具**: WebFetch + WebSearch

---

## 📝 批量文本处理

### 方式1：在对话中让 Claude 调用

**触发指令**：
```
"翻译这些注释"
"为这 100 个函数生成文档"
"批量处理 papers/ 目录，生成文献卡片"
```

**使用工具**: Cheap LLM（成本节省 90%+）

### 方式2：命令行直接使用

```bash
cd ~/learning-notes/ai_tools/scripts

# 生成文献卡片
python3 cheap-llm-cli.py process paper.pdf \
  -t templates/literature_card.txt \
  -o card.md

# 批量处理
python3 cheap-llm-cli.py batch papers/ cards/ \
  -t templates/literature_card.txt

# 提取知识卡片（JSON）
python3 cheap-llm-cli.py process doc.txt \
  -t templates/cards_extraction.txt \
  --json -o cards.json

# 翻译文档
python3 cheap-llm-cli.py process doc.txt \
  -t templates/translate_to_chinese.txt \
  -o doc_zh.txt

# 查看帮助
python3 cheap-llm-cli.py --help
```

**详细文档**:
- [完整文档](./scripts/README_CHEAP_LLM_CLI.md)
- [快速开始](./scripts/QUICKSTART.md)

---

## 🔧 工具测试

```bash
# 测试 Gemini
在对话中说："测试 Gemini 连接"

# 测试 Codex
在对话中说："测试 Codex 连接"

# 测试 Cheap LLM
在对话中说："测试 Cheap LLM"
```

---

## 📊 模型自动选择

Claude 会根据任务自动选择最合适的模型：

| 任务类型 | 自动使用 |
|---------|---------|
| 数学证明、算法设计 | Claude Sonnet（你）|
| 文献搜索、知识查询 | Gemini |
| 代码审查、性能优化 | Codex |
| 简单命令、格式转换 | Haiku |
| 批量文本、重复工作 | Cheap LLM |

**你无需手动指定工具，Claude 会自动判断！**

---

**参考**: [AI_WORK_RULES.md](~/.claude/AI_WORK_RULES.md)
