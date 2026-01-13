#!/usr/bin/env python3
"""
文献搜索 CLI 工具 - arXiv 版本
"""
import arxiv
import json
import sys

def search_arxiv(query, max_results=20, year_from=None, category=None):
    """搜索 arXiv 数据库"""
    results = []

    # 如果指定了分类，添加到查询中
    if category:
        query = f"cat:{category} AND ({query})"

    search = arxiv.Search(
        query=query,
        max_results=max_results,
        sort_by=arxiv.SortCriterion.SubmittedDate
    )

    for paper in search.results():
        year = paper.published.year
        if year_from and year < year_from:
            continue

        results.append({
            "source": "arxiv",
            "arxiv_id": paper.entry_id.split('/')[-1],
            "doi": paper.doi or "",
            "title": paper.title,
            "authors": [author.name for author in paper.authors],
            "year": year,
            "abstract": paper.summary,
            "url": paper.entry_id,
            "pdf_url": paper.pdf_url
        })

    return results

def main():
    if len(sys.argv) < 2:
        print("用法: python3 paper-search-cli.py <query> [options]")
        print("\n选项:")
        print("  --year-from YYYY   - 只返回该年份之后的论文")
        print("  --max-results N    - 最多返回 N 篇论文 (默认 20)")
        print("  --category CAT     - arXiv 分类过滤")
        print("\n示例:")
        print("  python3 paper-search-cli.py 'ti:Legendre AND ti:pairs' --category math.CO --year-from 2020")
        sys.exit(1)

    query = sys.argv[1]
    year_from = None
    max_results = 20
    category = None

    i = 2
    while i < len(sys.argv):
        if sys.argv[i] == "--year-from" and i + 1 < len(sys.argv):
            year_from = int(sys.argv[i + 1])
            i += 2
        elif sys.argv[i] == "--max-results" and i + 1 < len(sys.argv):
            max_results = int(sys.argv[i + 1])
            i += 2
        elif sys.argv[i] == "--category" and i + 1 < len(sys.argv):
            category = sys.argv[i + 1]
            i += 2
        else:
            i += 1

    results = search_arxiv(query, max_results, year_from, category)
    print(json.dumps(results, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
