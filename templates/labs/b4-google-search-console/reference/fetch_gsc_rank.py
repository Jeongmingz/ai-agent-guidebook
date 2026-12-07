#!/usr/bin/env python3
"""
[Lab B4 참고 정답 · 심화] Google Search Console API 자사 SEO 순위 분석기
- 검증 범위: 모의 응답(--mock) + Python 구문 검증 완료
  (실제 호출은 자사 도메인 권한 + 서비스 계정 JSON + `pip install google-auth google-api-python-client` 필요)
"""

from __future__ import annotations

import argparse
import os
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


def mock_rows() -> list[dict]:
    return [
        {"keys": ["ai 에이전트 실무 가이드"], "clicks": 420, "impressions": 5200, "ctr": 0.0808, "position": 3.2},
        {"keys": ["비개발자 업무 자동화"], "clicks": 95, "impressions": 4800, "ctr": 0.0198, "position": 11.4},
        {"keys": ["qoder 사용법"], "clicks": 60, "impressions": 3100, "ctr": 0.0194, "position": 14.7},
        {"keys": ["chatgpt 엑셀 정산"], "clicks": 180, "impressions": 2900, "ctr": 0.0621, "position": 5.8},
    ]


def fetch_gsc(start: str, end: str, limit: int, use_mock: bool) -> list[dict]:
    if use_mock:
        return mock_rows()

    load_dotenv()
    json_path = os.getenv("GSC_SERVICE_ACCOUNT_JSON", "")
    site_url = os.getenv("GSC_SITE_URL", "")
    if not json_path or not site_url or not Path(json_path).exists():
        raise RuntimeError("GSC_SERVICE_ACCOUNT_JSON 파일 또는 GSC_SITE_URL이 없습니다. 테스트는 --mock으로 실행하세요.")

    try:
        from google.oauth2 import service_account  # type: ignore
        from googleapiclient.discovery import build  # type: ignore
    except ImportError as exc:
        raise RuntimeError("실제 호출에는 `pip install google-auth google-api-python-client` 설치가 필요합니다.") from exc

    creds = service_account.Credentials.from_service_account_file(
        json_path,
        scopes=["https://www.googleapis.com/auth/webmasters.readonly"],
    )
    service = build("searchconsole", "v1", credentials=creds)
    body = {"startDate": start, "endDate": end, "dimensions": ["query"], "rowLimit": limit}
    resp = service.searchanalytics().query(siteUrl=site_url, body=body).execute()
    return resp.get("rows", [])


def main() -> int:
    parser = argparse.ArgumentParser(description="Google Search Console SEO 순위 점검기")
    parser.add_argument("--start", default="2026-11-07")
    parser.add_argument("--end", default="2026-12-06")
    parser.add_argument("--limit", type=int, default=30)
    parser.add_argument("--mock", action="store_true", help="모의 응답으로 출력·필터 로직 검증")
    args = parser.parse_args()

    rows = fetch_gsc(args.start, args.end, args.limit, args.mock)
    mode_label = "모의 응답(--mock)" if args.mock else "실제 Google Search Console API"
    print(f"# Google Search Console SEO 순위 리포트 ({args.start} ~ {args.end}, {mode_label})\n")
    print("| 키워드 | 클릭수 | 노출수 | CTR(%) | 평균 순위 | 개선 기회 |")
    print("| :--- | ---: | ---: | ---: | ---: | :---: |")
    for r in rows:
        kw = r["keys"][0]
        pos = r["position"]
        ctr_pct = r["ctr"] * 100
        opportunity = "★ 2페이지 진입 기회" if 8.0 <= pos <= 20.0 and ctr_pct < 3.0 else "-"
        print(f"| {kw} | {r['clicks']:,} | {r['impressions']:,} | {ctr_pct:.2f}% | {pos:.1f} | {opportunity} |")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
