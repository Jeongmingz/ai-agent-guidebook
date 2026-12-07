#!/usr/bin/env python3
"""
[Lab B2 참고 정답] NCP NAVER API HUB 네이버 검색 API(뉴스/블로그/웹문서) 순위 점검기
- 주의: 네이버 쇼핑 검색 API는 2026-07-31 종료 및 NAVER API HUB 이관 제외됨.
- 검증 범위: 모의 응답(--mock) + Python 구문 검증 완료 (실제 API 호출은 본인 NCP 키를 .env에 입력 후 확인 필요)
"""

from __future__ import annotations

import argparse
import html
import json
import os
import re
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path


def load_dotenv(env_path: Path = Path(".env")) -> None:
    if not env_path.exists():
        return
    for raw in env_path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, v = line.split("=", 1)
        os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))


def strip_tags(text: str) -> str:
    return html.unescape(re.sub(r"<[^>]+>", "", text or "")).strip()


def mock_response(keyword: str, brand: str) -> dict:
    return {
        "items": [
            {"title": f"<b>{keyword}</b> 도입 기업 실무 가이드", "link": "https://example.com/1", "pubDate": "2026-12-07"},
            {"title": f"[{brand}] <b>{keyword}</b> 활용 사례 발표", "link": "https://example.com/2", "pubDate": "2026-12-06"},
            {"title": f"2026년 <b>{keyword}</b> 트렌드 총정리", "link": "https://example.com/3", "pubDate": "2026-12-05"},
        ]
    }


def fetch_search(keyword: str, category: str, display: int, use_mock: bool, brand: str) -> dict:
    if use_mock:
        return mock_response(keyword, brand)

    load_dotenv()
    key_id = os.getenv("NCP_API_KEY_ID", "")
    key_secret = os.getenv("NCP_API_KEY", "")
    if not key_id or not key_secret:
        raise RuntimeError(".env에 NCP_API_KEY_ID, NCP_API_KEY가 없습니다. 테스트는 --mock으로 실행하세요.")

    base = os.getenv("NAVER_SEARCH_BASE_URL", "https://naverapihub.apigw.ntruss.com/search/v1").rstrip("/")
    query = urllib.parse.urlencode({"query": keyword, "display": display, "sort": "sim"})
    url = f"{base}/{category}.json?{query}"
    req = urllib.request.Request(
        url,
        headers={
            "X-NCP-APIGW-API-KEY-ID": key_id,
            "X-NCP-APIGW-API-KEY": key_secret,
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        if exc.code == 429:
            raise RuntimeError("HTTP 429: 호출 한도 초과 — 요청 간격을 늘리거나 NCP 콘솔 한도를 확인하세요.") from exc
        raise RuntimeError(f"HTTP {exc.code} 오류: 키/헤더 또는 NAVER API HUB 엔드포인트를 확인하세요.") from exc


def main() -> int:
    parser = argparse.ArgumentParser(description="네이버 검색 API 노출 순위 점검기")
    parser.add_argument("--keyword", default="AI 에이전트")
    parser.add_argument("--category", choices=["news", "blog", "webkr"], default="news")
    parser.add_argument("--brand", default="우리회사")
    parser.add_argument("--display", type=int, default=20)
    parser.add_argument("--mock", action="store_true", help="실제 API 호출 없이 모의 응답으로 동작 검증")
    args = parser.parse_args()

    data = fetch_search(args.keyword, args.category, args.display, args.mock, args.brand)
    items = data.get("items", [])
    hit_ranks = []

    mode_label = "모의 응답(--mock)" if args.mock else "실제 NAVER API HUB"
    print(f"# 네이버 검색({args.category}) 노출 순위 — `{args.keyword}` ({mode_label})\n")
    print("| 순위 | 제목 | 자사 브랜드 포함 | 링크 |")
    print("| :---: | :--- | :---: | :--- |")
    for idx, item in enumerate(items, start=1):
        title = strip_tags(item.get("title", ""))
        matched = args.brand in title
        if matched:
            hit_ranks.append(idx)
        print(f"| {idx} | {title} | {'YES' if matched else '-'} | {item.get('link', '')} |")

    summary = f"{hit_ranks[0]}위 (총 {len(hit_ranks)}건)" if hit_ranks else "상위 결과 내 미노출"
    print(f"\n- **브랜드(`{args.brand}`) 노출 요약**: {summary}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
