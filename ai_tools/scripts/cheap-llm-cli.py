#!/usr/bin/env python3
"""
Cheap LLM CLI - 基于自定义提示词模板的批处理工具
核心特性：自定义提示词 + 批处理 + 多格式输出
遵循上下文防火墙：主程序不读取内容，只负责调度
"""

import sys
import os
import json
import argparse
from pathlib import Path
import requests
from typing import Optional, Dict, Any

# API 配置
CHEAP_LLM_BASE_URL = "https://openkey.cloud/v1"
CHEAP_LLM_API_KEY = os.getenv("OPENAI_API_KEY")

# 模型配置
MODELS = {
    "qwen-turbo": {"name": "qwen-turbo", "temp": 0.7},
    "gpt-5-nano": {"name": "gpt-5-nano", "temp": None},
    "gpt-4.1-nano": {"name": "gpt-4.1-nano", "temp": 0.7},
}


def detect_language(text: str) -> str:
    """检测文本语言"""
    for char in text[:500]:
        if '\u4e00' <= char <= '\u9fff':
            return "zh"
    return "en"


def call_cheap_llm(prompt: str, model: str = "auto", json_mode: bool = False) -> str:
    """调用 Cheap LLM API"""
    if not CHEAP_LLM_API_KEY:
        print("错误：OPENAI_API_KEY 环境变量未设置", file=sys.stderr)
        sys.exit(1)

    # 自动选择模型
    if model == "auto":
        lang = detect_language(prompt)
        model = "qwen-turbo" if lang == "zh" else "gpt-5-nano"

    if model not in MODELS:
        print(f"错误：未知模型 {model}", file=sys.stderr)
        sys.exit(1)

    model_config = MODELS[model]

    # 构建请求
    payload = {
        "model": model_config["name"],
        "messages": [{"role": "user", "content": prompt}],
    }

    if model_config["temp"] is not None:
        payload["temperature"] = model_config["temp"]

    # JSON 模式
    if json_mode and model != "gpt-5-nano":
        payload["response_format"] = {"type": "json_object"}

    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {CHEAP_LLM_API_KEY}"
    }

    try:
        response = requests.post(
            f"{CHEAP_LLM_BASE_URL}/chat/completions",
            json=payload,
            headers=headers,
            timeout=120
        )
        response.raise_for_status()
        result = response.json()
        return result["choices"][0]["message"]["content"]
    except requests.exceptions.RequestException as e:
        print(f"API 调用失败：{e}", file=sys.stderr)
        if hasattr(e, 'response') and e.response is not None:
            print(f"响应：{e.response.text[:500]}", file=sys.stderr)
        sys.exit(1)


def read_file_content(file_path: Path, max_chars: int = 30000) -> str:
    """读取文件内容（支持 txt, md, pdf）"""
    if not file_path.exists():
        raise FileNotFoundError(f"文件不存在: {file_path}")

    if file_path.suffix.lower() == '.pdf':
        try:
            import PyPDF2
            with open(file_path, 'rb') as f:
                reader = PyPDF2.PdfReader(f)
                text = "".join(page.extract_text() + "\n" for page in reader.pages)
                print(f"  ✓ PDF: {len(reader.pages)} 页", file=sys.stderr)
                return text[:max_chars]
        except ImportError:
            raise ImportError("需要安装 PyPDF2: pip install PyPDF2")
        except Exception as e:
            raise RuntimeError(f"PDF 提取失败: {e}")
    else:
        with open(file_path, 'r', encoding='utf-8') as f:
            return f.read()[:max_chars]


def load_template(template_path: Optional[Path]) -> str:
    """加载提示词模板"""
    if not template_path:
        # 默认模板
        return "Process the following content:\n\n{{TEXT}}"

    if not template_path.exists():
        raise FileNotFoundError(f"模板文件不存在: {template_path}")

    with open(template_path, 'r', encoding='utf-8') as f:
        return f.read()


def process_single_file(
    file_path: Path,
    template: str,
    model: str,
    json_mode: bool,
    max_chars: int
) -> str:
    """处理单个文件"""
    # 读取文件内容
    content = read_file_content(file_path, max_chars=max_chars)

    # 应用模板
    prompt = template.replace("{{TEXT}}", content)

    # 调用 LLM
    result = call_cheap_llm(prompt, model=model, json_mode=json_mode)

    return result


def cmd_process(args):
    """处理单个文件"""
    file_path = Path(args.input)
    template_path = Path(args.template) if args.template else None

    print(f"→ 输入: {file_path}", file=sys.stderr)
    print(f"→ 模板: {template_path or '默认'}", file=sys.stderr)
    print(f"→ 模型: {args.model}", file=sys.stderr)

    try:
        # 加载模板
        template = load_template(template_path)

        # 处理文件
        result = process_single_file(
            file_path,
            template,
            args.model,
            args.json,
            args.max_chars
        )

        # 输出结果
        if args.output:
            output_path = Path(args.output)
            output_path.parent.mkdir(parents=True, exist_ok=True)
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(result)
            print(f"✓ 保存到: {output_path}", file=sys.stderr)
        else:
            print(result)

    except Exception as e:
        print(f"✗ 处理失败: {e}", file=sys.stderr)
        sys.exit(1)


def cmd_batch(args):
    """批量处理"""
    input_dir = Path(args.input_dir)
    output_dir = Path(args.output_dir)
    template_path = Path(args.template) if args.template else None

    if not input_dir.exists():
        print(f"错误：输入目录不存在 {input_dir}", file=sys.stderr)
        sys.exit(1)

    output_dir.mkdir(parents=True, exist_ok=True)

    # 加载模板
    try:
        template = load_template(template_path)
    except Exception as e:
        print(f"模板加载失败: {e}", file=sys.stderr)
        sys.exit(1)

    # 查找所有文件
    patterns = ['*.txt', '*.md', '*.pdf']
    if args.pattern:
        patterns = [args.pattern]

    files = []
    for pattern in patterns:
        files.extend(input_dir.glob(pattern))

    if not files:
        print(f"警告：未找到任何文件", file=sys.stderr)
        return

    print(f"\n=== 批量处理 ({len(files)} 个文件) ===\n", file=sys.stderr)

    success = 0
    failed = 0
    skipped = 0

    for file_path in sorted(files):
        # 确定输出路径
        if args.json:
            output_path = output_dir / f"{file_path.stem}.json"
        else:
            output_path = output_dir / f"{file_path.stem}_out{file_path.suffix}"

        # 跳过已存在的文件
        if output_path.exists() and not args.force:
            print(f"⊘ 跳过: {file_path.name}", file=sys.stderr)
            skipped += 1
            continue

        print(f"→ 处理: {file_path.name}", file=sys.stderr)

        try:
            result = process_single_file(
                file_path,
                template,
                args.model,
                args.json,
                args.max_chars
            )

            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(result)

            print(f"  ✓ 完成 → {output_path.name}", file=sys.stderr)
            success += 1

        except Exception as e:
            print(f"  ✗ 失败: {e}", file=sys.stderr)
            failed += 1
            continue

    print(f"\n=== 批量处理完成 ===", file=sys.stderr)
    print(f"成功: {success} | 失败: {failed} | 跳过: {skipped}", file=sys.stderr)


def cmd_create_template(args):
    """创建示例模板"""
    templates = {
        "cards": """You are a research assistant.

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
{{TEXT}}""",

        "literature_card": """请为以下学术文献生成标准的 Markdown 格式文献卡片。

要求：
1. 提取标题、作者、机构、发表信息
2. 概括研究对象和核心概念
3. 总结主要方法和结果
4. 列出应用领域和关键文献
5. 添加相关标签

格式：
# 文献卡片：[标题]

## 1. 基本信息
- 标题：
- 作者：
- 机构：
- 发表：

## 2. 研究对象
（简述）

## 3. 核心概念
（简述）

## 4. 主要方法
（简述）

## 5. 主要结果
（简述）

## 6. 应用领域
（列举）

## 7. 关键文献引用
（列举）

## 8. 标签
`#tag1` `#tag2`

===文献内容===
{{TEXT}}""",

        "translate_zh": """请将以下内容翻译成中文。

要求：
1. 准确传达原文意思
2. 使用流畅的中文表达
3. 保留专业术语的准确性
4. 保持原文格式结构

请直接输出翻译结果。

===原文===
{{TEXT}}""",

        "summarize": """请总结以下内容的核心要点。

要求：
1. 提取3-5个核心要点
2. 保持准确性和完整性
3. 使用简洁清晰的语言
4. 保留关键细节

格式：
## 核心要点
- 要点1
- 要点2
- 要点3

===原文===
{{TEXT}}""",
    }

    if args.type not in templates:
        print(f"错误：未知模板类型 {args.type}", file=sys.stderr)
        print(f"可用类型：{list(templates.keys())}", file=sys.stderr)
        sys.exit(1)

    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(templates[args.type])

    print(f"✓ 模板已创建: {output_path}", file=sys.stderr)
    print(f"\n模板内容预览：", file=sys.stderr)
    print("=" * 60, file=sys.stderr)
    print(templates[args.type][:300] + "...", file=sys.stderr)
    print("=" * 60, file=sys.stderr)


def main():
    parser = argparse.ArgumentParser(
        description="Cheap LLM CLI - 基于自定义提示词的批处理工具",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例：

1. 使用自定义模板处理单个文件：
   cheap-llm-cli.py process paper.txt -t prompt_cards.txt -o cards.json --json

2. 批量处理目录：
   cheap-llm-cli.py batch papers/ output/ -t prompt_cards.txt --json

3. 创建示例模板：
   cheap-llm-cli.py template cards -o prompt_cards.txt

4. 翻译文档：
   cheap-llm-cli.py process doc.txt -t prompt_translate.txt -o translated.txt

模型选择：
  auto        - 自动检测（中文→qwen-turbo，英文→gpt-5-nano）
  qwen-turbo  - 中文任务（$0.00048/1K input）
  gpt-5-nano  - 英文任务（$0.0006/1K input）
  gpt-4.1-nano - 高质量任务（$0.0012/1K input）
        """
    )

    parser.add_argument('--model', '-m', default='auto',
                       choices=['auto', 'qwen-turbo', 'gpt-5-nano', 'gpt-4.1-nano'],
                       help='模型选择（默认：auto）')

    subparsers = parser.add_subparsers(dest='command', help='子命令')

    # process 子命令
    process_parser = subparsers.add_parser('process', help='处理单个文件')
    process_parser.add_argument('input', help='输入文件')
    process_parser.add_argument('-t', '--template', help='提示词模板文件')
    process_parser.add_argument('-o', '--output', help='输出文件（默认：stdout）')
    process_parser.add_argument('--json', action='store_true', help='JSON 输出模式')
    process_parser.add_argument('--max-chars', type=int, default=30000,
                               help='最大字符数（默认：30000）')

    # batch 子命令
    batch_parser = subparsers.add_parser('batch', help='批量处理')
    batch_parser.add_argument('input_dir', help='输入目录')
    batch_parser.add_argument('output_dir', help='输出目录')
    batch_parser.add_argument('-t', '--template', help='提示词模板文件')
    batch_parser.add_argument('--pattern', help='文件匹配模式（如 *.pdf）')
    batch_parser.add_argument('--json', action='store_true', help='JSON 输出模式')
    batch_parser.add_argument('--force', action='store_true', help='覆盖已存在文件')
    batch_parser.add_argument('--max-chars', type=int, default=30000,
                             help='最大字符数（默认：30000）')

    # template 子命令
    template_parser = subparsers.add_parser('template', help='创建示例模板')
    template_parser.add_argument('type',
                                choices=['cards', 'literature_card', 'translate_zh', 'summarize'],
                                help='模板类型')
    template_parser.add_argument('-o', '--output', required=True, help='输出文件')

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        sys.exit(1)

    # 路由到命令
    cmd_map = {
        'process': cmd_process,
        'batch': cmd_batch,
        'template': cmd_create_template,
    }

    cmd_map[args.command](args)


if __name__ == '__main__':
    main()
