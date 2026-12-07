#!/usr/bin/env python3
"""
[Lab B3 참고 정답] NCP NAVER API HUB 데이터랩 검색어 트렌드 비교기
- 검증 범위: 모의 응답(--mock) + Python 구문 검증 완료 (실제 호출은 본인 NCP 키를 .env에 입력 후 확인 필요)
"""

from __future__ import annotations

import argparse
import json
import os
import urllib.error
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


def mock_datalab() -> dict:
    return {
        "results": [
            {
                "title": "자사브랜드",
                "data": [
                    {"period": "2026-09-01", "ratio": 58.2},
                    {"period": "2026-10-01", "ratio": 71.5},
                    {"period": "2026-11-01", "ratio": 86.4},
                    {"period": "2026-12-01", "ratio": 100.0},
                ],
            },
            {
                "title": "경쟁사A",
                "data": [
                    {"period": "2026-09-01", "ratio": 64.0},
                    {"period": "2026-10-01", "ratio": 66.1},
                    {"period": "2026-11-01", "ratio": 62.8},
                    {"period": "2026-12-01", "ratio": 69.3},
                ],
            },
        ]
    }


def fetch_datalab(payload: dict, use_mock: bool) -> dict:
    if use_mock:
        return mock_datalab()

    load_dotenv()
    key_id = os.getenv("NCP_API_KEY_ID", "")
    key_secret = os.getenv("NCP_API_KEY", "")
    if not key_id or not key_secret:
        raise RuntimeError(".env에 NCP_API_KEY_ID, NCP_API_KEY가 없습니다. 테스트는 --mock으로 실행하세요.")

    url = os.getenv("NAVER_DATALAB_URL", "https://naverapihub.apigw.ntruss.com/search-trend/v1/search")
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        method="POST",
        headers={
            "X-NCP-APIGW-API-KEY-ID": key_id,
            "X-NCP-APIGW-API-KEY": key_secret,
            "Content-Type": "application/json",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        raise RuntimeError(f"HTTP {exc.code} 오류: NAVER API HUB 키·한도·엔드포인트를 확인하세요.") from exc


def main() -> int:
    parser = argparse.ArgumentParser(description="네이버 데이터랩 검색어 트렌드 비교기")
    parser.add_argument("--start", default="2026-09-01")
    parser.add_argument("--end", default="2026-12-01")
    parser.add_argument("--unit", choices=["date", "week", "month"], default="month")
    parser.add_argument("--mock", action="store_true", help="모의 응답으로 출력 형식 검증")
    args = parser.parse_args()

    payload = {
        "startDate": args.start,
        "endDate": args.end,
        "timeUnit": args.unit,
        "keywordGroups": [
            {"groupName": "자사브랜드", "keywords": ["자사브랜드"]},
            {"groupName": "경쟁사A", "keywords": ["경쟁사A"]},
        ],
    }
    data = fetch_datalab(payload, args.mock)
    mode_label = "모의 응답(--mock)" if args.mock else "실제 NAVER API HUB"
    print(f"# 네이버 데이터랩 검색어 트렌드 비교 ({args.start} ~ {args.end}, {mode_label})\n")
    print("| 그룹명 | 기간 | 상대 검색지수 (0~100) |")
    print("| :--- | :---: | ---: |")
    for group in data.get("results", []):
        for pt in group.get("data", []):
            print(f"| {group['title']} | {pt['period']} | {pt['ratio']:.1f} |")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
