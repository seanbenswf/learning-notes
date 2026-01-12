# 文献卡片生成脚本

**完整文档**: [../literature_card_generator.md](../literature_card_generator.md)

---

## 快速使用

### 1. 单个文件
```bash
cd /path/to/papers

# 提取 PDF
python3 << 'EOF'
import PyPDF2
with open("article.pdf", 'rb') as f:
    reader = PyPDF2.PdfReader(f)
    text = "".join(page.extract_text() + "\n" for page in reader.pages)
    with open("/tmp/extracted.txt", "w", encoding="utf-8") as out:
        out.write(text)
EOF

# 生成卡片
node ~/learning-notes/ai_tools/scripts/call_gemini.js \
  gemini-2.5-flash \
  ~/learning-notes/ai_tools/scripts/literature_card_prompt.txt \
  /tmp/extracted.txt \
  > cards/article.md
```

### 2. 批量处理
```bash
cd /path/to/papers
bash ~/learning-notes/ai_tools/scripts/batch_generate_cards.sh
```

### 3. 文件重命名
```bash
cd /path/to/papers
python3 ~/learning-notes/ai_tools/scripts/normalize_filenames.py
python3 ~/learning-notes/ai_tools/scripts/normalize_filenames.py --execute  # 执行
```

---

## 脚本说明

| 脚本 | 功能 |
|------|------|
| `call_gemini.js` | 调用 Gemini API 生成文献卡片 |
| `literature_card_prompt.txt` | 文献卡片生成 prompt 模板 |
| `batch_generate_cards.sh` | 批量处理脚本 |
| `normalize_filenames.py` | 文件名规范化脚本 |

---

**创建日期**: 2026-01-12
