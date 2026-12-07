---
name: naver-searchad-keyword-volume
description: 네이버 검색광고 API(/keywordstool)에 HMAC-SHA256 서명으로 요청해 월간 PC·모바일 실제 검색량과 연관 키워드 우선순위를 정리한다. "네이버 월간 검색량", "연관 키워드 조회" 요청 시 사용한다.
---

# 네이버 검색광고 월간 검색량 조회 스킬 (참고 정답 · 심화)

## 1. 실행 절차
1. `fetch_naver_searchad.py --mock --self-test`로 HMAC-SHA256 서명 알고리즘과 출력 형식을 먼저 검증한다.
2. 실제 조회 시 `.env`에 3종 키를 저장하고 `fetch_naver_searchad.py --keywords "업무자동화,AI에이전트"`를 실행한다.
3. `< 10`으로 표기되는 저검색량 값을 안전하게 숫자로 변환한 뒤 총검색량 내림차순 표를 생성한다.

## 2. 보안 수칙
- `NAVER_SEARCHAD_SECRET_KEY`는 서명 생성에만 사용하며 절대 HTTP 헤더나 로그에 출력하지 않는다.
