---
name: naver-datalab-trend-compare
description: TODO — 네이버 데이터랩 API로 자사와 경쟁사 키워드의 검색량 추이를 비교할 때 호출 조건을 적으세요.
---

# 네이버 데이터랩 검색어 트렌드 비교 스킬 (스타터)

## 1. 목적
NCP NAVER API HUB의 데이터랩 API를 호출해 **[TODO: 자사 브랜드]** vs **[TODO: 경쟁사 A, B]**의
최근 6개월 검색량 추이(상대지수 0~100)를 비교하고 `DESIGN.md` 기반 HTML 트렌드 차트를 만든다.

## 2. 입력 설정
- 기간: `TODO: YYYY-MM-DD ~ YYYY-MM-DD`, 단위: `month` (또는 `week`)
- 비교 그룹(최대 5개):
  - 그룹 1: `[TODO: 자사 브랜드명]`
  - 그룹 2: `[TODO: 경쟁사명]`

## 3. 보안 및 안전 사항
- `.env`의 `NCP_API_KEY_ID`, `NCP_API_KEY`만 사용하고 코드에 키를 적지 않는다.
- NCP 공식 FAQ(한시적 무료 · 각 월 최대 50,000건, 한도 도달 시 호출 차단)에서 유료 전환 여부를 확인한다.
