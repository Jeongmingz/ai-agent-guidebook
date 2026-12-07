---
name: naver-searchad-keyword-volume
description: TODO — 네이버 검색광고 API(/keywordstool)로 월간 PC/모바일 실제 검색량과 연관 키워드를 조회할 때 호출 조건을 적으세요.
---

# 네이버 검색광고 월간 검색량 조회 스킬 (스타터 · 심화 ★★★★★)

## 1. 사전 준비물 확인
- 네이버 검색광고 광고주 계정 (`광고주센터 → 검색광고 → 도구 → SA API 사용 관리`에서 액세스라이선스·비밀키 2개 발급 + 광고계정 번호 확인)
- `.env`에 `NAVER_SEARCHAD_CUSTOMER_ID`, `NAVER_SEARCHAD_API_KEY`, `NAVER_SEARCHAD_SECRET_KEY` 저장

## 2. 처리 목표
1. 시드 키워드 `[TODO: 예) 업무자동화,AI에이전트]`로 `/keywordstool`을 HMAC-SHA256 서명으로 호출한다.
2. 월간 총 검색량(PC + 모바일) 순으로 정렬하고, 경쟁 정도가 `낮음/중간`인 고효율 롱테일 키워드 TOP 20을 추출한다.
3. 결과를 `output/YYYYMMDD_keyword_volume.md`로 저장한다.
