---
name: naver-datalab-trend-compare
description: NCP NAVER API HUB 데이터랩 검색어 트렌드 API로 자사·경쟁사 키워드 그룹의 기간별 검색 추이(0~100)를 비교 정리한다. "네이버 데이터랩 트렌드", "경쟁사 검색량 추이" 요청 시 사용한다.
---

# 네이버 데이터랩 검색어 트렌드 비교 스킬 (참고 정답)

## 1. 실행 절차
1. `fetch_naver_datalab.py --mock`으로 형식을 먼저 확인한 뒤, `.env`에 NCP 키를 넣어 실제 조회를 실행한다.
2. 월별/주별 상대 검색지수 표와 상승·하락 변곡점 요약을 `output/YYYYMMDD_datalab_trend.md`에 저장한다.
3. 시각화 요청 시 `DESIGN.md`(`.qoder/rules/design.md`) 규칙에 맞춰 오프라인 단일 HTML 차트 대시보드를 생성한다.
