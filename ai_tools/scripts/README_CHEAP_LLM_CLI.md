# 💸 Cheap LLM CLI 使用指南

> 基于自定义提示词模板的批处理工具

---

## 🎯 核心特性

- ✅ **自定义提示词模板**：用 `{{TEXT}}` 占位符注入文件内容
- ✅ **批量处理能力**：一键处理整个目录
- ✅ **多格式支持**：TXT、Markdown、PDF
- ✅ **JSON 输出模式**：结构化数据提取
- ✅ **自动模型选择**：中文用 qwen-turbo，英文用 gpt-5-nano
- ✅ **成本极低**：比 Sonnet 便宜 90-95%

---

## 📦 安装

```bash
cd ~/learning-notes/ai_tools/scripts

# 安装依赖
pip install -r requirements.txt

# 验证安装
python3 cheap-llm-cli.py --help
```

---

## 🚀 快速开始

### 1. 创建提示词模板

```bash
# 创建知识卡片提取模板
python3 cheap-llm-cli.py template cards -o prompt_cards.txt

# 创建文献卡片模板
python3 cheap-llm-cli.py template literature_card -o prompt_literature.txt

# 创建翻译模板
python3 cheap-llm-cli.py template translate_zh -o prompt_translate.txt
```

### 2. 处理单个文件

```bash
# 使用自定义模板处理
python3 cheap-llm-cli.py process paper.txt \
  -t prompt_cards.txt \
  -o cards.json \
  --json

# 翻译文档
python3 cheap-llm-cli.py process document.txt \
  -t prompt_translate.txt \
  -o translated.txt

# 直接输出到 stdout
python3 cheap-llm-cli.py process article.md -t prompt_cards.txt
```

### 3. 批量处理

```bash
# 批量生成文献卡片
python3 cheap-llm-cli.py batch papers/ output/ \
  -t prompt_literature.txt

# 批量提取知识卡片（JSON 模式）
python3 cheap-llm-cli.py batch docs/ cards/ \
  -t prompt_cards.txt \
  --json

# 只处理 PDF 文件
python3 cheap-llm-cli.py batch papers/ output/ \
  -t prompt_literature.txt \
  --pattern "*.pdf"

# 覆盖已存在的文件
python3 cheap-llm-cli.py batch papers/ output/ \
  -t prompt_literature.txt \
  --force
```

---

## 📝 提示词模板格式

模板使用 `{{TEXT}}` 作为占位符，运行时会被替换为文件内容。

### 示例1：知识卡片提取（JSON）

```text
You are a research assistant.

Given the following academic text, extract atomic knowledge cards.

Rules:
- One card = one claim or method
- Output valid JSON array
- Each card must have:
  - title: brief descriptive title
  - content: detailed explanation
  - keywords: list of relevant keywords

Format:
{
  "cards": [
    {
      "title": "...",
      "content": "...",
      "keywords": ["...", "..."]
    }
  ]
}

Text:
{{TEXT}}
```

### 示例2：文献卡片（Markdown）

```text
请为以下学术文献生成标准的 Markdown 格式文献卡片。

格式：
# 文献卡片：[标题]
## 1. 基本信息
## 2. 研究对象
## 3. 核心概念
...

===文献内容===
{{TEXT}}
```

### 示例3：自定义任务

```text
请分析以下文本，提取：
1. 主要论点（3-5个）
2. 支撑证据
3. 作者立场

输出格式：Markdown

===文本===
{{TEXT}}
```

---

## 🤖 模型选择

| 模型 | 适用场景 | 成本 |
|------|---------|------|
| `auto` (默认) | 自动检测语言 | - |
| `qwen-turbo` | 中文文本处理 | $0.00048/1K input |
| `gpt-5-nano` | 英文简单任务 | $0.0006/1K input |
| `gpt-4.1-nano` | 需要更高质量 | $0.0012/1K input |

```bash
# 手动指定模型
python3 cheap-llm-cli.py process file.txt \
  -t template.txt \
  -m gpt-4.1-nano
```

---

## 💡 使用技巧

### 1. JSON 输出模式

适合提取结构化数据（如知识卡片、实体列表）：

```bash
python3 cheap-llm-cli.py process paper.pdf \
  -t prompt_cards.txt \
  --json \
  -o cards.json
```

提示词中需要明确要求 JSON 格式输出。

### 2. 处理大文件

默认只读取前 30000 字符，可以调整：

```bash
python3 cheap-llm-cli.py process large_book.pdf \
  -t template.txt \
  --max-chars 50000
```

### 3. 批量处理后过滤

```bash
# 批量处理
python3 cheap-llm-cli.py batch papers/ output/ -t template.txt

# 检查输出
ls -lh output/

# 查看某个结果
cat output/paper1_out.txt
```

### 4. 跳过已处理文件

默认会跳过已存在的输出文件，避免重复处理和浪费成本：

```bash
# 第一次运行：处理所有文件
python3 cheap-llm-cli.py batch papers/ output/ -t template.txt

# 添加新文件后再次运行：只处理新文件
python3 cheap-llm-cli.py batch papers/ output/ -t template.txt
```

---

## 📂 推荐目录结构

```
project/
├── papers/              # 输入文件
│   ├── paper1.pdf
│   ├── paper2.txt
│   └── paper3.md
├── templates/           # 提示词模板
│   ├── cards.txt
│   ├── literature.txt
│   └── summarize.txt
└── output/              # 输出结果
    ├── paper1_out.json
    ├── paper2_out.json
    └── paper3_out.json
```

---

## 🎨 典型工作流

### 工作流1：文献卡片生成

```bash
# 1. 创建模板
python3 cheap-llm-cli.py template literature_card -o template_lit.txt

# 2. 测试单个文件
python3 cheap-llm-cli.py process test.pdf -t template_lit.txt

# 3. 调整模板（如果需要）
vim template_lit.txt

# 4. 批量处理
python3 cheap-llm-cli.py batch papers/ cards/ -t template_lit.txt

# 5. 查看结果
ls cards/
```

### 工作流2：知识卡片提取

```bash
# 1. 创建知识卡片模板
python3 cheap-llm-cli.py template cards -o template_cards.txt

# 2. 批量提取（JSON 格式）
python3 cheap-llm-cli.py batch docs/ output/ \
  -t template_cards.txt \
  --json

# 3. 后处理（可选）
python3 << 'EOF'
import json
from pathlib import Path

all_cards = []
for file in Path("output").glob("*.json"):
    with open(file) as f:
        data = json.load(f)
        all_cards.extend(data.get("cards", []))

with open("all_cards.json", "w") as f:
    json.dump({"cards": all_cards}, f, indent=2, ensure_ascii=False)

print(f"✓ 合并了 {len(all_cards)} 张卡片")
EOF
```

---

## ⚠️ 注意事项

1. **API 密钥**：确保设置了 `OPENAI_API_KEY` 环境变量
2. **文本长度**：默认限制 30000 字符（约前 50 页）
3. **成本控制**：批量处理前建议先测试单个文件
4. **JSON 模式**：需要在提示词中明确要求 JSON 输出
5. **PDF 质量**：扫描版 PDF 可能提取效果不佳

---

## 🔧 故障排查

### 问题1：API 调用失败

```bash
# 检查环境变量
echo $OPENAI_API_KEY

# 测试 API 连接
curl -X POST https://openkey.cloud/v1/chat/completions \
  -H "Authorization: Bearer $OPENAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gpt-5-nano",
    "messages": [{"role": "user", "content": "Hello"}]
  }'
```

### 问题2：PDF 提取失败

```bash
# 检查 PyPDF2
python3 -c "import PyPDF2; print('OK')"

# 手动测试
python3 << 'EOF'
import PyPDF2
with open("test.pdf", "rb") as f:
    reader = PyPDF2.PdfReader(f)
    print(f"Pages: {len(reader.pages)}")
    print(reader.pages[0].extract_text()[:200])
EOF
```

### 问题3：JSON 解析错误

如果输出不是有效的 JSON：
1. 检查提示词是否明确要求 JSON 格式
2. 尝试使用更高质量的模型（gpt-4.1-nano）
3. 在模板中添加更详细的格式要求

---

## 📊 成本估算

### 示例：批量处理 50 篇论文（每篇 5000 字）

```
总 tokens: ~50K input + ~50K output = 100K tokens

使用 qwen-turbo:
  成本: $0.048 (input) + $0.996 (output) = $1.04

使用 Sonnet:
  成本: ~$10.00

节省: 90%
```

---

## 🔗 相关文档

- [Cheap LLM 配置说明](../cheap_llm_config.md)
- [模型分工策略](../model_division.md)
- [AI 工作规则](~/.claude/AI_WORK_RULES.md)

---

**创建日期**: 2026-01-12
**工具版本**: 1.0
