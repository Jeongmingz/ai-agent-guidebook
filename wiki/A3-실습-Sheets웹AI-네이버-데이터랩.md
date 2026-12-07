<!-- WIKI_ONLY_START -->
<a id="top"></a>

[🏠 Home](Home) › **Track A 실습 (Sheets + 웹 AI)** › `Lab A3. 네이버 데이터랩 트렌드`

<p>
  <img src="https://img.shields.io/badge/Track%20A-Sheets%20%2B%20%EC%9B%B9%20AI-0969DA?style=flat-square" alt="Track A">
  <img src="https://img.shields.io/badge/%EB%82%9C%EC%9D%B4%EB%8F%84-%EC%B4%88%EC%A4%91%EA%B8%89%20%E2%98%85%E2%98%85%E2%98%86%E2%98%86%E2%98%86-2563EB?style=flat-square" alt="초중급">
  <img src="https://img.shields.io/badge/%EC%A4%80%EB%B9%84%EB%AC%BC-NCP%20NAVER%20API%20HUB%20%ED%82%A4-475569?style=flat-square" alt="NCP 키">
  <img src="https://img.shields.io/badge/%EC%86%8C%EC%9A%94-%EC%95%BD%2020%EB%B6%84-0284C7?style=flat-square" alt="20분">
</p>

---
<!-- WIKI_ONLY_END -->

# Lab A3. [초중급] Google Sheets + 웹 AI로 네이버 데이터랩 검색 추이 비교 스킬 만들기

> [!TIP]
> **📦 이 실습 기본 템플릿 다운로드 (바로 시작하기)**
> - **다운로드**: [lab-a3-naver-datalab.zip 내려받기](https://github.com/Jeongmingz/ai-agent-guidebook/raw/main/templates/labs/zips/lab-a3-naver-datalab.zip)
> - **포함 파일**: `README-시작하기.md`, `a3-naver-datalab.starter.gs`(Apps Script 스타터), `prompt-웹AI-분석용.txt`
> - **초보자 안내 — `.env`가 뭔가요? 여기선 키를 어디에 넣나요?**: `.env`는 코드와 분리해 API 키만 따로 적는 비밀번호 메모장입니다. Track A(Google Sheets)에서는 PC에 `.env`를 만들지 않고, Apps Script의 **⚙️ 프로젝트 설정 → 스크립트 속성**에 `NCP_API_KEY_ID`와 `NCP_API_KEY`를 저장합니다. (키 발급: [L0 가이드](L0-API-인증-및-키-발급-가이드#naver-apihub))

> **실습 정보 한눈에 보기**
> - **난이도**: ★★☆☆☆ (초중급)
> - **필수 준비물**: Google 계정 + **NCP NAVER API HUB 키 2종** (Lab A2와 동일한 키 재사용 가능!)
> - **Track A 방식**: Google Sheets(Apps Script)로 `POST` 요청을 보내 자사 vs 경쟁사 6개월 검색량 상대지수(0~100)를 수집하고, **Claude Artifacts / ChatGPT Data Analysis**로 시즌성 분석·차트 리포트를 생성합니다.

> 마지막 확인일: 2026-12-07 | 대상: NCP NAVER API HUB 데이터랩 API · Google Sheets · 웹 AI 3종

> [!CAUTION]
> **🔒 키 보안 및 약관 수칙**: API 키는 반드시 Apps Script **스크립트 속성**에만 보관하세요. 데이터랩 지수는 기간 내 최고점을 `100`으로 환산한 **상대 지수**이며, 실제 검색 건수가 아니므로 보고서 작성 시 절대 "검색수 100건"으로 오표기하지 마세요.

---

## 🎯 오늘의 미션 & 완성 모습
1. **우리 브랜드 vs 경쟁사 A·B**의 최근 6개월 월별(또는 주별) 네이버 검색 관심도 추이를 시트에 자동 적재합니다.
2. 웹 AI로 "어느 달에 검색이 급증했는지(성수기/프로모션 효과)"와 **"경쟁사 대비 격차 추이"** 차트 리포트를 1분 만에 생성합니다.

---

## 🔑 Step 1. 인증·키 발급 체크
[L0. 공통 인증 가이드 — 3. NCP NAVER API HUB](L0-API-인증-및-키-발급-가이드#naver-apihub)에서 **Data Lab (검색어 트렌드)** 체크 여부를 확인하세요.

- [ ] NCP Application 설정에 **Data Lab**이 체크되어 있다.
- [ ] Apps Script 스크립트 속성에 `NCP_API_KEY_ID`, `NCP_API_KEY`가 저장되어 있다.

---

## 🛠️ Step 2. AI에게 직접 시켜서 만들기

### 2-1. Apps Script POST 수집기 만들기
웹 AI에 아래 빈칸을 채워 코드를 생성시켜 보세요:
```text
Google Sheets Apps Script 코드를 작성해줘.
- 엔드포인트: POST https://naverapihub.apigw.ntruss.com/search-trend/v1/search
- 헤더: X-NCP-APIGW-API-KEY-ID, X-NCP-APIGW-API-KEY (PropertiesService에서 읽기), Content-Type: application/json
- 요청 바디:
  * 기간: [2026-06-01] ~ [2026-12-01], 단위: [month 또는 week]
  * 비교 그룹(최대 5개): [자사 브랜드명 및 동의어], [경쟁사A], [경쟁사B]
- 출력: '데이터랩트렌드' 시트에 [그룹명 | 기간 | 상대검색지수(0~100)] 표로 저장.
```

<details>
<summary>💡 막혔을 때만 열기 — 스타터 파일 참고</summary>

- JSON 바디(`keywordGroups`) 형식이 헷갈리면 `templates/labs/track-a-sheets-web/a3-naver-datalab.starter.gs`의 `TODO 1`만 내 브랜드와 경쟁사로 바꿔 실행해 보세요.
- *(안내: `.starter.gs`는 `node --check` 정적 문법 검사만 완료되었습니다.)*

</details>

### 2-2. 웹 AI 트렌드 인사이트·차트 스킬 만들기
수집된 표를 **Claude(Artifacts)** 또는 **ChatGPT**(Data Analysis)에 붙여넣고 아래 프롬프트를 입력합니다:
```text
아래는 네이버 데이터랩 상대 검색지수(0~100, 최고점=100 기준) 데이터야.
1) 각 브랜드별 평균 지수, 최고점 월, 전월 대비 증감률을 표로 정리해줘.
2) 성수기/비수기 패턴과 경쟁사 대비 검색 관심도 격차 변화를 3줄로 요약해줘.
3) [Claude Artifacts / ChatGPT]로 깔끔한 비교 선 그래프를 그려줘. (상대지수임을 차트 부제에 명시)
```

---

## 🚀 Step 3. 실행 검증 & 오류 자가 해결표

| 오류 코드 / 증상 | 원인 | 자가 해결 방법 |
| :--- | :--- | :--- |
| **`HTTP 400 Bad Request`** | `keywordGroups`가 5개 초과하거나 날짜 형식(`YYYY-MM-DD`) 오류 | 그룹 수를 5개 이하로 줄이고 시작일이 종료일보다 앞서는지 확인 |
| **`HTTP 401` / `403`** | Data Lab API 미신청 또는 키 오타 | NCP 콘솔에서 **Data Lab** 체크 여부 확인 |
| **`HTTP 429`** | 월간 호출 한도(검색어 트렌드 · 쇼핑 인사이트 각 월 최대 50,000건, 한도 도달 시 호출 차단) 또는 초당 한도 초과 | 호출 간격 대기 추가 및 [NCP 공식 FAQ](https://guide.ncloud-docs.com/docs/apihub-overview)·콘솔 이용 현황 확인 |
| **사내망 차단 (`Timeout` / `407`)** | 사내 프록시·방화벽 제한 | IT팀 허용 정책 확인 ([10장 사내망 가이드](10-Qoder-스킬-Git-팀공유와-사내망-PC-자동화)) |

---

## 🏆 Step 4. 나만의 업무로 응용 미션 (Challenge)
1. **연령·성별 타깃 필터 추가**: 요청 바디에 `gender: "f"` 또는 `ages: ["3", "4"]`(20~30대)를 추가해 핵심 타깃층의 검색 추이만 따로 뽑아보세요.
2. **디자인 시스템 입히기**: [12장 `DESIGN.md`](12-트랙별-복붙-템플릿과-프롬프트-모음)를 함께 넣어 [06장 Claude Artifacts](06-웹AI-심화-연결-병렬-리서치와-HTML-대시보드)로 우리 회사 브랜드 컬러 트렌드 카드를 만들어 보세요.

### 🔗 관련 문서
- **같은 API를 로컬 대시보드 스킬로 만들기**: [Lab B3. 네이버 데이터랩 스킬 (Track B · Qoder)](B3-실습-Qoder-네이버-데이터랩)
- **함께 보면 좋은 가이드**: [L0. NAVER API HUB 키 발급](L0-API-인증-및-키-발급-가이드#naver-apihub) · [06장. 웹 AI HTML 대시보드](06-웹AI-심화-연결-병렬-리서치와-HTML-대시보드)

<!-- WIKI_ONLY_START -->
---

| ◀ 이전 장 | 🏠 목차 | 다음 장 ▶ |
| :--- | :---: | ---: |
| [← Lab A2. 네이버 검색 API (Sheets+웹 AI)](A2-실습-Sheets웹AI-네이버-검색-API) | [홈으로](Home) | [Lab A4. 구글 서치콘솔 SEO (심화) →](A4-실습-Sheets웹AI-구글-서치콘솔) |
<!-- WIKI_ONLY_END -->
