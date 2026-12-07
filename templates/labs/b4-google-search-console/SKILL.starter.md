---
name: gsc-seo-rank-audit
description: TODO — Google Search Console API로 자사 도메인의 키워드 노출·클릭·평균 순위를 점검할 때 호출 조건을 적으세요.
---

# Google Search Console SEO 순위 점검 스킬 (스타터 · 심화 ★★★★☆)

## 1. 사전 준비물 확인
- 자사 도메인 소유권이 인증된 Search Console 속성 (`GSC_SITE_URL`)
- Google Cloud 서비스 계정 JSON 키 (`credentials/gsc-service-account.json`, `.gitignore` 차단 필수!)
- Search Console 설정 → 사용자 및 권한에 서비스 계정 이메일 등록 완료

## 2. 처리 목표
1. 최근 28일간 노출수 상위 키워드 중 **평균 순위가 `[TODO: 예) 8~20위]`이고 CTR이 낮은 개선 기회 키워드**를 추출한다.
2. 각 키워드별 제목(Title)·메타 설명 개선 제안을 표로 정리해 `output/YYYYMMDD_gsc_seo_report.md`에 저장한다.
