#!/usr/bin/env python3
"""
文献搜索 CLI 工具
支持多个数据库：arXiv, Semantic Scholar, CrossRef, zbMATH
"""
import argparse
import json
import sys
from typing import List, Dict, Optional

# ============================================================================
# arXiv 搜索
# ============================================================================

def search_arxiv(query: str, max_results: int = 20, year_from: Optional[int] = None,
                 category: Optional[str] = None) -> List[Dict]:
    """搜索 arXiv 数据库"""
    try:
        import arxiv
    except ImportError:
        print("错误：需要安装 arxiv 库: pip install arxiv", file=sys.stderr)
        sys.exit(1)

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

# ============================================================================
# Semantic Scholar 搜索
# ============================================================================

def search_semantic_scholar(query: str, max_results: int = 20,
                            year_from: Optional[int] = None,
                            year_to: Optional[int] = None,
                            fields: Optional[str] = None) -> List[Dict]:
    """搜索 Semantic Scholar 数据库"""
    import requests

    # API 端点
    base_url = "https://api.semanticscholar.org/graph/v1/paper/search"

    # 默认字段
    if not fields:
        fields = "title,authors,year,abstract,url,externalIds,openAccessPdf"

    # 构建参数
    params = {
        "query": query,
        "limit": max_results,
        "fields": fields
    }

    # 添加年份过滤
    if year_from or year_to:
        year_filter = ""
        if year_from:
            year_filter += f"{year_from}-"
        if year_to:
            year_filter += str(year_to)
        else:
            year_filter += "2030"  # 默认上限
        params["year"] = year_filter

    try:
        response = requests.get(base_url, params=params, timeout=30)
        response.raise_for_status()
        data = response.json()
    except requests.exceptions.RequestException as e:
        print(f"API 调用失败: {e}", file=sys.stderr)
        return []

    results = []
    for paper in data.get("data", []):
        # 提取外部 ID
        external_ids = paper.get("externalIds", {})
        arxiv_id = external_ids.get("ArXiv", "")
        doi = external_ids.get("DOI", "")

        # 提取 PDF URL
        pdf_url = ""
        if paper.get("openAccessPdf"):
            pdf_url = paper["openAccessPdf"].get("url", "")

        # 提取作者
        authors = []
        for author in paper.get("authors", []):
            authors.append(author.get("name", ""))

        results.append({
            "source": "semantic_scholar",
            "arxiv_id": arxiv_id,
            "doi": doi,
            "title": paper.get("title", ""),
            "authors": authors,
            "year": paper.get("year", ""),
            "abstract": paper.get("abstract", ""),
            "url": paper.get("url", ""),
            "pdf_url": pdf_url,
            "paperId": paper.get("paperId", "")
        })

    return results
# ============================================================================
# CrossRef 搜索
# ============================================================================

def search_crossref(query: str, max_results: int = 20,
                    year_from: Optional[int] = None,
                    year_to: Optional[int] = None) -> List[Dict]:
    """搜索 CrossRef 数据库"""
    import requests
    
    base_url = "https://api.crossref.org/works"
    
    params = {
        "query": query,
        "rows": max_results,
        "select": "DOI,title,author,published,abstract,URL"
    }
    
    # 添加年份过滤
    filters = []
    if year_from:
        filters.append(f"from-pub-date:{year_from}")
    if year_to:
        filters.append(f"until-pub-date:{year_to}")
    
    if filters:
        params["filter"] = ",".join(filters)
    
    try:
        response = requests.get(base_url, params=params, timeout=30)
        response.raise_for_status()
        data = response.json()
    except requests.exceptions.RequestException as e:
        print(f"API 调用失败: {e}", file=sys.stderr)
        return []
    
    results = []
    for item in data.get("message", {}).get("items", []):
        # 提取作者
        authors = []
        for author in item.get("author", []):
            given = author.get("given", "")
            family = author.get("family", "")
            name = f"{given} {family}".strip()
            if name:
                authors.append(name)
        
        # 提取年份
        year = ""
        published = item.get("published", {})
        if "date-parts" in published and published["date-parts"]:
            year = published["date-parts"][0][0] if published["date-parts"][0] else ""
        
        # 提取标题
        title = ""
        if item.get("title"):
            title = item["title"][0] if isinstance(item["title"], list) else item["title"]
        
        results.append({
            "source": "crossref",
            "doi": item.get("DOI", ""),
            "title": title,
            "authors": authors,
            "year": year,
            "abstract": item.get("abstract", ""),
            "url": item.get("URL", "")
        })
    
    return results


# ============================================================================
# zbMATH 搜索
# ============================================================================

def search_zbmath(query: str, max_results: int = 20) -> List[Dict]:
    """搜索 zbMATH 数据库"""
    import requests
    
    base_url = "https://api.zbmath.org/v1/document/_search"
    
    payload = {
        "query": {
            "query_string": {
                "query": query
            }
        },
        "size": max_results
    }
    
    try:
        response = requests.post(base_url, json=payload, timeout=30)
        response.raise_for_status()
        data = response.json()
    except requests.exceptions.RequestException as e:
        print(f"API 调用失败: {e}", file=sys.stderr)
        return []
    
    results = []
    for hit in data.get("hits", {}).get("hits", []):
        source = hit.get("_source", {})
        
        # 提取作者
        authors = []
        for author in source.get("authors", []):
            authors.append(author.get("name", ""))
        
        results.append({
            "source": "zbmath",
            "zbmath_id": source.get("id", ""),
            "doi": source.get("doi", ""),
            "title": source.get("title", ""),
            "authors": authors,
            "year": source.get("year", ""),
            "abstract": source.get("abstract", ""),
            "url": f"https://zbmath.org/{source.get('id', '')}"
        })
    
    return results


# ============================================================================
# CLI 接口
# ============================================================================

def create_parser():
    """创建命令行参数解析器"""
    parser = argparse.ArgumentParser(
        description="文献搜索 CLI 工具 - 支持多个数据库",
        formatter_class=argparse.RawDescriptionHelpFormatter
    )
    
    subparsers = parser.add_subparsers(dest="source", help="选择数据库")
    
    # arXiv 子命令
    arxiv_parser = subparsers.add_parser("arxiv", help="搜索 arXiv")
    arxiv_parser.add_argument("--query", required=True, help="搜索查询")
    arxiv_parser.add_argument("--max-results", type=int, default=20, help="最大结果数")
    arxiv_parser.add_argument("--year-from", type=int, help="起始年份")
    arxiv_parser.add_argument("--category", help="arXiv 分类 (如 math.CO)")
    arxiv_parser.add_argument("--output", required=True, help="输出 JSON 文件")

    # Semantic Scholar 子命令
    ss_parser = subparsers.add_parser("semantic-scholar", help="搜索 Semantic Scholar")
    ss_parser.add_argument("--query", required=True, help="搜索查询")
    ss_parser.add_argument("--max-results", type=int, default=20, help="最大结果数")
    ss_parser.add_argument("--year-range", help="年份范围 (如 2000-2026)")
    ss_parser.add_argument("--fields", help="返回字段 (逗号分隔)")
    ss_parser.add_argument("--output", required=True, help="输出 JSON 文件")
    
    # CrossRef 子命令
    cr_parser = subparsers.add_parser("crossref", help="搜索 CrossRef")
    cr_parser.add_argument("--query", required=True, help="搜索查询")
    cr_parser.add_argument("--max-results", type=int, default=20, help="最大结果数")
    cr_parser.add_argument("--year-range", help="年份范围 (如 2000-2026)")
    cr_parser.add_argument("--output", required=True, help="输出 JSON 文件")
    
    # zbMATH 子命令
    zbmath_parser = subparsers.add_parser("zbmath", help="搜索 zbMATH")
    zbmath_parser.add_argument("--query", required=True, help="搜索查询")
    zbmath_parser.add_argument("--max-results", type=int, default=20, help="最大结果数")
    zbmath_parser.add_argument("--output", required=True, help="输出 JSON 文件")
    
    return parser


def main():
    """主函数"""
    parser = create_parser()
    args = parser.parse_args()
    
    if not args.source:
        parser.print_help()
        sys.exit(1)
    
    results = []
    
    # 根据子命令调用相应的搜索函数
    if args.source == "arxiv":
        results = search_arxiv(
            query=args.query,
            max_results=args.max_results,
            year_from=args.year_from,
            category=args.category
        )
    
    elif args.source == "semantic-scholar":
        year_from, year_to = None, None
        if args.year_range:
            parts = args.year_range.split("-")
            year_from = int(parts[0]) if parts[0] else None
            year_to = int(parts[1]) if len(parts) > 1 and parts[1] else None
        
        results = search_semantic_scholar(
            query=args.query,
            max_results=args.max_results,
            year_from=year_from,
            year_to=year_to,
            fields=args.fields
        )
    
    elif args.source == "crossref":
        year_from, year_to = None, None
        if args.year_range:
            parts = args.year_range.split("-")
            year_from = int(parts[0]) if parts[0] else None
            year_to = int(parts[1]) if len(parts) > 1 and parts[1] else None
        
        results = search_crossref(
            query=args.query,
            max_results=args.max_results,
            year_from=year_from,
            year_to=year_to
        )
    
    elif args.source == "zbmath":
        results = search_zbmath(
            query=args.query,
            max_results=args.max_results
        )
    
    # 保存结果
    with open(args.output, 'w', encoding='utf-8') as f:
        json.dump(results, f, ensure_ascii=False, indent=2)
    
    print(f"✓ 找到 {len(results)} 篇文献")
    print(f"✓ 结果已保存到: {args.output}")

if __name__ == "__main__":
    main()
