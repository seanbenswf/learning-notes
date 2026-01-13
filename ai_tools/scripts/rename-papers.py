#!/usr/bin/env python3
"""
文献重命名工具
统一文献文件命名格式：作者_年份_关键词.扩展名
"""

import os
import re
import json
import shutil
from pathlib import Path
from typing import Dict, List, Tuple, Optional

class PaperRenamer:
    """文献重命名器"""

    def __init__(self, papers_dir: str):
        self.papers_dir = Path(papers_dir)
        self.articles_dir = self.papers_dir / "articles"
        self.cards_dir = self.papers_dir / "cards"
        self.index_file = self.papers_dir / "INDEX.md"
        self.rename_map = {}

    def extract_card_info(self, card_path: Path) -> Optional[Dict]:
        """从卡片文件中提取作者、年份、标题等信息"""
        try:
            with open(card_path, 'r', encoding='utf-8') as f:
                content = f.read()

            info = {
                'title': None,
                'authors': [],
                'year': None,
                'type': 'article'  # article, slide, book
            }

            # 提取标题
            title_match = re.search(r'\*\*标题[：:]\*\*\s*(.+?)(?:\n|$)', content)
            if title_match:
                info['title'] = title_match.group(1).strip()

            # 提取作者
            authors_match = re.search(r'\*\*作者[：:\s]*(?:\(Authors?\))?[：:]*\*\*\s*(.+?)(?:\n|$)', content)
            if authors_match:
                authors_str = authors_match.group(1).strip()
                # 处理多种作者分隔符（包括 AND）
                authors = re.split(r'[,，、]|\band\b|\bAND\b', authors_str)
                info['authors'] = [a.strip() for a in authors if a.strip()]

            # 提取年份 - 优先从发表信息中提取
            pub_info_match = re.search(r'\*\*发表信息[：:\s]*(?:\(Publication Info\))?[：:]*\*\*\s*(.+?)(?:\n|$)', content)
            if pub_info_match:
                pub_info = pub_info_match.group(1)
                # 从发表信息中提取年份（优先）
                year_match = re.search(r'\b(19\d{2}|20[0-3]\d)\b', pub_info)
                if year_match:
                    info['year'] = year_match.group(1)

            # 如果发表信息中没有找到，再在前500字符中查找
            if not info['year']:
                year_match = re.search(r'\b(19\d{2}|20[0-3]\d)\b', content[:500])
                if year_match:
                    info['year'] = year_match.group(1)

            # 判断类型
            if 'slide' in card_path.stem.lower() or 'Slide' in content[:200]:
                info['type'] = 'slide'
            elif 'book' in card_path.stem.lower() or 'Book' in content[:200]:
                info['type'] = 'book'

            return info

        except Exception as e:
            print(f"Error reading {card_path}: {e}")
            return None

    def extract_last_name(self, full_name: str) -> str:
        """提取姓氏（最后一个单词）"""
        # 移除常见的学术头衔
        name = re.sub(r'\b(Dr\.|Prof\.|Ph\.D\.)\b', '', full_name)
        # 分割并取最后一个单词
        parts = name.strip().split()
        if parts:
            return parts[-1].lower()
        return full_name.lower()

    def generate_keyword(self, title: str) -> str:
        """从标题中提取关键词"""
        if not title:
            return "paper"

        # 转小写
        title_lower = title.lower()

        # 关键词优先级列表
        priority_keywords = [
            'legendre', 'golay', 'hadamard', 'turyn', 'quaternary',
            'cyclic', 'periodic', 'complementary', 'sequence', 'pair',
            'matrix', 'construction', 'algorithm', 'search'
        ]

        # 查找优先关键词
        for keyword in priority_keywords:
            if keyword in title_lower:
                return keyword

        # 如果没有找到，提取第一个有意义的词
        words = re.findall(r'\b[a-z]{4,}\b', title_lower)
        if words:
            return words[0]

        return "paper"

    def generate_new_filename(self, info: Dict, old_filename: str) -> str:
        """根据信息生成新文件名"""
        # 获取扩展名
        ext = Path(old_filename).suffix

        # 处理作者
        authors = info.get('authors', [])
        if not authors:
            author_part = "unknown"
        elif len(authors) == 1:
            author_part = self.extract_last_name(authors[0])
        elif len(authors) == 2:
            author_part = f"{self.extract_last_name(authors[0])}_{self.extract_last_name(authors[1])}"
        else:
            author_part = f"{self.extract_last_name(authors[0])}_etal"

        # 处理年份
        year = info.get('year', 'unknown')

        # 处理类型和关键词
        file_type = info.get('type', 'article')
        if file_type == 'slide':
            keyword = 'slide'
        elif file_type == 'book':
            keyword = 'book'
        else:
            keyword = self.generate_keyword(info.get('title', ''))

        # 组合文件名
        new_name = f"{author_part}_{year}_{keyword}{ext}"

        return new_name

    def build_rename_map(self) -> Dict:
        """构建重命名映射表"""
        rename_map = {
            'articles': {},
            'cards': {}
        }

        # 遍历所有卡片文件
        for card_file in self.cards_dir.glob("*.md"):
            # 提取信息
            info = self.extract_card_info(card_file)
            if not info:
                print(f"Warning: Could not extract info from {card_file.name}")
                continue

            # 生成新文件名
            new_name = self.generate_new_filename(info, card_file.name)

            # 检查对应的 PDF 是否存在
            old_pdf_name = card_file.stem + ".pdf"
            old_pdf_path = self.articles_dir / old_pdf_name

            if old_pdf_path.exists():
                new_pdf_name = new_name.replace('.md', '.pdf')
                rename_map['articles'][old_pdf_name] = new_pdf_name

            # 添加卡片映射
            rename_map['cards'][card_file.name] = new_name

        return rename_map

    def save_rename_map(self, output_file: str = "rename_map.json"):
        """保存重命名映射表到文件"""
        output_path = self.papers_dir / output_file
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(self.rename_map, f, indent=2, ensure_ascii=False)
        print(f"Rename map saved to: {output_path}")

    def execute_rename(self, dry_run: bool = True):
        """执行文件重命名"""
        if not self.rename_map:
            print("Error: Rename map is empty. Run build_rename_map() first.")
            return

        print(f"\n{'DRY RUN - ' if dry_run else ''}Renaming files...")

        # 重命名 PDF 文件
        for old_name, new_name in self.rename_map.get('articles', {}).items():
            old_path = self.articles_dir / old_name
            new_path = self.articles_dir / new_name

            if old_path.exists():
                print(f"  {old_name} -> {new_name}")
                if not dry_run:
                    old_path.rename(new_path)
            else:
                print(f"  Warning: {old_name} not found")

        # 重命名卡片文件
        for old_name, new_name in self.rename_map.get('cards', {}).items():
            old_path = self.cards_dir / old_name
            new_path = self.cards_dir / new_name

            if old_path.exists():
                print(f"  {old_name} -> {new_name}")
                if not dry_run:
                    old_path.rename(new_path)
            else:
                print(f"  Warning: {old_name} not found")

        if dry_run:
            print("\nDry run completed. Use --execute to perform actual renaming.")
        else:
            print("\nRenaming completed!")

    def update_index(self, dry_run: bool = True):
        """更新 INDEX.md 中的文件链接"""
        if not self.index_file.exists():
            print(f"Warning: {self.index_file} not found")
            return

        # 读取索引文件
        with open(self.index_file, 'r', encoding='utf-8') as f:
            content = f.read()

        original_content = content

        # 替换 articles 链接
        for old_name, new_name in self.rename_map.get('articles', {}).items():
            old_link = f"articles/{old_name}"
            new_link = f"articles/{new_name}"
            content = content.replace(old_link, new_link)

        # 替换 cards 链接
        for old_name, new_name in self.rename_map.get('cards', {}).items():
            old_link = f"cards/{old_name}"
            new_link = f"cards/{new_name}"
            content = content.replace(old_link, new_link)

        if content != original_content:
            if dry_run:
                print("\nINDEX.md would be updated (dry run)")
            else:
                with open(self.index_file, 'w', encoding='utf-8') as f:
                    f.write(content)
                print("\nINDEX.md updated successfully!")
        else:
            print("\nNo changes needed in INDEX.md")


def main():
    """主函数"""
    import argparse

    parser = argparse.ArgumentParser(
        description="文献重命名工具 - 统一文献文件命名格式"
    )
    parser.add_argument(
        "papers_dir",
        help="papers 目录路径"
    )
    parser.add_argument(
        "--execute",
        action="store_true",
        help="执行实际重命名（默认为 dry run）"
    )
    parser.add_argument(
        "--save-map",
        action="store_true",
        help="保存重命名映射表到 JSON 文件"
    )

    args = parser.parse_args()

    # 创建重命名器
    renamer = PaperRenamer(args.papers_dir)

    # 构建重命名映射
    print("Building rename map...")
    renamer.rename_map = renamer.build_rename_map()

    # 显示统计信息
    articles_count = len(renamer.rename_map.get('articles', {}))
    cards_count = len(renamer.rename_map.get('cards', {}))
    print(f"\nFound {articles_count} articles and {cards_count} cards to rename")

    # 保存映射表
    if args.save_map:
        renamer.save_rename_map()

    # 执行重命名
    dry_run = not args.execute
    renamer.execute_rename(dry_run=dry_run)

    # 更新索引
    renamer.update_index(dry_run=dry_run)

    if dry_run:
        print("\n" + "="*60)
        print("This was a DRY RUN. No files were actually renamed.")
        print("To execute the renaming, run with --execute flag")
        print("="*60)


if __name__ == "__main__":
    main()

