#!/bin/bash
cd /Users/weifengshang/learning-notes/projects/legendre_pair/papers

for pdf in articles/*.pdf; do
  filename=$(basename "$pdf" .pdf)
  card_name="cards/${filename}.md"
  
  # 跳过已有卡片
  if [ -f "$card_name" ]; then
    echo "⊘ 跳过: $filename (卡片已存在)"
    continue
  fi
  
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
  node /tmp/call_gemini.js gemini-2.5-flash \
    /tmp/literature_card_prompt.txt \
    /tmp/current_pdf.txt \
    > "$card_name" 2>/tmp/gemini_error.log
  
  if [ $? -eq 0 ] && [ -s "$card_name" ]; then
    lines=$(wc -l < "$card_name")
    echo "  ✓ 生成: $lines 行"
  else
    echo "  ✗ 失败"
    cat /tmp/gemini_error.log
    rm -f "$card_name"
  fi
  
  rm -f /tmp/current_pdf.txt
  sleep 2  # 避免 API 限流
done
