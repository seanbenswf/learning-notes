# 🚀 Cheap LLM CLI - 快速开始

5 分钟上手指南

---

## Step 1: 安装

```bash
cd ~/learning-notes/ai_tools/scripts

# 安装依赖（如果还没安装）
pip install -r requirements.txt
```

---

## Step 2: 运行测试

```bash
# 运行自动测试（需要 OPENAI_API_KEY）
./test_cheap_llm.sh
```

如果测试通过，你就可以开始使用了！

---

## Step 3: 三个典型场景

### 场景 1：提取文献卡片

```bash
# 处理单个 PDF
python3 cheap-llm-cli.py process paper.pdf \
  -t templates/literature_card.txt \
  -o card.md

# 批量处理整个目录
python3 cheap-llm-cli.py batch papers/ cards/ \
  -t templates/literature_card.txt
```

### 场景 2：提取知识卡片（JSON）

```bash
# 提取知识点为 JSON 格式
python3 cheap-llm-cli.py process document.txt \
  -t templates/cards_extraction.txt \
  --json \
  -o cards.json

# 批量提取
python3 cheap-llm-cli.py batch docs/ output/ \
  -t templates/cards_extraction.txt \
  --json
```

### 场景 3：翻译文档

```bash
# 翻译为中文
python3 cheap-llm-cli.py process english_doc.txt \
  -t templates/translate_to_chinese.txt \
  -o chinese_doc.txt

# 批量翻译
python3 cheap-llm-cli.py batch en_docs/ zh_docs/ \
  -t templates/translate_to_chinese.txt
```

---

## Step 4: 自定义模板

创建你自己的提示词模板：

```bash
# 创建模板文件
cat > my_template.txt << 'EOF'
请分析以下文本并提取：
1. 主要观点
2. 关键论据
3. 结论

格式：Markdown

===文本===
{{TEXT}}
EOF

# 使用自定义模板
python3 cheap-llm-cli.py process file.txt -t my_template.txt
```

**核心规则**：用 `{{TEXT}}` 作为占位符，工具会自动替换为文件内容。

---

## 常用命令速查

```bash
# 查看帮助
python3 cheap-llm-cli.py --help

# 创建示例模板
python3 cheap-llm-cli.py template cards -o template.txt

# 处理单个文件（输出到 stdout）
python3 cheap-llm-cli.py process file.txt -t template.txt

# 处理单个文件（保存到文件）
python3 cheap-llm-cli.py process file.txt -t template.txt -o output.txt

# 批量处理
python3 cheap-llm-cli.py batch input_dir/ output_dir/ -t template.txt

# JSON 输出模式
python3 cheap-llm-cli.py process file.txt -t template.txt --json

# 指定模型
python3 cheap-llm-cli.py process file.txt -t template.txt -m gpt-4.1-nano

# 覆盖已存在的文件
python3 cheap-llm-cli.py batch input/ output/ -t template.txt --force
```

---

## 💰 成本估算

| 任务 | 文件数 | 每文件字数 | 模型 | 成本 |
|------|--------|-----------|------|------|
| 文献卡片 | 10 | 5000 | qwen-turbo | ~$0.20 |
| 知识提取 | 50 | 2000 | gpt-5-nano | ~$0.30 |
| 翻译文档 | 20 | 3000 | qwen-turbo | ~$0.25 |

**对比 Sonnet**: 节省 90-95% 成本

---

## ⚠️ 常见问题

**Q: API 调用失败？**
```bash
# 检查环境变量
echo $OPENAI_API_KEY

# 如果未设置
export OPENAI_API_KEY="your-key-here"
```

**Q: PDF 提取失败？**
```bash
# 安装 PyPDF2
pip install PyPDF2

# 测试
python3 -c "import PyPDF2; print('OK')"
```

**Q: 输出不是 JSON？**
- 确保模板中明确要求 JSON 格式
- 使用 `--json` 参数
- 尝试更高质量的模型（-m gpt-4.1-nano）

**Q: 批量处理很慢？**
- 正常！每个文件需要 2-5 秒
- 工具会自动跳过已处理的文件
- 可以中断后继续运行

---

## 📚 进一步学习

- [完整文档](README_CHEAP_LLM_CLI.md)
- [自定义模板示例](templates/)
- [Cheap LLM 配置说明](../cheap_llm_config.md)

---

现在开始处理你的文件吧！ 🎉
