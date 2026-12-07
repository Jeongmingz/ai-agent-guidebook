<!-- WIKI_ONLY_START -->
<a id="top"></a>

[🏠 Home](Home) › **Track A 실습 (Sheets + 웹 AI)** › `Lab A2. 네이버 검색 API 순위`

<p>
  <img src="https://img.shields.io/badge/Track%20A-Sheets%20%2B%20%EC%9B%B9%20AI-0969DA?style=flat-square" alt="Track A">
  <img src="https://img.shields.io/badge/%EB%82%9C%EC%9D%B4%EB%8F%84-%EC%B4%88%EC%A4%91%EA%B8%89%20%E2%98%85%E2%98%85%E2%98%86%E2%98%86%E2%98%86-2563EB?style=flat-square" alt="초중급">
  <img src="https://img.shields.io/badge/%EC%A4%80%EB%B9%84%EB%AC%BC-NCP%20NAVER%20API%20HUB%20%ED%82%A4-475569?style=flat-square" alt="NCP 키">
  <img src="https://img.shields.io/badge/%EC%86%8C%EC%9A%94-%EC%95%BD%2020%EB%B6%84-0284C7?style=flat-square" alt="20분">
</p>

---
<!-- WIKI_ONLY_END -->

# Lab A2. [초중급] Google Sheets + 웹 AI로 네이버 검색 노출 순위 스킬 만들기

> [!TIP]
> **📦 이 실습 기본 템플릿 다운로드 (바로 시작하기)**
> - **다운로드**: [lab-a2-naver-search-api.zip 내려받기](https://github.com/Jeongmingz/ai-agent-guidebook/raw/main/templates/labs/zips/lab-a2-naver-search-api.zip)
> - **포함 파일**: `README-시작하기.md`, `a2-naver-search.starter.gs`(Apps Script 스타터), `prompt-웹AI-분석용.txt`
> - **초보자 안내 — `.env`가 뭔가요? 여기선 키를 어디에 넣나요?**: 개발자가 쓰는 `.env`는 "**내 PC에만 보관하는 API 비밀번호 메모장**"입니다. Track A(Google Sheets)는 PC에 `.env` 파일을 만들지 않고, Apps Script 안의 **⚙️ 프로젝트 설정 → 스크립트 속성**을 비밀번호 보관함으로 사용합니다. (키 발급: [L0 가이드](L0-API-인증-및-키-발급-가이드#naver-apihub))

> **실습 정보 한눈에 보기**
> - **난이도**: ★★☆☆☆ (초중급)
> - **필수 준비물**: Google 계정 + **NCP NAVER API HUB 키 2종** (`NCP_API_KEY_ID`, `NCP_API_KEY`)
> - **Track A 방식**: Google Sheets(Apps Script)가 네이버 검색 API(뉴스·블로그·웹문서)를 호출해 시트에 적재하고, 웹 AI(Claude/ChatGPT/Gemini)가 **자사·경쟁사 노출 순위와 주요 기사 요약**을 작성합니다.

> 마지막 확인일: 2026-12-07 | 대상: NCP NAVER API HUB 검색 API · Google Sheets · 웹 AI 3종

> [!NOTE]
> **쇼핑 검색 API 종료 안내**: 네이버 쇼핑 검색 API는 2026년 7월 31일 종료되었으며 NAVER API HUB 이관 대상에서도 제외되었습니다([네이버 공식 이관 공지](https://developers.naver.com/notice/article/32530)). 본 실습은 **뉴스 · 블로그 · 웹문서** 검색으로 진행하며, 쇼핑 분야 트렌드가 필요하면 [Lab A3(Data Lab)](A3-실습-Sheets웹AI-네이버-데이터랩)의 쇼핑 인사이트를 활용하세요.

> [!CAUTION]
> **🔒 키 보안 필수 수칙**: 발급받은 `NCP_API_KEY_ID`와 `NCP_API_KEY`를 **절대 코드 본문(`const KEY = "..."`)에 직접 적지 마세요!** 반드시 Apps Script **프로젝트 설정 → 스크립트 속성**(Script Properties)에만 저장하고, 공유 시트 편집 권한도 최소화하세요.

---

## 🎯 오늘의 미션 & 완성 모습
1. 핵심 키워드(예: 우리 제품군/브랜드)를 검색했을 때 **네이버 뉴스 · 블로그 · 웹문서 상위 20위 결과**를 시트로 수집합니다.
2. 웹 AI 스킬이 **우리 브랜드가 몇 위에 노출되는지, 경쟁사가 어떤 메시지로 상단을 점유하고 있는지** 요약 리포트를 뽑아줍니다.

---

## 🔑 Step 1. 인증·키 발급 체크
아직 키가 없다면 [L0. 공통 인증 가이드 — 3. NCP NAVER API HUB](L0-API-인증-및-키-발급-가이드#naver-apihub)에서 키 2종을 먼저 발급받으세요.

- [ ] NCP 콘솔에서 **NAVER 검색 API**를 체크해 Application을 등록했다.
- [ ] Apps Script **프로젝트 설정 → 스크립트 속성**에 `NCP_API_KEY_ID`, `NCP_API_KEY` 2개를 등록했다.
- [ ] [NCP 공식 한도·요금 FAQ](https://guide.ncloud-docs.com/docs/apihub-overview)에서 현재 한시적 무료 정책(검색 카테고리 합산 월 최대 775,000건, 한도 도달 시 호출 차단)과 유료 전환 여부를 확인했다.

---

## 🛠️ Step 2. AI에게 직접 시켜서 만들기

### 2-1. Apps Script 수집기 만들기
웹 AI(ChatGPT / Claude / Gemini)에 아래 빈칸을 채워 코드를 요청해 보세요:
```text
Google Sheets Apps Script 코드를 작성해줘.
- API: NCP NAVER API HUB 검색 API (헤더: X-NCP-APIGW-API-KEY-ID, X-NCP-APIGW-API-KEY)
- 키 보관: 코드에 직접 적지 말고 PropertiesService.getScriptProperties()에서 NCP_API_KEY_ID, NCP_API_KEY를 읽어와줘.
- 조회 조건: 키워드 "[내 모니터링 키워드]", 영역 "[news | blog | webkr 중 선택]", 상위 20건.
- 출력: '네이버검색순위' 시트에 [순위 | HTML 태그 제거된 제목 | 자사브랜드("[우리 브랜드명]") 포함 여부 | 링크 | 발행일/출처] 기록.
- HTTP 429(한도 초과) 발생 시 명확한 안내 에러를 띄워줘.
```

<details>
<summary>💡 막혔을 때만 열기 — 스타터 파일 & 엔드포인트 확인 팁</summary>

- 스타터 참고: `templates/labs/track-a-sheets-web/a2-naver-search.starter.gs` (`TODO 1~2`만 내 키워드와 NCP 콘솔 API 가이드의 실제 엔드포인트로 맞춰 실행)
- *(안내: 해당 `.starter.gs`는 `node --check` 정적 문법 검사만 완료되었으며, 실제 API 응답은 본인 NCP 키로 Google Sheets에서 확인하세요.)*

</details>

### 2-2. 웹 AI 노출 순위 분석 스킬 만들기
시트에 수집된 20행 표를 복사(또는 Gemini `@Google Sheets` 연결)해 아래 지침의 Project/Gem으로 분석합니다:
```text
[역할] 너는 브랜드 홍보·검색 노출 모니터링 담당자다.
[입력] 네이버 검색([뉴스/블로그/웹문서]) 상위 20위 결과 표.
[출력]
1) 자사 브랜드([우리 브랜드명]) 최초 노출 순위 및 총 등장 건수
2) 상위 5위권 주요 키워드·메시지 경향 3줄 요약
3) 부정/리스크 이슈 의심 제목이 있다면 별도 경고 표로 분리
[제약] 표에 없는 기사 본문이나 판매량은 추측하지 말 것.
```

---

## 🚀 Step 3. 실행 검증 & 오류 자가 해결표

| 오류 코드 / 증상 | 원인 | 자가 해결 방법 |
| :--- | :--- | :--- |
| **`HTTP 401` / `403`** | 헤더명 오타(`X-Naver-Client-Id` 혼용) 또는 검색 API 미선택 | NCP 콘솔에서 **NAVER 검색 API** 체크 여부 및 `X-NCP-APIGW-API-KEY-ID`/`X-NCP-APIGW-API-KEY` 헤더명 확인 |
| **`HTTP 429`** | 초당 한도 또는 월간 한도(검색 카테고리 합산 월 775,000건, 한도 도달 시 호출 차단) 초과 | 반복 키워드 사이에 `Utilities.sleep(500)` 추가 및 [NCP 공식 FAQ](https://guide.ncloud-docs.com/docs/apihub-overview)·콘솔 사용량 확인 |
| **제목에 `<b>` 태그 잔존** | 네이버 검색 결과 강조 태그 미제거 | `title.replace(/<[^>]+>/g, '')` 정규식 적용 확인 |
| **사내망 접속·실행 차단** | 사내 보안 정책으로 외부 Apps Script 제한 | IT팀에 Google Workspace Apps Script 사용 가능 여부 확인 또는 [Lab B2(Qoder)](B2-실습-Qoder-네이버-검색-API) 검토 |

---

## 🏆 Step 4. 나만의 업무로 응용 미션 (Challenge)
1. **키워드 5개 일괄 순회**: 시트의 `설정` 탭 A열에 키워드 5개를 적어두고, 반복문(`Utilities.sleep(500)` 포함)으로 한 번에 5개 키워드의 자사 순위를 모아보세요.
2. **뉴스 + 블로그 2개 영역 비교 모니터링**: `CATEGORY`를 `'news'`와 `'blog'` 두 번 호출해 언론 보도(뉴스)와 사용자 후기(블로그)에서의 자사 브랜드 노출 차이를 비교해 보세요.

### 🔗 관련 문서
- **같은 API를 로컬 스킬로 자동화하기**: [Lab B2. 네이버 검색 API 스킬 (Track B · Qoder)](B2-실습-Qoder-네이버-검색-API)
- **함께 보면 좋은 가이드**: [L0. NAVER API HUB 키 발급](L0-API-인증-및-키-발급-가이드#naver-apihub) · [02장. 보안 수칙](02-안전한-AI-활용과-보안-수칙) · [05장. 웹 AI 4대 실무](05-웹AI-4대-실무-문서-메일-엑셀-리서치)

<!-- WIKI_ONLY_START -->
---

| ◀ 이전 장 | 🏠 목차 | 다음 장 ▶ |
| :--- | :---: | ---: |
| [← Lab A1. 구글 트렌드 RSS (Sheets+웹 AI)](A1-실습-Sheets웹AI-구글트렌드-RSS) | [홈으로](Home) | [Lab A3. 네이버 데이터랩 (Sheets+웹 AI) →](A3-실습-Sheets웹AI-네이버-데이터랩) |
<!-- WIKI_ONLY_END -->
