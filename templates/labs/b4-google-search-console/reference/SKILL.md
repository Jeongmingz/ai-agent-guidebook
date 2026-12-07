---
name: gsc-seo-rank-audit
description: Google Search Console API로 자사 도메인의 검색어별 클릭수·노출수·CTR·평균 순위를 조회하고 8~20위 개선 기회 키워드를 추출한다. "서치콘솔 SEO 순위", "구글 자사 키워드 순위" 요청 시 사용한다.
---

# Google Search Console SEO 순위 점검 스킬 (참고 정답 · 심화)

## 1. 실행 절차
1. `fetch_gsc_rank.py --mock`으로 출력 형식을 먼저 검증한다.
2. 실제 조회 시 `pip install google-auth google-api-python-client` 설치 후 `.env`의 `GSC_SERVICE_ACCOUNT_JSON`, `GSC_SITE_URL`을 설정해 실행한다.
3. 평균 순위 8~20위 구간(2페이지 진입 직전)의 고노출·저CTR 키워드를 최우선 개선 대상으로 요약한다.

## 2. 보안 수칙
- 서비스 계정 JSON 키는 반드시 `credentials/` 폴더에 두고 `.gitignore`로 차단한다.
