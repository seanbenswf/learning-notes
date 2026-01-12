#!/bin/bash
# Cheap LLM CLI 快速测试脚本

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
CLI="$SCRIPT_DIR/cheap-llm-cli.py"

echo "=== Cheap LLM CLI 测试 ==="
echo

# 检查环境
echo "→ 检查环境..."
if [ -z "$OPENAI_API_KEY" ]; then
    echo "✗ 错误：OPENAI_API_KEY 未设置"
    exit 1
fi
echo "✓ API 密钥已设置"

# 检查依赖
echo
echo "→ 检查 Python 依赖..."
python3 -c "import requests; import PyPDF2" 2>/dev/null && echo "✓ 依赖已安装" || {
    echo "✗ 缺少依赖，请运行："
    echo "   pip install -r requirements.txt"
    exit 1
}

# 创建测试目录
echo
echo "→ 创建测试环境..."
TEST_DIR=$(mktemp -d)
echo "  测试目录: $TEST_DIR"

# 创建测试文件
cat > "$TEST_DIR/test_input.txt" << 'EOF'
Deep learning is a subset of machine learning that uses neural networks with multiple layers.
It has revolutionized fields such as computer vision, natural language processing, and speech recognition.
The key advantage of deep learning is its ability to automatically learn hierarchical representations of data.
EOF

echo "✓ 测试文件已创建"

# 测试1：生成模板
echo
echo "=== 测试 1：创建模板 ==="
python3 "$CLI" template cards -o "$TEST_DIR/template_cards.txt"
echo "✓ 模板创建成功"

# 测试2：处理单个文件（stdout）
echo
echo "=== 测试 2：处理单个文件（stdout）==="
python3 "$CLI" process "$TEST_DIR/test_input.txt" \
    -t "$TEST_DIR/template_cards.txt" \
    --json \
    > "$TEST_DIR/output.json"

if [ -s "$TEST_DIR/output.json" ]; then
    echo "✓ 处理成功"
    echo "  输出预览："
    head -n 5 "$TEST_DIR/output.json" | sed 's/^/  /'
else
    echo "✗ 处理失败"
    exit 1
fi

# 测试3：批量处理
echo
echo "=== 测试 3：批量处理 ==="
mkdir -p "$TEST_DIR/input" "$TEST_DIR/output"

# 创建多个测试文件
for i in {1..3}; do
    echo "Test file $i: This is sample content for testing." > "$TEST_DIR/input/test$i.txt"
done

python3 "$CLI" batch "$TEST_DIR/input" "$TEST_DIR/output" \
    -t "$TEST_DIR/template_cards.txt" \
    --json

echo "✓ 批量处理完成"
echo "  输出文件:"
ls -1 "$TEST_DIR/output" | sed 's/^/  /'

# 清理
echo
echo "→ 测试完成，清理临时文件..."
rm -rf "$TEST_DIR"

echo
echo "=== ✓ 所有测试通过 ==="
echo
echo "现在可以使用 cheap-llm-cli.py 处理你的文件了！"
echo
echo "示例："
echo "  python3 $CLI process your_file.pdf -t templates/literature_card.txt -o output.md"
