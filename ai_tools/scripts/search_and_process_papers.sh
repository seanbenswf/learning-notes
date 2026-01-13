#!/bin/bash
# 文献搜索完整工作流示例
# 用法: ./search_and_process_papers.sh

set -e

SCRIPTS_DIR="/Users/weifengshang/learning-notes/ai_tools/scripts"
PROJECT_DIR="/Users/weifengshang/learning-notes/projects/legendre_pair/papers"

echo "=== 文献搜索工作流 ==="
echo ""

# 步骤 1: 搜索文献
echo "步骤 1: 搜索 arXiv 文献..."
python3 "$SCRIPTS_DIR/paper-search-cli.py" \
  "ti:Legendre AND ti:pairs" \
  --category math.CO \
  --year-from 2020 \
  --max-results 20 \
  > "$PROJECT_DIR/search_results.json"

echo "✓ 找到 $(jq length "$PROJECT_DIR/search_results.json") 篇文献"
echo ""

# 步骤 2: 显示搜索结果摘要
echo "步骤 2: 搜索结果摘要"
echo "---"
jq -r '.[] | "- [\(.year)] \(.title) (arXiv:\(.arxiv_id))"' "$PROJECT_DIR/search_results.json"
echo ""

# 步骤 3: 过滤已有文献（手动检查）
echo "步骤 3: 检查是否有新文献..."
echo "提示: 请手动对比 search_results.json 和 INDEX.md 中的文献"
echo ""

# 步骤 4: 下载 PDF（示例）
echo "步骤 4: 下载开放获取的 PDF..."
echo "提示: 使用以下命令下载 PDF:"
echo ""
jq -r '.[] | select(.pdf_url != "") | "wget -O articles/\(.arxiv_id).pdf \(.pdf_url)"' "$PROJECT_DIR/search_results.json" | head -3
echo ""

# 步骤 5: 生成文献卡片（使用 Cheap LLM CLI）
echo "步骤 5: 生成文献卡片..."
echo "提示: 使用 Cheap LLM CLI 批量生成卡片:"
echo ""
echo "jq -r '.[] | \"标题: \\(.title)\\n作者: \\(.authors | join(\", \"))\\n年份: \\(.year)\\n摘要: \\(.abstract)\\n\\n---\\n\"' search_results.json | cheap-llm-cli batch --prompt '为这篇论文生成一个简洁的文献卡片'"
echo ""

echo "=== 工作流完成 ==="
echo "结果文件: $PROJECT_DIR/search_results.json"
