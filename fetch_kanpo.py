"""
fetch_kanpo.py
官報「会社決算公告」PDF URL 抽出スクリプト（完全版）

fullcontents.html から「会社決算公告」に対応する f.html ページをDOMベースで特定し、
そのページ内の iframe を追跡して最終的な PDF URL を抽出します。

使い方:
  # 特定日
  python fetch_kanpo.py --date 20251120

  # バッチモード（2025/12/25から遡って探す）
  python fetch_kanpo.py --date 20251225 --batch --max-days 30
"""

import requests
from bs4 import BeautifulSoup
import argparse
import json
from typing import List, Dict, Optional
from urllib.parse import urljoin
from datetime import datetime, timedelta

KANPO_BASE = "https://www.kanpo.go.jp"


def _find_settlement_f_html_urls(soup: BeautifulSoup) -> List[str]:
    """
    fullcontents.htmlのBeautifulSoupオブジェクトから「会社決算公告」のf.html相対パスリストを抽出する
    
    HTML構造:
    <a href="20251120g00255/20251120g002550066f.html">
        <span class="text">会社決算公告</span>
        <span class="date">66</span>
    </a>
    """
    f_html_paths = []
    
    # すべての <a> タグを検査
    for a_tag in soup.find_all("a", href=True):
        # <a> タグ内に「会社決算公告」というテキストを持つ <span> が存在するか確認
        span_text = a_tag.find("span", class_="text")
        if span_text and "会社決算公告" in span_text.get_text(strip=True):
            href = a_tag['href']
            # f.html で終わるリンクのみ対象
            if href.endswith('f.html'):
                f_html_paths.append(href)
    
    return sorted(list(set(f_html_paths)))


def _extract_pdf_from_f_html(f_html_url: str) -> Optional[str]:
    """
    f.htmlページのURLからiframeを追跡し、最終的なPDFのURLを抽出する
    """
    try:
        # 1. f.html を取得
        detail_res = requests.get(f_html_url, timeout=10)
        detail_res.raise_for_status()
        detail_soup = BeautifulSoup(detail_res.content, 'html.parser')

        # 2. iframe を探す
        iframe = detail_soup.find('iframe', src=True)
        if not iframe:
            print(f"  -> No iframe found in {f_html_url}")
            return None

        # 3. iframe の中身を取得
        iframe_url = urljoin(f_html_url, iframe['src'])
        iframe_res = requests.get(iframe_url, timeout=10)
        iframe_res.raise_for_status()
        pdf_soup = BeautifulSoup(iframe_res.content, 'html.parser')

        # 4. embed タグから PDF URL を抽出 (src属性が .pdf で終わる)
        embed_tag = pdf_soup.find('embed', src=lambda s: s and s.lower().endswith('.pdf'))
        if embed_tag:
            return urljoin(iframe_url, embed_tag['src'])
        else:
            print(f"  -> No PDF embed found in iframe at {iframe_url}")

    except requests.RequestException as e:
        print(f"  -> Error accessing {f_html_url}: {e}")

    return None


def fetch_kessan_pdf_urls(date: str) -> List[Dict[str, str]]:
    """
    指定日の官報から「会社決算公告」のPDF URLをすべて収集する
    
    Args:
        date: YYYYMMDD形式の日付文字列
    
    Returns:
        [{"source_page": "...", "pdf_url": "..."}, ...] のリスト
    """
    # ✅ 修正: /contents/ を削除
    fullcontents_url = f"{KANPO_BASE}/{date}/{date}.fullcontents.html"
    all_pdfs = []

    try:
        res = requests.get(fullcontents_url, timeout=15)
        res.raise_for_status()
        soup = BeautifulSoup(res.content, 'html.parser')
    except requests.RequestException as e:
        print(f"Error fetching {fullcontents_url}: {e}")
        return []

    # 会社決算公告のf.htmlパスを取得
    f_html_paths = _find_settlement_f_html_urls(soup)
    print(f"Found {len(f_html_paths)} settlement announcement pages.")

    # 各f.htmlからPDF URLを抽出
    for path in f_html_paths:
        f_html_url = urljoin(fullcontents_url, path)
        pdf_url = _extract_pdf_from_f_html(f_html_url)

        if pdf_url:
            all_pdfs.append({
                "source_page": f_html_url,
                "pdf_url": pdf_url
            })
            print(f"  ✓ Found PDF: {pdf_url}")

    return all_pdfs


def fetch_pdfs_for_date(date: str) -> dict:
    """
    指定日の官報から「会社決算公告」PDF URLを収集し、結果を辞書形式で返す
    
    Returns:
        {"date": "YYYYMMDD", "count": N, "results": [...]}
    """
    print(f"Starting PDF collection for {date}...")
    pdfs = fetch_kessan_pdf_urls(date)
    return {"date": date, "count": len(pdfs), "results": pdfs}


def batch_search(start_date: str, max_days: int = 30) -> dict:
    """
    start_date から過去に遡り、PDF 1件以上の日を探す
    
    Args:
        start_date: YYYYMMDD形式の開始日
        max_days: 最大遡行日数（デフォルト30日）
    
    Returns:
        最初に見つかった日の結果、または全て0件の場合は最終日の結果
    """
    current = datetime.strptime(start_date, "%Y%m%d")
    result = {"date": start_date, "count": 0, "results": []}
    
    for i in range(max_days):
        date_str = current.strftime("%Y%m%d")
        print(f"\n[{i+1}/{max_days}] Checking {date_str}...")
        
        result = fetch_pdfs_for_date(date_str)
        
        if result["count"] > 0:
            print(f"\n✓ Found {result['count']} PDFs on {date_str}")
            return result
        
        current -= timedelta(days=1)
    
    print(f"\n⚠ No PDFs found in the last {max_days} days.")
    return result


def main():
    parser = argparse.ArgumentParser(
        description="官報から「会社決算公告」のPDF URLを抽出します。",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
使用例:
  # 特定日のPDFを取得
  python fetch_kanpo.py --date 20251120
  
  # 過去30日間を遡って検索
  python fetch_kanpo.py --date 20251225 --batch
  
  # 過去10日間を遡って検索
  python fetch_kanpo.py --date 20251225 --batch --max-days 10
        """
    )
    parser.add_argument("--date", required=True, help="対象の日付 (YYYYMMDD)")
    parser.add_argument("--batch", action="store_true", 
                       help="指定日から過去に遡って検索するバッチモード")
    parser.add_argument("--max-days", type=int, default=30, 
                       help="バッチモードでの最大遡行日数（デフォルト: 30）")
    args = parser.parse_args()

    # 実行
    if args.batch:
        print(f"Batch mode: Searching back from {args.date} for up to {args.max_days} days.")
        result = batch_search(args.date, args.max_days)
    else:
        result = fetch_pdfs_for_date(args.date)

    # 最終結果をJSONで出力
    print("\n" + "="*50)
    print("FINAL RESULT")
    print("="*50)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    print(f"\nCollected {result.get('count', 0)} PDF URLs for date {result.get('date', 'N/A')}.")


if __name__ == "__main__":
    main()