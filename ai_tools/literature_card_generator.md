# 📚 文献卡片生成工具

> 自动从 PDF 文献生成标准化的 Markdown 文献卡片

**最后更新**: 2026-01-12
**状态**: ✅ 已测试可用

---

## 🎯 功能说明

从学术 PDF（论文、书籍、演讲稿）中自动提取文本并生成结构化的文献卡片：
- 基本信息（标题、作者、机构、发表信息）
- 研究对象
- 核心概念
- 主要方法
- 主要结果
- 应用领域
- 关键文献引用
- 标签

---

## 🔑 核心原则

**遵循上下文防火墙规则**：
- PDF 文本**不经过主控 AI 上下文**
- 使用 `PyPDF2` 提取文本 → 临时文件
- 通过 `Gemini API` 直接处理（Bash 调用）
- 生成的卡片直接保存，不读取内容

---

## 📦 依赖工具

### 1. PDF 文本提取
```bash
# 安装 PyPDF2
python3 -m pip install --user PyPDF2
```

### 2. Gemini API 调用脚本
位置: `~/learning-notes/ai_tools/scripts/call_gemini.js`

```javascript
#!/usr/bin/env node
const https = require('https');
const fs = require('fs');

const GEMINI_BASE_URL = process.env.GOOGLE_GEMINI_BASE_URL || 'https://gemini.sssaicode.com/api';
const GEMINI_API_KEY = process.env.GEMINI_API_KEY;

if (!GEMINI_API_KEY) {
  console.error('Error: GEMINI_API_KEY required');
  process.exit(1);
}

const model = process.argv[2] || 'gemini-2.5-flash';
const promptFile = process.argv[3];
const pdfTextFile = process.argv[4];

if (!promptFile || !pdfTextFile) {
  console.error('Usage: node call_gemini.js <model> <prompt_file> <pdf_text_file>');
  process.exit(1);
}

const promptTemplate = fs.readFileSync(promptFile, 'utf8');
const pdfText = fs.readFileSync(pdfTextFile, 'utf8');
const fullPrompt = promptTemplate + '\n\n===PDF内容===\n' + pdfText.substring(0, 30000);

const url = new URL(`${GEMINI_BASE_URL}/v1beta/models/${model}:generateContent`);

const postData = JSON.stringify({
  contents: [{ parts: [{ text: fullPrompt }] }]
});

const options = {
  hostname: url.hostname,
  path: url.pathname + url.search,
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
    'x-goog-api-key': GEMINI_API_KEY,
    'Content-Length': Buffer.byteLength(postData)
  }
};

const req = https.request(options, (res) => {
  let data = '';
  res.on('data', (chunk) => { data += chunk; });
  res.on('end', () => {
    try {
      const result = JSON.parse(data);
      if (result.candidates && result.candidates[0]?.content?.parts) {
        console.log(result.candidates[0].content.parts[0].text);
      } else {
        console.error('Error:', data);
        process.exit(1);
      }
    } catch (e) {
      console.error('Parse error:', e);
      console.error('Response:', data);
      process.exit(1);
    }
  });
});

req.on('error', (e) => {
  console.error('Request error:', e);
  process.exit(1);
});

req.write(postData);
req.end();
```

### 3. Prompt 模板
位置: `~/learning-notes/ai_tools/scripts/literature_card_prompt.txt`

```
请为以下学术文献生成标准的 Markdown 格式文献卡片。

要求：
1. 提取标题、作者、机构、发表信息
2. 概括研究对象和核心概念
3. 总结主要方法和结果
4. 列出应用领域和关键文献
5. 添加相关标签

格式：使用 Markdown，包含以下章节：
# 文献卡片：[标题]
## 1. 基本信息
## 2. 研究对象
## 3. 核心概念
## 4. 主要方法
## 5. 主要结果
## 6. 应用领域
## 7. 关键文献引用
## 8. 标签

请直接输出完整的 Markdown 内容，不要额外解释。
```

---

## 🚀 使用方法

### 单个文件处理

```bash
cd /path/to/papers

# 1. 提取 PDF 文本
python3 << 'EOF'
import PyPDF2
with open("article.pdf", 'rb') as f:
    reader = PyPDF2.PdfReader(f)
    text = "".join(page.extract_text() + "\n" for page in reader.pages)
    with open("/tmp/extracted.txt", "w", encoding="utf-8") as out:
        out.write(text)
print(f"✓ 提取: {len(reader.pages)} 页")
EOF

# 2. 生成卡片
node ~/learning-notes/ai_tools/scripts/call_gemini.js gemini-2.5-flash \
  ~/learning-notes/ai_tools/scripts/literature_card_prompt.txt \
  /tmp/extracted.txt \
  > cards/article_card.md

echo "✓ 卡片已生成: cards/article_card.md"
```

### 批量处理

使用批处理脚本: `~/learning-notes/ai_tools/scripts/batch_generate_cards.sh`

```bash
#!/bin/bash
cd /path/to/papers

for pdf in articles/*.pdf books/*.pdf slides/*.pdf; do
  filename=$(basename "$pdf" .pdf)
  card_name="cards/${filename}.md"

  # 跳过已有卡片
  [ -f "$card_name" ] && echo "⊘ 跳过: $filename" && continue

  echo "→ 处理: $filename"

  # 提取 PDF 文本
  python3 << EOFPY
import PyPDF2, sys
try:
    with open("$pdf", 'rb') as f:
        reader = PyPDF2.PdfReader(f)
        text = "".join(page.extract_text() + "\n" for page in reader.pages)
        with open("/tmp/current_pdf.txt", "w", encoding="utf-8") as out:
            out.write(text)
    print(f"  ✓ 提取: {len(reader.pages)} 页")
except Exception as e:
    print(f"  ✗ 错误: {e}", file=sys.stderr)
    sys.exit(1)
EOFPY

  [ $? -ne 0 ] && continue

  # 调用 Gemini 生成卡片
  node ~/learning-notes/ai_tools/scripts/call_gemini.js gemini-2.5-flash \
    ~/learning-notes/ai_tools/scripts/literature_card_prompt.txt \
    /tmp/current_pdf.txt \
    > "$card_name" 2>/tmp/gemini_error.log

  if [ $? -eq 0 ] && [ -s "$card_name" ]; then
    echo "  ✓ 生成: $(wc -l < "$card_name") 行"
  else
    echo "  ✗ 失败"
    cat /tmp/gemini_error.log
    rm -f "$card_name"
  fi

  rm -f /tmp/current_pdf.txt
  sleep 2  # 避免 API 限流
done
```

---

## 📂 推荐目录结构

```
papers/
├── articles/          # 论文 PDF
│   ├── paper1.pdf
│   └── paper2.pdf
├── books/             # 书籍 PDF
│   └── textbook.pdf
├── slides/            # 演讲稿 PDF
│   └── presentation.pdf
└── cards/             # 生成的卡片
    ├── paper1.md
    ├── paper2.md
    ├── textbook.md
    └── presentation.md
```

---

## 🎨 文件命名规范

**规范化规则**：
- 空格 → 下划线 (`_`)
- 移除特殊字符：`( ) , ; = ≡ λ`
- 压缩连续下划线
- 保持小写（或统一大小写）

**批量重命名脚本**: `~/learning-notes/ai_tools/scripts/normalize_filenames.py`

```python
#!/usr/bin/env python3
import os, re, sys

base_dir = "/path/to/papers"

def normalize_name(name):
    name = name.replace(' ', '_')
    name = re.sub(r'[(),;=≡λ]', '', name)
    name = re.sub(r'_+', '_', name)
    return name.strip('_')

def main():
    renames = []
    for subdir in ['articles', 'books', 'slides', 'cards']:
        dir_path = os.path.join(base_dir, subdir)
        if not os.path.exists(dir_path):
            continue
        for filename in os.listdir(dir_path):
            if not filename.endswith(('.pdf', '.md')):
                continue
            old_path = os.path.join(dir_path, filename)
            if not os.path.isfile(old_path):
                continue
            basename, ext = os.path.splitext(filename)
            normalized = normalize_name(basename)
            if basename != normalized:
                new_path = os.path.join(dir_path, normalized + ext)
                renames.append((old_path, new_path, subdir, filename, normalized + ext))

    if not renames:
        print("✓ 所有文件名已规范化")
        return

    print(f"=== 文件重命名计划 ({len(renames)} 个) ===\n")
    for old, new, subdir, old_name, new_name in renames:
        print(f"[{subdir}] {old_name} → {new_name}")

    if '--execute' in sys.argv:
        print("\n=== 执行重命名 ===")
        for old, new, _, old_name, new_name in renames:
            try:
                os.rename(old, new)
                print(f"✓ {old_name} → {new_name}")
            except Exception as e:
                print(f"✗ {old_name}: {e}")
    else:
        print("\n执行: python3 ~/learning-notes/ai_tools/scripts/normalize_filenames.py --execute")

if __name__ == '__main__':
    main()
```

---

## 🤖 Claude Code 调用方式

在对话中直接说：

```
"请为 papers/ 目录下的文献生成卡片"
```

Claude 会自动：
1. 检查已有卡片
2. 批量处理未处理的 PDF
3. 使用 Gemini 生成卡片（不经过主控上下文）
4. 规范化文件命名
5. 报告生成结果

---

## 📊 示例输出

```
=== 文献统计 ===
Articles:       13 篇
Books:           1 本
Slides:          3 个

=== 卡片统计 ===
总卡片数:       17 个

✓ 覆盖率:  100%
✓ 文件命名: 全部规范化
```

---

## ⚠️ 注意事项

1. **API 限流**：批量处理时建议添加 `sleep 2` 延迟
2. **文本长度**：默认限制 30000 字符（约前 50 页）
3. **特殊字符**：某些数学符号可能提取不完整
4. **书籍处理**：大型书籍建议只提取前 50 页概要
5. **成本控制**：Gemini 2.5 Flash 成本约 $0.00015/次

---

## 🔧 故障排查

### PDF 提取失败
```bash
# 检查 PyPDF2 安装
python3 -c "import PyPDF2; print('OK')"

# 尝试手动提取测试
python3 -c "
import PyPDF2
with open('test.pdf', 'rb') as f:
    reader = PyPDF2.PdfReader(f)
    print(f'Pages: {len(reader.pages)}')
    print(reader.pages[0].extract_text()[:200])
"
```

### Gemini API 失败
```bash
# 检查环境变量
echo $GEMINI_API_KEY

# 测试 API 连接
node ~/learning-notes/ai_tools/scripts/call_gemini.js gemini-2.5-flash \
  <(echo "请输出: Hello") \
  <(echo "测试内容")
```

### 卡片格式异常
- 检查 prompt 模板是否完整
- 增加 PDF 文本长度限制
- 尝试手动调整生成的卡片

---

## 📚 相关文档

- [模型分工策略](./model_division.md) - 了解何时使用 Gemini
- [上下文防火墙规则](~/.claude/AI_WORK_RULES.md) - 核心工作原则
- [AI 工作流配置](./ai_workflow_config.md) - 整体工作流程

---

**创建日期**: 2026-01-12
**已验证项目**: legendre_pair (17/17 文献)
