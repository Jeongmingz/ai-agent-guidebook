#!/usr/bin/env python3
"""
[Lab B5 참고 정답 · 심화] 네이버 검색광고 API(/keywordstool) 월간 검색량 조회기
- 검증 범위: 모의 응답(--mock) + HMAC-SHA256 서명 알고리즘(--self-test) 단위 검증 완료
  (실제 API 호출은 본인 광고계정의 키 2개 + 고객번호를 .env에 입력 후 확인 필요)
"""

from __future__ import annotations

import argparse
import base64
import hashlib
import hmac
import json
import os
import time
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


def generate_signature(timestamp: str, method: str, uri: str, secret_key: str) -> str:
    """네이버 검색광고 API 표준 서명: Base64(HMAC-SHA256(f'{timestamp}.{method}.{uri}', secret_key))."""
    message = f"{timestamp}.{method.upper()}.{uri}".encode("utf-8")
    digest = hmac.new(secret_key.encode("utf-8"), message, hashlib.sha256).digest()
    return base64.b64encode(digest).decode("utf-8")


def parse_count(val: object) -> int:
    if isinstance(val, int):
        return val
    s = str(val).strip()
    if s.startswith("<"):
        return 5  # '< 10' 표기 안전 변환
    return int(s.replace(",", "")) if s.isdigit() else 0


def mock_keywords() -> list[dict]:
    return [
        {"relKeyword": "AI에이전트", "monthlyPcQcCnt": 4200, "monthlyMobileQcCnt": 12800, "compIdx": "중간"},
        {"relKeyword": "비개발자업무자동화", "monthlyPcQcCnt": 1850, "monthlyMobileQcCnt": 5100, "compIdx": "낮음"},
        {"relKeyword": "엑셀자동화프로그램", "monthlyPcQcCnt": 6400, "monthlyMobileQcCnt": 8900, "compIdx": "높음"},
        {"relKeyword": "AI스킬만들기", "monthlyPcQcCnt": "< 10", "monthlyMobileQcCnt": 320, "compIdx": "낮음"},
    ]


def fetch_keywords(keywords: str, use_mock: bool) -> list[dict]:
    if use_mock:
        return mock_keywords()

    load_dotenv()
    customer_id = os.getenv("NAVER_SEARCHAD_CUSTOMER_ID", "")
    api_key = os.getenv("NAVER_SEARCHAD_API_KEY", "")
    secret_key = os.getenv("NAVER_SEARCHAD_SECRET_KEY", "")
    if not customer_id or not api_key or not secret_key:
        raise RuntimeError(".env에 검색광고 API 키 2개와 CUSTOMER_ID가 없습니다. 테스트는 --mock으로 실행하세요.")

    uri = "/keywordstool"
    timestamp = str(int(time.time() * 1000))
    signature = generate_signature(timestamp, "GET", uri, secret_key)
    query = urllib.parse.urlencode({"hintKeywords": keywords, "showDetail": "1"})
    url = f"https://api.searchad.naver.com{uri}?{query}"

    req = urllib.request.Request(
        url,
        headers={
            "X-Timestamp": timestamp,
            "X-API-KEY": api_key,
            "X-Customer": customer_id,
            "X-Signature": signature,
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            return json.loads(resp.read().decode("utf-8")).get("keywordList", [])
    except urllib.error.HTTPError as exc:
        raise RuntimeError(f"HTTP {exc.code} 오류: Customer ID, License, Secret Key 및 서명을 확인하세요.") from exc


def run_self_test() -> None:
    expected = base64.b64encode(
        hmac.new(b"test-secret", b"1700000000000.GET./keywordstool", hashlib.sha256).digest()
    ).decode("utf-8")
    actual = generate_signature("1700000000000", "GET", "/keywordstool", "test-secret")
    assert actual == expected, f"HMAC 서명 불일치: {actual} != {expected}"
    assert parse_count("< 10") == 5
    print("[PASS] HMAC-SHA256 서명 및 '< 10' 파싱 단위 검증 통과")


def main() -> int:
    parser = argparse.ArgumentParser(description="네이버 검색광고 월간 검색량 조회기")
    parser.add_argument("--keywords", default="업무자동화,AI에이전트")
    parser.add_argument("--limit", type=int, default=20)
    parser.add_argument("--mock", action="store_true", help="모의 응답으로 출력 검증")
    parser.add_argument("--self-test", action="store_true", help="HMAC-SHA256 서명 단위 테스트 실행")
    args = parser.parse_args()

    if args.self_test:
        run_self_test()

    rows = fetch_keywords(args.keywords, args.mock)
    ranked = sorted(
        rows,
        key=lambda r: parse_count(r.get("monthlyPcQcCnt", 0)) + parse_count(r.get("monthlyMobileQcCnt", 0)),
        reverse=True,
    )[: args.limit]

    mode_label = "모의 응답(--mock)" if args.mock else "실제 네이버 검색광고 API"
    print(f"# 네이버 검색광고 월간 검색량 — `{args.keywords}` ({mode_label})\n")
    print("| 연관 키워드 | 월간 PC | 월간 모바일 | 합계(추정) | 경쟁 정도 |")
    print("| :--- | ---: | ---: | ---: | :---: |")
    for r in ranked:
        pc = parse_count(r.get("monthlyPcQcCnt", 0))
        mo = parse_count(r.get("monthlyMobileQcCnt", 0))
        print(f"| {r['relKeyword']} | {r['monthlyPcQcCnt']} | {r['monthlyMobileQcCnt']} | {pc + mo:,} | {r.get('compIdx', '-')} |")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
