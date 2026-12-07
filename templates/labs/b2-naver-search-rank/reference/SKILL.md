---
name: naver-search-rank-monitor
description: NCP NAVER API HUB 네이버 검색 API(뉴스·블로그·웹문서)로 특정 키워드 상위 노출 결과와 자사 브랜드 등장 순위를 정리한다. "네이버 검색 순위", "네이버 뉴스·블로그 노출 확인" 요청 시 사용한다.
---

# 네이버 검색 API 노출 순위 모니터링 스킬 (참고 정답)

## 1. 실행 절차
1. `.env`에 `NCP_API_KEY_ID`, `NCP_API_KEY`가 설정되어 있는지 확인한다. (테스트 시 `--mock` 옵션 우선 실행)
2. `fetch_naver_search.py --keyword "<키워드>" --category news --brand "<브랜드명>"`를 실행한다.
3. 상위 20건 표와 자사 브랜드 최초 노출 순위를 `output/`에 마크다운으로 저장한다.

## 2. 보안 및 한도 수칙
- `.env`는 `.gitignore`로 차단하며 절대 Git에 커밋하지 않는다.
- 다수 키워드 조회 시 호출 간 0.5초 대기를 두고, `429` 발생 시 즉시 중단 후 한도를 확인한다.
