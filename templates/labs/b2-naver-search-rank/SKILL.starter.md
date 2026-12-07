---
name: naver-search-rank-monitor
description: TODO — 네이버 검색 API로 우리 브랜드의 뉴스/블로그/웹문서 상위 노출 순위를 조회할 때 호출 조건을 적으세요.
---

# 네이버 검색 API 노출 순위 모니터링 스킬 (스타터)

## 1. 목적
NCP NAVER API HUB의 네이버 검색 API를 호출해 지정 키워드의 상위 20개 결과 중
**[TODO: 우리 브랜드명]**이 몇 위에 노출되는지 리포트를 만든다.

## 2. 인증 및 보안
- `.env`에서 `NCP_API_KEY_ID`, `NCP_API_KEY`를 읽고 HTTP 헤더 `X-NCP-APIGW-API-KEY-ID`, `X-NCP-APIGW-API-KEY`로 전송한다.
- 키 값을 코드나 출력 로그에 절대 출력하지 않는다.

## 3. 처리 단계
1. 모니터링할 키워드: `[TODO: 예) AI 에이전트, 업무 자동화]`
2. 검색 영역: `[TODO: news | blog | webkr 중 선택 — 쇼핑 검색은 2026-07-31 종료]`
3. `429` 한도 초과 방지를 위해 키워드 간 `0.5초` 이상 대기한다.
4. 결과를 `output/YYYYMMDD_naver_search_rank.md`에 저장한다.
