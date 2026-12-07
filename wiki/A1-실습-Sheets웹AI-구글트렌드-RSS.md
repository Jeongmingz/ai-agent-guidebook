<!-- WIKI_ONLY_START -->
<a id="top"></a>

[🏠 Home](Home) › **Track A 실습 (Sheets + 웹 AI)** › `Lab A1. 구글 트렌드 급상승 RSS`

<p>
  <img src="https://img.shields.io/badge/Track%20A-Sheets%20%2B%20%EC%9B%B9%20AI-0969DA?style=flat-square" alt="Track A">
  <img src="https://img.shields.io/badge/%EB%82%9C%EC%9D%B4%EB%8F%84-%EA%B8%B0%EC%B4%88%20%E2%98%85%E2%98%86%E2%98%86%E2%98%86%E2%98%86-15803D?style=flat-square" alt="기초">
  <img src="https://img.shields.io/badge/%EC%A4%80%EB%B9%84%EB%AC%BC-%EA%B5%AC%EA%B8%80%20%EA%B3%84%EC%A0%95(%ED%82%A4%20%EB%B6%88%ED%95%84%EC%9A%94)-475569?style=flat-square" alt="준비물">
  <img src="https://img.shields.io/badge/%EC%86%8C%EC%9A%94-%EC%95%BD%2015%EB%B6%84-0284C7?style=flat-square" alt="15분">
</p>

---
<!-- WIKI_ONLY_END -->

# Lab A1. [기초] Google Sheets + 웹 AI로 구글 트렌드 급상승 브리핑 스킬 만들기

> [!TIP]
> **📦 이 실습 기본 템플릿 다운로드 (바로 시작하기)**
> - **다운로드**: [lab-a1-google-trends-rss.zip 내려받기](https://github.com/Jeongmingz/ai-agent-guidebook/raw/main/templates/labs/zips/lab-a1-google-trends-rss.zip)
> - **포함 파일**: `README-시작하기.md`, `a1-google-trends-rss.starter.gs`(Apps Script 스타터), `prompt-웹AI-분석용.txt`
> - **초보자 안내 — `.env`나 API 키가 필요한가요?**: 이 실습은 공개 RSS를 사용하므로 **API 키와 `.env` 설정이 전혀 필요 없습니다.** 압축을 풀고 `.gs` 파일만 Google Sheets Apps Script에 붙여넣으면 바로 실행됩니다.

> **실습 정보 한눈에 보기**
> - **난이도**: ★☆☆☆☆ (기초 — API 키 발급 불필요, 첫 API 실습으로 가장 추천!)
> - **필수 준비물**: Google 계정 (Google Sheets) + Gemini / ChatGPT / Claude 중 1개
> - **Track A 구조 이해**: 웹 AI 채팅창 자체는 임의 외부 URL을 정기 수집하기 어려우므로, **Google Sheets**(Apps Script)로 RSS를 시트에 자동 수집한 뒤 **웹 AI**(Gem/Project)로 분석·브리핑하는 2단 구조로 실습합니다.

> 마지막 확인일: 2026-12-07 | 대상: Google Trends 공개 RSS · Google Sheets · Gemini / ChatGPT / Claude

> [!WARNING]
> **비공식 공개 피드 안내**: `https://trends.google.com/trending/rss?geo=KR`는 구글 공식 API가 아닌 **공개 RSS 피드**이므로 예고 없이 주소·형식이 바뀔 수 있습니다. 또한 시트 함수 `IMPORTXML`은 구글 서버에서 자주 차단되므로 본 실습에서는 **Apps Script의** `UrlFetchApp.fetch()`를 사용합니다.

---

## 🎯 오늘의 미션 & 완성 모습
1. Google Sheets에 클릭 한 번(또는 매일 아침 트리거)으로 **RSS가 반환한 한국 실시간 급상승 검색어(최대 20건) + 추정 검색량 + 관련 뉴스**가 자동 기록됩니다.
2. 이 시트 데이터를 웹 AI(Gemini Gem / Claude Project / ChatGPT Project)에 연결해 "우리 업종과 관련된 이슈만 골라 5줄 아침 브리핑"을 뽑는 나만의 스킬을 완성합니다.

> [!IMPORTANT]
> **시트 덮어쓰기 동작 주의**: `구글트렌드` 탭은 `sheet.clearContents()`를 사용하는 **최신 결과 전용 탭이며, 매 실행 시 기존 내용이 지워지고 최신 표로 교체**됩니다. 수동 메모나 일자별 이력은 별도 탭에 기록하세요.

---

## 🔑 Step 1. 인증·피드 확인 (0분)
API 키가 필요 없습니다! [L0. 공통 인증 가이드 — 2. 구글 트렌드 RSS](L0-API-인증-및-키-발급-가이드#google-trends-rss)에서 브라우저로 RSS XML이 정상 출력되는지만 10초 확인하세요.

- [ ] `https://trends.google.com/trending/rss?geo=KR` 접속 시 XML 텍스트가 보인다.

---

## 🛠️ Step 2. 직접 실행하고 AI로 나만의 브리핑 스킬 만들기

### 2-1. 첫 실행 고정 경로 (가장 확실한 시작)
처음 한 번은 아래 순서대로 스타터 코드를 실행해 정상 동작을 확인한 뒤, 원할 때 AI 프롬프트로 직접 커스터마이즈해 보세요.

1. 새 **Google Sheets**를 열고 상단 메뉴 `확장 프로그램 → Apps Script`를 클릭합니다.
2. [A1 스타터 코드(`a1-google-trends-rss.starter.gs`)](https://github.com/Jeongmingz/ai-agent-guidebook/blob/main/templates/labs/track-a-sheets-web/a1-google-trends-rss.starter.gs)를 열어 전체 복사한 뒤 Apps Script 편집기에 붙여넣고 **저장**(`Cmd/Ctrl + S`)합니다.
3. 상단 함수 드롭다운에서 `fetchGoogleTrendsKR`을 선택하고 **실행**을 누릅니다.
4. 최초 1회 **권한 승인** 팝업이 뜨면 본인 구글 계정으로 허용합니다.
5. 시트로 돌아와 `구글트렌드` 탭에 생성된 표를 복사해 아래 2-2의 웹 AI에 붙여넣습니다.

### (선택) AI에게 직접 스크립트 수정·생성 시키기
스타터 없이 처음부터 만들거나 기능을 바꾸고 싶다면, **함수명을 `fetchGoogleTrendsKR`로 고정**해 ChatGPT / Claude / Gemini에 요청하세요:
```text
Google Sheets Apps Script 코드를 작성해줘. (함수명은 반드시 fetchGoogleTrendsKR로 작성)
- 목적: https://trends.google.com/trending/rss?geo=KR 에서 RSS가 반환한 급상승 검색어를 최대 [20]건 가져와
  '구글트렌드' 시트(최신 결과 전용 탭, 매 실행 시 clearContents로 교체)에
  [수집시각 | 순위 | 키워드 | 추정검색량 | 뉴스제목 | 뉴스URL] 표로 저장.
- 주의: IMPORTXML 대신 UrlFetchApp.fetch()와 XmlService.parse()를 사용하고,
  ht 네임스페이스(https://trends.google.com/trending/rss)에서 approx_traffic과 news_item을 추출해줘.
- 오류 처리: HTTP 200이 아니면 원인을 알 수 있게 에러 메시지를 띄워줘.
```

<details>
<summary>💡 막혔을 때만 열기 — 스타터 파일 체크 포인트</summary>

- 스타터 파일 경로: `templates/labs/track-a-sheets-web/a1-google-trends-rss.starter.gs` (`TODO 1~2`로 국가 코드·최대 건수 조정 가능)
- *(안내: 해당 `.starter.gs` 파일은 `vm.Script` 정적 문법 검사만 완료되었으며, 실제 시트 쓰기·권한 승인·예약 트리거는 Google Sheets 편집기에서 직접 확인합니다.)*

</details>

### 2-2. 웹 AI 브리핑 스킬(Gem / Project) 만들기
시트에 데이터가 쌓였다면, **Gemini Gem** 또는 **Claude / ChatGPT Project** 지침란에 아래 빈칸을 채워 나만의 브리핑 스킬을 등록합니다:
```text
[역할] 너는 [우리 회사 업종, 예: 리테일/이커머스] 트렌드 애널리스트다.
[입력] 내가 구글 트렌드 한국 급상승 검색어 표(20개)를 붙여넣거나 Google Sheets로 연결한다.
[처리]
1) 우리 업종·타깃 고객([예: 2030 직장인])과 연결할 수 있는 키워드 최대 3개를 선별한다.
2) 각 키워드별 [왜 떴는지 1줄 | 우리 마케팅/기획 활용 아이디어 1줄]을 표로 정리한다.
3) 업종과 무관한 단순 연예·스포츠 이슈는 제외하되, 1줄 동향 요약에만 묶어 언급한다.
[금지] 제공된 표와 뉴스 제목에 없는 사실은 추측하지 말고 [확인 필요]로 표기한다.
```

---

## 🚀 Step 3. 실행 검증 & 자주 만나는 오류 자가 해결

- [ ] `구글트렌드` 시트에 **RSS가 반환한 건수만큼 최대 20행(예: 10~20건)이 입력**되고, **첫 행의 키워드와 뉴스 링크가 [한국 RSS 원문](https://trends.google.com/trending/rss?geo=KR)과 일치**한다. *(RSS가 10건만 반환하면 헤더 1행 + 데이터 10행이 정상입니다!)*
- [ ] 웹 AI 스킬에 시트 표를 넣고 업종 맞춤 브리핑 1건을 뽑아보았다.

| 오류 증상 | 원인 | 자가 해결 방법 |
| :--- | :--- | :--- |
| `IMPORTXML` 사용 시 `#N/A` | 구글 시트 함수의 외부 RSS 차단 | 본 실습처럼 Apps Script `UrlFetchApp.fetch()` 사용 |
| `XmlService` 파싱 오류 / HTTP 403·404 | 구글 비공식 RSS 주소·형식 변경 또는 일시 차단 | 브라우저에서 [Google Trends](https://trends.google.com/trending?geo=KR) 우측 상단 **내보내기(CSV 다운로드)** 후 웹 AI에 직접 업로드하는 수동 폴백 사용 |
| 회사 PC에서 시트 실행/접속 실패 | 사내 방화벽·프록시 정책 | 사내 Google Workspace Apps Script 허용 여부를 IT팀에 확인 ([10장 사내망 가이드](10-Qoder-스킬-Git-팀공유와-사내망-PC-자동화)) |

---

## 🏆 Step 4. 나만의 업무로 응용 미션 (Challenge)
1. **매일 아침 자동 실행 붙이기**: Apps Script 좌측 시계 아이콘(**트리거**)에서 `fetchGoogleTrendsKR`을 **매일 오전 8시~9시** 자동 실행으로 등록해 보세요.
2. **글로벌 트렌드 비교**: `GEO`를 `'US'` 또는 `'JP'`로 바꾼 시트를 하나 더 만들어 한국 vs 해외 동시 급상승 키워드를 웹 AI에 비교시켜 보세요.

### 🔗 관련 문서
- **같은 API를 로컬 스킬로 자동화하기**: [Lab B1. 구글 트렌드 RSS 스킬 (Track B · Qoder)](B1-실습-Qoder-구글트렌드-RSS)
- **함께 보면 좋은 가이드**: [04장. 웹 AI 맞춤화 (Projects·Gems·GPTs)](04-웹AI-맞춤화-지침-Projects-Gems-GPTs) · [05장. 웹 AI 4대 실무](05-웹AI-4대-실무-문서-메일-엑셀-리서치) · [02장. 보안 수칙](02-안전한-AI-활용과-보안-수칙)

<!-- WIKI_ONLY_START -->
---

| ◀ 이전 장 | 🏠 목차 | 다음 장 ▶ |
| :--- | :---: | ---: |
| [← L0. API 인증 및 키 발급 가이드](L0-API-인증-및-키-발급-가이드) | [홈으로](Home) | [Lab A2. 네이버 검색 API (Sheets+웹 AI) →](A2-실습-Sheets웹AI-네이버-검색-API) |
<!-- WIKI_ONLY_END -->
