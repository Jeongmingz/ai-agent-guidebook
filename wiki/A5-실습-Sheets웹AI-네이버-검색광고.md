<!-- WIKI_ONLY_START -->
<a id="top"></a>

[🏠 Home](Home) › **Track A 실습 (Sheets + 웹 AI)** › `Lab A5. 네이버 검색광고 키워드 (심화)`

<p>
  <img src="https://img.shields.io/badge/Track%20A-Sheets%20%2B%20%EC%9B%B9%20AI-0969DA?style=flat-square" alt="Track A">
  <img src="https://img.shields.io/badge/%EB%82%9C%EC%9D%B4%EB%8F%84-%EC%8B%AC%ED%99%94%20%E2%98%85%E2%98%85%E2%98%85%E2%98%85%E2%98%85-B91C1C?style=flat-square" alt="심화 최고난도">
  <img src="https://img.shields.io/badge/%EC%A4%80%EB%B9%84%EB%AC%BC-%EB%84%A4%EC%9D%B4%EB%B2%84%20%EA%B2%80%EC%83%89%EA%B4%91%EA%B3%A0%20%EA%B3%84%EC%A0%95-B91C1C?style=flat-square" alt="검색광고 계정 필수">
  <img src="https://img.shields.io/badge/%EC%86%8C%EC%9A%94-%EC%95%BD%2025%EB%B6%84-0284C7?style=flat-square" alt="25분">
</p>

---
<!-- WIKI_ONLY_END -->

# Lab A5. [심화] Google Sheets + 웹 AI로 네이버 월간 검색량 키워드 기획 스킬 만들기

> [!TIP]
> **📦 이 실습 기본 템플릿 다운로드 (바로 시작하기)**
> - **다운로드**: [lab-a5-naver-searchad.zip 내려받기](https://github.com/Jeongmingz/ai-agent-guidebook/raw/main/templates/labs/zips/lab-a5-naver-searchad.zip)
> - **포함 파일**: `README-시작하기.md`, `a5-naver-searchad.starter.gs`(Apps Script 스타터), `prompt-웹AI-분석용.txt`
> - **초보자 안내 — `.env` 대신 어디에 키를 넣나요?**: `.env`는 비밀번호·API 키만 따로 보관하는 파일입니다. Track A(Google Sheets)에서는 `.env` 대신 Apps Script의 **⚙️ 프로젝트 설정 → 스크립트 속성**에 `NAVER_SEARCHAD_CUSTOMER_ID`, `NAVER_SEARCHAD_API_KEY`, `NAVER_SEARCHAD_SECRET_KEY`를 저장합니다. (키 발급: [L0 가이드](L0-API-인증-및-키-발급-가이드#naver-searchad))

> **실습 정보 한눈에 보기 (⚠️ 심화 · 광고 계정 + HMAC 서명)**
> - **난이도**: ★★★★★ (심화 — 네이버 검색광고 API는 `HMAC-SHA256` 서명 생성이 필요해 난이도가 가장 높습니다)
> - **필수 준비물**: **네이버 검색광고 광고주 계정(책임자 권한)** + 키 2개(액세스라이선스·비밀키) + 광고계정 번호(`CUSTOMER_ID`)
> - **비개발자 추천 경로**: HMAC 서명이 어렵다면 **경로 1**(노코드: 검색광고 키워드 도구 엑셀 다운로드)으로 데이터를 내려받아 웹 AI에 바로 분석시키고, 자동화가 필요할 때 **경로 2**(Apps Script HMAC 연동)에 도전하세요!

> 마지막 확인일: 2026-12-07 | 대상: 네이버 검색광고 API (`/keywordstool`) · Google Sheets · 웹 AI 3종

> [!CAUTION]
> **🔒 인증 정보(키 2개 + 고객번호) 보안 필수 수칙**: `NAVER_SEARCHAD_CUSTOMER_ID`, `NAVER_SEARCHAD_API_KEY`, `NAVER_SEARCHAD_SECRET_KEY`는 절대 코드나 시트 셀에 적지 말고 Apps Script **스크립트 속성**에만 저장하세요. 특히 `SECRET_KEY`는 서명 계산에만 사용합니다.

---

## 🎯 오늘의 미션 & 완성 모습
1. 핵심 시드 키워드 2~3개로부터 **네이버 월간 실제 PC·모바일 검색량과 경쟁 정도**(낮음/중간/높음)를 50개 연관 키워드 표로 수집합니다.
2. 웹 AI 스킬이 "검색량은 충분하면서 경쟁이 낮은 롱테일 키워드 TOP 10"을 뽑아 다음 달 블로그·콘텐츠 캘린더 초안을 완성합니다.

---

## 🔑 Step 1. 인증·키 발급 체크
[L0. 공통 인증 가이드 — 5. 네이버 검색광고 API](L0-API-인증-및-키-발급-가이드#naver-searchad)에서 키 2개 발급 및 광고계정 번호 확인 절차를 확인하세요. ([광고주센터 도움말](https://ads.naver.com/help/faq/1669))

- [ ] [네이버 검색광고](https://searchad.naver.com) 로그인 후 `광고주센터 → 검색광고 → 도구 → SA API 사용 관리`에서 액세스라이선스·비밀키 2개를 발급받고, 화면의 광고계정 번호(`CUSTOMER_ID`)를 확인했다.
- [ ] Apps Script 스크립트 속성에 3개 값(`CUSTOMER_ID`, `API_KEY`, `SECRET_KEY`)을 등록했다.

---

## 🛠️ Step 2. 직접 수집하고 웹 AI 콘텐츠 기획 스킬 만들기

### 경로 1 (추천 · 노코드 1분): 키워드 도구 엑셀 다운로드
1. 네이버 검색광고 `[도구] → [키워드 도구]`에서 시드 키워드 3개를 조회하고 **다운로드**(엑셀)를 누릅니다.
2. 다운로드한 파일에서 불필요한 헤더만 정리한 뒤 ChatGPT Data Analysis 또는 Claude에 업로드합니다.

### 경로 2 (심화 · Apps Script HMAC-SHA256 API 연동)
웹 AI에 아래 프롬프트를 입력해 HMAC 서명 함수와 호출 코드를 직접 만들어 보세요:
```text
Google Sheets Apps Script에서 네이버 검색광고 API(GET https://api.searchad.naver.com/keywordstool)를 호출하는 코드를 작성해줘.
- 인증: PropertiesService에서 NAVER_SEARCHAD_CUSTOMER_ID, NAVER_SEARCHAD_API_KEY, NAVER_SEARCHAD_SECRET_KEY를 읽어와줘.
- 서명: Utilities.computeHmacSha256Signature(timestamp + ".GET./keywordstool", secretKey) 후 Utilities.base64Encode()로 X-Signature 생성.
- 파라미터: hintKeywords="[내 시드 키워드, 쉼표 구분]", showDetail=1
- 출력: '검색광고키워드' 시트에 상위 50개 [연관키워드 | 월간PC검색수 | 월간모바일검색수 | 경쟁정도] 저장.
```

<details>
<summary>💡 막혔을 때만 열기 — 스타터 파일 참고</summary>

- HMAC 서명 문자열(`timestamp + "." + method + "." + uri`) 조합에서 오류가 나면 `templates/labs/track-a-sheets-web/a5-naver-searchad.starter.gs`를 열어 `TODO 1`(`HINT_KEYWORDS`)만 수정해 실행해 보세요.
- *(안내: `.starter.gs`는 `node --check` 정적 문법 검사만 완료되었습니다.)*

</details>

### 2-3. 웹 AI "롱테일 키워드 콘텐츠 기획" 스킬 만들기
```text
[역할] 너는 B2B/B2C 콘텐츠 마케팅 기획자다.
[입력] 네이버 검색광고 연관 키워드 표 (월간 PC·모바일 검색량, 경쟁정도 포함).
[처리]
1) '< 10'으로 표기된 검색량은 소량(5)으로 간주하고, PC+모바일 총검색량이 높으면서 경쟁정도가 '낮음' 또는 '중간'인 상위 10개를 선별.
2) 선별된 10개 키워드로 4주치 블로그/뉴스레터 콘텐츠 캘린더 표([주차 | 타깃 키워드 | 예상 검색의도 | 콘텐츠 제목안]) 작성.
3) 검색량 데이터를 임의로 수정하거나 없는 수치를 추가하지 말 것.
```

---

## 🚀 Step 3. 실행 검증 & 오류 자가 해결표

| 오류 코드 / 증상 | 원인 | 자가 해결 방법 |
| :--- | :--- | :--- |
| **`HTTP 403` / `Invalid Signature`** | 서명 원문에 쿼리스트링(`?hintKeywords=...`)을 포함했거나 키 오타 | 서명 대상 `uri`는 반드시 **`/keywordstool`만** 넣어야 함(물음표 뒤 파라미터 제외!) |
| **`HTTP 400`** | 시드 키워드에 띄어쓰기 포함 또는 5개 초과 | 키워드 내 공백을 제거하고 쉼표로 최대 5개까지만 입력 (`업무자동화,AI에이전트`) |
| **`HTTP 429`** | 짧은 시간 내 연속 대량 호출 | 반복 호출 시 `Utilities.sleep(1000)` 추가 |
| **사내망/계정 차단** | 회사 광고 계정 접근 권한 없음 | 마케팅팀 공용 조회 권한 요청 또는 경로 1(CSV 전달받아 웹 AI 분석) 활용 |

---

## 🏆 Step 4. 나만의 업무로 응용 미션 (Challenge)
1. **모바일 비중 분석**: 모바일 검색량 비율이 80% 이상인 키워드만 필터링해 "모바일 카드뉴스/쇼츠 기획안"으로 연결해 보세요.
2. **데이터랩 결합**: 여기서 발굴한 상위 5개 키워드를 [Lab A3(데이터랩)](A3-실습-Sheets웹AI-네이버-데이터랩)에 넣어 상승세인지 하락세인지까지 교차 검증해 보세요.

### 🔗 관련 문서
- **같은 API를 로컬 스킬로 자동화하기**: [Lab B5. 네이버 검색광고 스킬 (Track B · Qoder)](B5-실습-Qoder-네이버-검색광고)
- **함께 보면 좋은 가이드**: [L0. 네이버 검색광고 키 발급](L0-API-인증-및-키-발급-가이드#naver-searchad) · [02장. 보안 수칙](02-안전한-AI-활용과-보안-수칙) · [12장. 템플릿 모음](12-트랙별-복붙-템플릿과-프롬프트-모음)

<!-- WIKI_ONLY_START -->
---

| ◀ 이전 장 | 🏠 목차 | 다음 장 ▶ |
| :--- | :---: | ---: |
| [← Lab A4. 구글 서치콘솔 SEO (심화)](A4-실습-Sheets웹AI-구글-서치콘솔) | [홈으로](Home) | [Lab B1. 구글 트렌드 RSS (로컬 Qoder) →](B1-실습-Qoder-구글트렌드-RSS) |
<!-- WIKI_ONLY_END -->
