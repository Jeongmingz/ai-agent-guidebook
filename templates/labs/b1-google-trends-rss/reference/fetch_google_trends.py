#!/usr/bin/env python3
"""
[Lab B1 참고 정답] 구글 트렌드 한국 급상승 검색어 공개 RSS 수집기
- 검증 범위: 실제 라이브 호출 검증 대상 (API 키 불필요)
- 주의: trends.google.com/trending/rss는 비공식 공개 피드이므로 주소·XML 구조가 변경될 수 있습니다.
"""

from __future__ import annotations

import argparse
import datetime
import sys
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

HT_NS = {"ht": "https://trends.google.com/trending/rss"}


def fetch_trends(geo: str = "KR", limit: int = 15, timeout: int = 15) -> list[dict[str, str]]:
    url = f"https://trends.google.com/trending/rss?geo={geo}"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (AI-Agent-Guidebook-Lab)"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            xml_bytes = resp.read()
    except urllib.error.URLError as exc:
        raise RuntimeError(
            f"구글 트렌드 RSS 호출 실패 ({exc}). 사내망 방화벽/프록시 또는 네트워크 상태를 확인하세요."
        ) from exc

    root = ET.fromstring(xml_bytes)
    items = root.findall("./channel/item")
    rows: list[dict[str, str]] = []
    for idx, item in enumerate(items[:limit], start=1):
        title = (item.findtext("title") or "").strip()
        traffic = (item.findtext("ht:approx_traffic", default="", namespaces=HT_NS) or "").strip()
        pub_date = (item.findtext("pubDate") or "").strip()
        news = item.find("ht:news_item", HT_NS)
        news_title = ""
        news_url = ""
        if news is not None:
            news_title = (news.findtext("ht:news_item_title", default="", namespaces=HT_NS) or "").strip()
            news_url = (news.findtext("ht:news_item_url", default="", namespaces=HT_NS) or "").strip()
        rows.append(
            {
                "rank": str(idx),
                "keyword": title,
                "traffic": traffic or "-",
                "pub_date": pub_date,
                "news_title": news_title or "-",
                "news_url": news_url,
            }
        )
    return rows


def render_markdown(rows: list[dict[str, str]], geo: str) -> str:
    today = datetime.date.today().isoformat()
    lines = [
        f"# {today} 구글 트렌드 급상승 검색어 브리핑 ({geo})",
        "",
        f"> 출처: `https://trends.google.com/trending/rss?geo={geo}` (비공식 공개 RSS · 총 {len(rows)}건 수집)",
        "",
        "| 순위 | 급상승 키워드 | 추정 검색량 | 대표 관련 뉴스 |",
        "| :---: | :--- | :---: | :--- |",
    ]
    for r in rows:
        news_cell = f"[{r['news_title']}]({r['news_url']})" if r["news_url"] else r["news_title"]
        lines.append(f"| {r['rank']} | **{r['keyword']}** | {r['traffic']} | {news_cell} |")
    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description="구글 트렌드 공개 RSS 브리핑 생성기")
    parser.add_argument("--geo", default="KR", help="국가 코드 (기본: KR)")
    parser.add_argument("--limit", type=int, default=15, help="수집할 상위 키워드 수")
    parser.add_argument("--out", default="", help="저장할 마크다운 파일 경로 (미지정 시 표준 출력)")
    args = parser.parse_args()

    rows = fetch_trends(geo=args.geo, limit=args.limit)
    md = render_markdown(rows, geo=args.geo)
    if args.out:
        out_path = Path(args.out)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(md, encoding="utf-8")
        print(f"[DONE] 저장 완료: {out_path} ({len(rows)}건)")
    else:
        print(md)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
