<!-- WIKI_ONLY_START -->
<a id="top"></a>

[🏠 Home](Home) › **Track A 실습 (Sheets + 웹 AI)** › `Lab A4. 구글 서치콘솔 SEO 순위 (심화)`

<p>
  <img src="https://img.shields.io/badge/Track%20A-Sheets%20%2B%20%EC%9B%B9%20AI-0969DA?style=flat-square" alt="Track A">
  <img src="https://img.shields.io/badge/%EB%82%9C%EC%9D%B4%EB%8F%84-%EC%8B%AC%ED%99%94%20%E2%98%85%E2%98%85%E2%98%85%E2%98%85%E2%98%86-7C3AED?style=flat-square" alt="심화">
  <img src="https://img.shields.io/badge/%EC%A4%80%EB%B9%84%EB%AC%BC-%EC%9E%90%EC%82%AC%20%EB%8F%84%EB%A9%94%EC%9D%B8%20%EC%86%8C%EC%9C%A0%EA%B6%8C%20%2B%20GCP-B91C1C?style=flat-square" alt="도메인 소유권 필수">
  <img src="https://img.shields.io/badge/%EC%86%8C%EC%9A%94-%EC%95%BD%2025%EB%B6%84-0284C7?style=flat-square" alt="25분">
</p>

---
<!-- WIKI_ONLY_END -->

# Lab A4. [심화] Google Sheets + 웹 AI로 구글 서치콘솔 SEO 순위 개선 스킬 만들기

> [!TIP]
> **📦 이 실습 기본 템플릿 다운로드 (바로 시작하기)**
> - **다운로드**: [lab-a4-google-search-console.zip 내려받기](https://github.com/Jeongmingz/ai-agent-guidebook/raw/main/templates/labs/zips/lab-a4-google-search-console.zip)
> - **포함 파일**: `README-시작하기.md`, `a4-gsc-seo-analysis.starter.gs`(Apps Script 스타터), `prompt-웹AI-분석용.txt`
> - **초보자 안내 — `.env`나 API 키가 필요한가요?**: Track A에서는 PC에 `.env` 파일을 만들지 않습니다. 경로 1(웹에서 Sheets로 바로 내보내기)을 쓰면 별도 키 설정 없이 `prompt-웹AI-분석용.txt`만으로 실습할 수 있고, 경로 2(자동 수집)는 Apps Script **스크립트 속성**에 `GSC_SITE_URL`을 등록합니다. ([L0 가이드](L0-API-인증-및-키-발급-가이드#google-search-console))

> **실습 정보 한눈에 보기 (⚠️ 심화 · 권한 필수)**
> - **난이도**: ★★★★☆ (심화 — 도메인 소유권·OAuth 설정이 필요해 비개발자 입문자에게는 다소 어려울 수 있습니다)
> - **필수 준비물**: **우리 회사(또는 본인) 소유권이 인증된 Google Search Console 속성**
> - **비개발자 추천 경로**: API 설정이 부담스럽다면 아래 **경로 1**(노코드: 1클릭 Sheets 내보내기)부터 시작하고, 자동화가 필요할 때 **경로 2**(Apps Script API 연동)로 확장하세요!

> 마지막 확인일: 2026-12-07 | 대상: Google Search Console · Google Sheets · 웹 AI 3종

> [!CAUTION]
> **🔒 데이터 보안 수칙**: Search Console 데이터에는 자사 사이트의 미공개 트래픽·유입 키워드 전략이 담겨 있습니다. 사내 대외비인 경우 **기업용(학습 제외) 웹 AI 계정**을 사용하거나 URL/브랜드명을 비식별화해 분석하세요.

---

## 🎯 오늘의 미션 & 완성 모습
1. 우리 사이트의 구글 검색 키워드별 **클릭수 · 노출수 · CTR(%) · 평균 순위** 데이터를 Google Sheets로 가져옵니다.
2. 웹 AI SEO 스킬이 "**평균 순위 8~20위(2페이지 진입 직전)이면서 노출은 높은데 클릭률이 낮은 키워드**"를 골라 제목·메타 설명 개선안을 제안합니다.

---

## 🔑 Step 1. 자사 도메인 권한 확인
[L0. 공통 인증 가이드 — 4. Google Search Console API](L0-API-인증-및-키-발급-가이드#google-search-console)에서 자사 속성이 등록되어 있는지 확인하세요.

- [ ] [Google Search Console](https://search.google.com/search-console)에 접속했을 때 우리 도메인의 `실적(검색 결과)` 데이터가 보인다.

---

## 🛠️ Step 2. 직접 수집하고 웹 AI SEO 스킬 만들기

### 경로 1 (추천 · 노코드 1분): Search Console → Google Sheets 바로 내보내기
1. Search Console 좌측 **실적 → 검색 결과** 화면에서 기간(예: 최근 28일)을 선택합니다.
2. 우측 상단 **내보내기(Export) → Google Sheets**를 클릭하면 `검색어(Queries)` 탭에 클릭수·노출수·CTR·게재순위가 바로 생성됩니다.

### 경로 2 (심화 · Apps Script API 연동): 자동 갱신 스크립트 만들기
1. Apps Script 프로젝트에 Google Cloud 프로젝트를 연결하고 `appsscript.json`에 `https://www.googleapis.com/auth/webmasters.readonly` 스코프를 추가합니다.
2. 웹 AI에 아래 프롬프트로 코드를 만들거나 스타터를 참고합니다:
   ```text
   Google Sheets Apps Script에서 Google Search Console API(searchAnalytics/query)를 호출해
   최근 28일간 상위 50개 검색어의 [키워드 | 클릭수 | 노출수 | CTR(%) | 평균순위]를
   'GSC_SEO순위' 시트에 기록하는 코드를 작성해줘. (사이트 주소: [sc-domain:우리도메인])
   ```

<details>
<summary>💡 막혔을 때만 열기 — 스타터 파일 참고</summary>

- `templates/labs/track-a-sheets-web/a4-gsc-seo-analysis.starter.gs`의 `TODO 1`(`SITE_URL`)을 자사 속성 주소로 수정해 사용해 보세요.
- *(안내: `.starter.gs`는 `node --check` 정적 문법 검사만 완료되었으며, 실제 실행은 자사 도메인 권한이 있는 Google 계정에서 확인합니다.)*

</details>

### 2-3. 웹 AI "SEO 개선 기회 발굴" 스킬 만들기
시트의 상위 50개 키워드 표를 Claude / ChatGPT / Gemini에 넣고 아래 지침으로 분석합니다:
```text
[역할] 너는 실무 중심 SEO 콘텐츠 컨설턴트다.
[입력] Google Search Console 검색어별 클릭수·노출수·CTR·평균순위 표.
[분석 요청]
1) 평균 순위 8~20위 구간 중 노출수 상위 10개("조금만 개선하면 1페이지 진입 가능한 기회 키워드")를 표로 추출.
2) 각 키워드별 클릭률(CTR)을 높일 수 있는 [개선 제목안 1개 | 본문 보강 포인트 1줄] 제안.
3) 이미 1~3위이지만 CTR이 3% 미만인 키워드가 있다면 스니펫 개선 대상으로 별도 표시.
```

---

## 🚀 Step 3. 실행 검증 & 오류 자가 해결표

| 오류 코드 / 증상 | 원인 | 자가 해결 방법 |
| :--- | :--- | :--- |
| **`HTTP 403 Forbidden`** | 속성 주소(`sc-domain:` vs `https://`) 불일치 또는 계정 권한 부족 | Search Console 좌측 상단에 표시된 정확한 속성 문자열 그대로 입력 |
| **`OAuth scope` 오류** | Apps Script 매니페스트에 `webmasters.readonly` 미등록 | 프로젝트 설정 → `appsscript.json` 표시 켜고 `oauthScopes` 추가 |
| **`HTTP 429`** | 짧은 시간 내 과도한 쿼리 반복 | 일일/주간 단위 1회 조회로 제한하고 날짜 범위 분할 시 대기 시간 추가 |
| **사내망/계정 차단** | 사내 Google Workspace 외부 Cloud 연결 제한 | 경로 1(Search Console 웹에서 CSV/Sheets 직접 내보내기) 사용 |

---

## 🏆 Step 4. 나만의 업무로 응용 미션 (Challenge)
1. **페이지별 성과 결합**: `dimensions: ['query', 'page']`로 확장해 어떤 랜딩페이지의 제목을 고쳐야 할지 URL까지 함께 뽑아보세요.
2. **전월 대비 순위 급락 탐지**: 지난달 내보낸 표와 이번 달 표를 함께 웹 AI에 넣어 "순위가 5계단 이상 떨어진 경고 키워드"만 추려보세요.

### 🔗 관련 문서
- **같은 API를 로컬 스킬로 자동화하기**: [Lab B4. 구글 서치콘솔 SEO 스킬 (Track B · Qoder)](B4-실습-Qoder-구글-서치콘솔)
- **함께 보면 좋은 가이드**: [L0. Google Search Console 인증](L0-API-인증-및-키-발급-가이드#google-search-console) · [02장. 보안 수칙](02-안전한-AI-활용과-보안-수칙) · [05장. 웹 AI 엑셀·CSV 분석](05-웹AI-4대-실무-문서-메일-엑셀-리서치)

<!-- WIKI_ONLY_START -->
---

| ◀ 이전 장 | 🏠 목차 | 다음 장 ▶ |
| :--- | :---: | ---: |
| [← Lab A3. 네이버 데이터랩 (Sheets+웹 AI)](A3-실습-Sheets웹AI-네이버-데이터랩) | [홈으로](Home) | [Lab A5. 네이버 검색광고 키워드 (심화) →](A5-실습-Sheets웹AI-네이버-검색광고) |
<!-- WIKI_ONLY_END -->
