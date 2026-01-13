#!/usr/bin/env python3
"""
基于 Cheap LLM 提取的信息执行文献重命名
"""

import json
import sys
from pathlib import Path
from typing import Dict

def generate_filename(info: Dict, extension: str) -> str:
    """根据提取的信息生成文件名"""
    first = info.get('first_author_lastname', 'unknown')
    second = info.get('second_author_lastname')
    has_multiple = info.get('has_multiple_authors', False)
    year = info.get('year', 'unknown')
    keyword = info.get('keyword', 'paper')
    doc_type = info.get('type', 'article')

    # 构建作者部分
    if has_multiple:
        author_part = f"{first}_etal"
    elif second:
        author_part = f"{first}_{second}"
    else:
        author_part = first

    # 幻灯片和书籍的特殊处理
    if doc_type == 'slide':
        keyword = 'slide'
    elif doc_type == 'book':
        keyword = 'book'

    return f"{author_part}_{year}_{keyword}{extension}"

def main():
    if len(sys.argv) != 3:
        print("Usage: apply-rename.py <json_dir> <papers_dir>")
        sys.exit(1)

    json_dir = Path(sys.argv[1])
    papers_dir = Path(sys.argv[2])
    articles_dir = papers_dir / "articles"
    cards_dir = papers_dir / "cards"
    index_file = papers_dir / "INDEX.md"

    # 构建重命名映射
    rename_map = {'articles': {}, 'cards': {}}

    for json_file in json_dir.glob("*.json"):
        with open(json_file, 'r', encoding='utf-8') as f:
            info = json.load(f)

        old_card_name = json_file.stem + ".md"
        old_pdf_name = json_file.stem + ".pdf"

        new_card_name = generate_filename(info, ".md")
        new_pdf_name = generate_filename(info, ".pdf")

        rename_map['cards'][old_card_name] = new_card_name
        if (articles_dir / old_pdf_name).exists():
            rename_map['articles'][old_pdf_name] = new_pdf_name

    # 显示重命名计划
    print(f"\n将重命名 {len(rename_map['articles'])} 个 PDF 和 {len(rename_map['cards'])} 个卡片\n")

    # 执行重命名
    for old_name, new_name in rename_map['articles'].items():
        old_path = articles_dir / old_name
        new_path = articles_dir / new_name
        print(f"  {old_name} -> {new_name}")
        old_path.rename(new_path)

    for old_name, new_name in rename_map['cards'].items():
        old_path = cards_dir / old_name
        new_path = cards_dir / new_name
        print(f"  {old_name} -> {new_name}")
        old_path.rename(new_path)

    # 更新 INDEX.md
    if index_file.exists():
        with open(index_file, 'r', encoding='utf-8') as f:
            content = f.read()

        for old_name, new_name in rename_map['articles'].items():
            content = content.replace(f"articles/{old_name}", f"articles/{new_name}")

        for old_name, new_name in rename_map['cards'].items():
            content = content.replace(f"cards/{old_name}", f"cards/{new_name}")

        with open(index_file, 'w', encoding='utf-8') as f:
            f.write(content)

        print("\n✓ INDEX.md 已更新")

    print("\n✓ 重命名完成！")

if __name__ == "__main__":
    main()
