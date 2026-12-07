<!-- WIKI_ONLY_START -->
<a id="top"></a>

[🏠 Home](Home) › **실전 API 실습 공통** › `L0. API 인증 및 키 발급 완벽 가이드`

<p>
  <img src="https://img.shields.io/badge/Labs-%EA%B3%B5%ED%86%B5%20%EC%9D%B8%EC%A6%9D%20%EA%B0%80%EC%9D%B4%EB%93%9C-0F172A?style=flat-square" alt="공통 인증">
  <img src="https://img.shields.io/badge/%EB%82%9C%EC%9D%B4%EB%8F%84-%ED%95%84%EC%88%98%20%EC%B0%B8%EC%A1%B0-B91C1C?style=flat-square" alt="필수 참조">
  <img src="https://img.shields.io/badge/%ED%99%95%EC%9D%B8%EC%9D%BC-2026--12--07-0284C7?style=flat-square" alt="확인일">
</p>

---
<!-- WIKI_ONLY_END -->

# L0. API 인증 및 키 발급 완벽 가이드 (공통 단일 원본)

> **이 장의 역할**
> Track A(Google Sheets + 웹 AI)와 Track B(로컬 Qoder)의 **실습 10편**(A1~A5, B1~B5)이 공통으로 참조하는 **인증·키 발급·한도·보안 단일 가이드**입니다.
> API 화면이나 정책이 바뀌면 이 페이지 한 곳만 수정하면 모든 실습에 바로 반영됩니다.

> 마지막 확인일: 2026-12-07 | 대상: Google Trends RSS · NCP NAVER API HUB · Google Search Console API · 네이버 검색광고 API

---

## 0. 시작 전 필수 보안 수칙 (API 키·JSON 유출 방지)

> [!CAUTION]
> **API 키, 비밀키(Secret Key), Google 서비스 계정 `.json` 파일은 회사 계정 비밀번호와 똑같습니다.**
> 1. **코드에 직접 적지 마세요**: Track B는 `.env` 파일(또는 `credentials/` 폴더), Track A(Google Apps Script)는 `PropertiesService.getScriptProperties()`에만 저장합니다.
> 2. **절대 Git에 커밋하지 마세요**: `templates/labs/.gitignore`를 작업 폴더에 먼저 복사해 `.env`와 `*service-account*.json`이 원천 차단되게 하세요.
> 3. **GitHub Secret Scanning 켜기**: 팀 저장소라면 GitHub **Settings → Code security → Secret scanning & Push protection**을 활성화해 실수로 키가 올라가는 것을 자동 차단하세요.
> 4. **유출 의심 시 즉시 재발급**: 실수로 키가 노출되면 파일 삭제만 하지 말고 **발급 콘솔에서 즉시 기존 키를 폐기하고 재발급**하세요.

> [!TIP]
> **💡 `.env` 파일이 뭔가요? (비개발자 30초 이해)**
> - `.env`(닷이엔브이)는 코드와 분리해 **내 PC에만 보관하는 API 비밀번호 메모장** 파일입니다. (`KEY=값` 형식으로 한 줄씩 적어두면 Python 스크립트가 자동으로 읽어 사용합니다.)
> - **왜 탐색기에서 안 보이나요?**: 파일명이 점(`.`)으로 시작하면 macOS·Windows에서 기본적으로 숨김 파일로 처리됩니다. 각 실습 최상단의 **실습 기본 템플릿**(`.zip`)을 내려받아 압축을 푼 뒤 **Qoder로 폴더를 열면 좌측에 `.env.example`이 바로 보입니다.** (탐색기 단축키: macOS `Cmd + Shift + .` / Windows `보기 → 표시 → 숨긴 항목`)
> - **10초 만에 만드는 법**: Qoder 채팅창에 *"`.env.example`을 복사해서 `.env` 파일 만들어줘"*라고 입력한 뒤, 생성된 `.env`의 `your_...` 부분만 본인 키로 바꾸고 저장하세요.
> - **Track A(Google Sheets)는?**: PC에 `.env`를 만들지 않고, Apps Script의 **⚙️ 프로젝트 설정 → 스크립트 속성**을 비밀번호 보관함으로 사용합니다.

---

## 1. 5대 데이터 소스 한눈에 보기 (난이도 · 준비물 · 한도)

| 번호 | 데이터 소스 | 난이도 | 필수 사전 준비물 | 한도 · 요금 · 성격 (확인일: 2026-12-07) | 해당 실습 |
| :--- | :--- | :---: | :--- | :--- | :--- |
| **1** | **구글 트렌드 급상승 RSS** | ★☆☆☆☆ (기초) | **없음** (키 불필요) | **비공식 공개 RSS 피드** (무료, 단 구글이 예고 없이 주소·형식 변경 가능) | [A1](A1-실습-Sheets웹AI-구글트렌드-RSS) · [B1](B1-실습-Qoder-구글트렌드-RSS) |
| **2** | **네이버 검색 API** (뉴스·블로그·웹문서) | ★★☆☆☆ (초중급) | NCP 계정 | **현재 한시적 무료** · 검색 카테고리 합산 **월 최대 775,000건** (한도 도달 시 호출 차단) · 유료 전환 여부는 [NCP 공식 FAQ](https://guide.ncloud-docs.com/docs/apihub-overview) 확인 | [A2](A2-실습-Sheets웹AI-네이버-검색-API) · [B2](B2-실습-Qoder-네이버-검색-API) |
| **3** | **네이버 데이터랩 API** (검색어 트렌드·쇼핑 인사이트) | ★★☆☆☆ (초중급) | NCP 계정 (2번과 동일 키 공유) | **현재 한시적 무료** · 검색어 트렌드 / 쇼핑 인사이트 **각 월 최대 50,000건** (한도 도달 시 호출 차단) · [NCP 공식 FAQ](https://guide.ncloud-docs.com/docs/apihub-overview) 확인 | [A3](A3-실습-Sheets웹AI-네이버-데이터랩) · [B3](B3-실습-Qoder-네이버-데이터랩) |
| **4** | **Google Search Console API** | ★★★★☆ (심화) | **자사 도메인 소유권** + Google Cloud 계정 | 무료(조회 API 할당량 내) · 자사 소유 사이트 SEO 순위 전용 | [A4](A4-실습-Sheets웹AI-구글-서치콘솔) · [B4](B4-실습-Qoder-구글-서치콘솔) |
| **5** | **네이버 검색광고 API** | ★★★★★ (심화) | **네이버 검색광고 광고주 계정** (책임자 권한) | 무료 · 키 2개(액세스라이선스·비밀키) + 광고계정 번호(`CUSTOMER_ID`) · HMAC-SHA256 서명 필수 | [A5](A5-실습-Sheets웹AI-네이버-검색광고) · [B5](B5-실습-Qoder-네이버-검색광고) |

> [!NOTE]
> **제외된 API 안내 (확인일: 2026-12-07)**:
> - **Google Custom Search JSON API**: 신규 고객 가입이 영구 중단되었으며 2027년 1월 1일 완전 종료 예정이라 실습에서 제외했습니다. ([Google 공식 문서](https://developers.google.com/custom-search/v1/overview))
> - **네이버 쇼핑 검색 API**: 2026년 7월 31일 종료되었으며 NAVER API HUB 이관 대상에서도 제외되었습니다. ([네이버 공식 이관 공지](https://developers.naver.com/notice/article/32530)) *(쇼핑 분야 트렌드 분석은 별도 제공되는 **Data Lab 쇼핑 인사이트**를 사용하세요.)*
> - **네이버 실시간 급상승 검색어(실검)**: 서비스가 공식 종료되어 API가 존재하지 않습니다.

---

## 2. 구글 트렌드 급상승 RSS 확인 (무인증 · 0분 시작) {#google-trends-rss}

> [!WARNING]
> **비공식 공개 피드 안내**: `https://trends.google.com/trending/rss?geo=KR`는 구글 공식 유료 API가 아니라 Google Trends 웹페이지가 제공하는 **공개 RSS 피드**입니다. 별도 키 없이 무료로 쓸 수 있어 입문 실습에 최적이지만, 향후 구글 정책에 따라 주소나 XML 구조가 예고 없이 바뀔 수 있습니다.

1. 브라우저에서 [Google Trends 한국 실시간 인기](https://trends.google.com/trending?geo=KR)를 열어 현재 급상승 검색어가 표시되는지 확인합니다.
2. 바로 아래 RSS 주소를 브라우저 주소창에 넣어 XML 텍스트가 보이면 준비 완료입니다:
   ```text
   https://trends.google.com/trending/rss?geo=KR
   ```

![Google Trends 한국 실시간 인기 포털 화면 (캡처일: 2026-12-07)](assets/labs/portal-google-trends.png)

- **확인 완료 체크**: 브라우저에서 RSS XML의 `<title>`과 `<ht:approx_traffic>` 항목이 보이면 [Lab A1](A1-실습-Sheets웹AI-구글트렌드-RSS) 또는 [Lab B1](B1-실습-Qoder-구글트렌드-RSS)으로 이동하세요.

---

## 3. NCP NAVER API HUB 키 발급 (네이버 검색 · 데이터랩 공용) {#naver-apihub}

> [!IMPORTANT]
> **신규 발급 경로 및 요금·한도 정책 (확인일: 2026-12-07)**:
> - 네이버 검색 API(뉴스·블로그·웹문서 등)와 데이터랩 API는 **네이버 클라우드 플랫폼(NCP) NAVER API HUB**로 이관되었으며, **쇼핑 검색 API는 2026년 7월 31일 종료 및 이관 제외**되었습니다. ([네이버 공식 이관 공지](https://developers.naver.com/notice/article/32530))
> - **요금 및 월 호출 한도**: 현재 **한시적 무료**로 제공되며, 검색은 카테고리 합산 **월 최대 775,000건**, 데이터랩은 검색어 트렌드·쇼핑 인사이트 **각 월 최대 50,000건**입니다. 월 한도에 도달하면 추가 호출이 **차단**됩니다. 향후 유료 전환 여부와 세부 정책은 [NCP 공식 한도·요금 FAQ](https://guide.ncloud-docs.com/docs/apihub-overview) 및 [NAVER API HUB 공식 페이지](https://www.ncloud.com/product/applicationService/naverApiHub)에서 확인하세요.
> - **이용약관 주의**: 수집한 네이버 검색·트렌드 데이터의 무단 재판매·재배포는 약관 위반입니다.

### Step 1. 공개 포털에서 이용 신청 시작
1. [NCP NAVER API HUB](https://www.ncloud.com/product/applicationService/naverApiHub)에 접속해 **신청하기** 또는 우측 상단 **콘솔**을 클릭해 로그인합니다.

![NCP NAVER API HUB 공개 포털 화면 (캡처일: 2026-12-07)](assets/labs/portal-naver-apihub.png)

### Step 2. 로그인 후 콘솔에서 Application 등록 및 키 2종 복사
아래 콘솔 안내 목업의 ① → ② → ③ 순서대로 진행합니다.

![NCP NAVER API HUB 로그인 콘솔 키 발급 가이드 (확인일: 2026-12-07)](assets/labs/auth-naver-apihub-console.svg)

1. **① 좌측 메뉴**: `All Services` → `Application Services` → **`NAVER API HUB`** 선택
2. **② Application 등록**: **`+ Application 등록`** 클릭 후 사용할 API에서 `NAVER 검색 API`(뉴스·블로그·웹문서 등, 쇼핑 검색 제외)와 `Data Lab`(검색어 트렌드 · 쇼핑 인사이트) 체크
3. **③ 인증 키 2종 복사**: 생성된 앱의 **인증 정보**에서 아래 두 값을 복사해 `.env`(또는 Apps Script 속성)에 저장합니다.
   - `NCP_API_KEY_ID` → HTTP 헤더 `X-NCP-APIGW-API-KEY-ID`
   - `NCP_API_KEY` → HTTP 헤더 `X-NCP-APIGW-API-KEY`

> [!NOTE]
> **기존 네이버 개발자센터 키 보유자 참고**: 기존에 발급받은 `X-Naver-Client-Id` / `X-Naver-Client-Secret` (`openapi.naver.com`)은 유예 기간 종료 전까지만 동작하므로, 신규 실습은 모두 NAVER API HUB 기준으로 진행하는 것을 권장합니다.

---

## 4. Google Search Console API 인증 (자사 도메인 소유권 + 서비스 계정 JSON) {#google-search-console}

> [!WARNING]
> **심화 사전 조건 (★★★★☆)**: 이 실습은 **우리 회사(또는 본인)가 소유권을 인증한 웹사이트 도메인**이 Google Search Console에 등록되어 있어야 실제 데이터를 조회할 수 있습니다. (소유 도메인이 없다면 Track B의 `--mock` 모드로 구조만 먼저 체험할 수 있습니다.)

### Step 1. Search Console 속성(도메인) 등록 확인
1. [Google Search Console 공식 페이지](https://search.google.com/search-console/about)에서 **시작하기**를 눌러 자사 사이트 속성이 이미 등록·인증되어 있는지 확인합니다. (신규 등록 시 DNS TXT 레코드 인증이 필요하므로 사내 IT/마케팅 담당자에게 확인하세요.)

![Google Search Console 공개 시작 화면 (캡처일: 2026-12-07)](assets/labs/portal-gsc-about.png)

### Step 2. Google Cloud Console에서 API 활성화 & 서비스 계정 JSON 다운로드
1. [Google Cloud Console](https://console.cloud.google.com)에 로그인하고 아래 ① → ② → ③ 순서로 진행합니다. ([공식 API 문서](https://developers.google.com/webmaster-tools))

![Google Cloud 서비스 계정 및 JSON 키 발급 가이드 (확인일: 2026-12-07)](assets/labs/auth-gcp-service-account.svg)

### Step 3. Search Console에 서비스 계정 이메일 권한 부여 (필수!)
서비스 계정 JSON만 만들고 Search Console에 사용자를 추가하지 않으면 호출 시 **`403 Permission Denied`** 오류가 납니다. 아래 ① → ② → ③ 순서로 연결하세요.

![Google Search Console 서비스 계정 사용자 추가 가이드 (확인일: 2026-12-07)](assets/labs/auth-gsc-add-user.svg)

- **최소 권한 원칙**: 검색어 순위·클릭수 조회(`searchanalytics.query`)만 한다면 **제한됨(Restricted)** 또는 **전체(Full)** 권한으로 충분합니다.

---

## 5. 네이버 검색광고 API 키 2개 발급 + 광고계정 번호 확인 (광고주 계정 필수) {#naver-searchad}

> [!WARNING]
> **심화 사전 조건 (★★★★★)**: **네이버 검색광고 광고주 계정**(책임자 권한)이 필요합니다. 또한 모든 요청에 **HMAC-SHA256 서명**(`X-Signature`)을 생성해 넣어야 합니다.
> - **공식 접속 주소**: [네이버 검색광고](https://searchad.naver.com) · [광고주센터 SA API 도움말](https://ads.naver.com/help/faq/1669) · [공식 API 문서](https://naver.github.io/searchad-apidoc/)

### Step 1. 공식 API 문서 구조 확인
[네이버 검색광고 API 공식 문서](https://naver.github.io/searchad-apidoc/)에서 기본 Service URL(`https://api.searchad.naver.com`)과 키워드 도구 엔드포인트(`/keywordstool`)를 확인할 수 있습니다.

![네이버 검색광고 공식 API 문서 포털 화면 (캡처일: 2026-12-07)](assets/labs/portal-naver-searchad-apidoc.png)

### Step 2. 로그인 후 `광고주센터 → 검색광고 → 도구 → SA API 사용 관리`에서 키 2개 발급 + 고객번호 확인
아래 ① → ② → ③ 순서로 **발급되는 키 2개**(액세스라이선스 · 비밀키)와 화면에 표시되는 **광고계정 번호**(`CUSTOMER_ID`)를 확인해 `.env`에만 저장합니다.

![네이버 검색광고 SA API 사용 관리 키 2개 발급 및 광고계정 번호 확인 가이드 (확인일: 2026-12-07)](assets/labs/auth-naver-searchad-api.svg)

1. `NAVER_SEARCHAD_CUSTOMER_ID` → 화면에 표시되는 **광고계정 번호** (HTTP 헤더 `X-Customer`)
2. `NAVER_SEARCHAD_API_KEY` → 발급받은 **액세스라이선스** (HTTP 헤더 `X-API-KEY`)
3. `NAVER_SEARCHAD_SECRET_KEY` → 발급받은 **비밀키** (`X-Signature` HMAC-SHA256 서명 생성 전용 — 헤더에 원문을 직접 넣지 않음!)

---

## 6. 공통 오류 2종 미리 알기 (429 한도 초과 · 사내망 차단)

| 오류 증상 | 원인 | 해결 방법 |
| :--- | :--- | :--- |
| **`HTTP 429 Too Many Requests`** | 초당/일일 호출 한도 초과 | 반복문 사이에 `0.5~1초` 대기(`time.sleep(0.5)` / `Utilities.sleep(500)`)를 넣고, 대량 키워드는 하루 배치 횟수를 분산 |
| **`Timeout` / `SSL Error` / `407 Proxy`** | 사내 방화벽·프록시·VPN이 외부 API 도메인 차단 | 사내 IT팀에 호출 대상 도메인(`trends.google.com`, `naverapihub.apigw.ntruss.com`, `api.searchad.naver.com` 등) 허용 여부 문의 ([10장 사내망 가이드](10-Qoder-스킬-Git-팀공유와-사내망-PC-자동화) 참고) |

---

## 7. 다음 단계 — 내 트랙의 첫 실습 시작하기
- **🌐 Track A (Google Sheets + 웹 AI) 첫 실습**: [Lab A1. 구글 트렌드 급상승 RSS 브리핑 스킬](A1-실습-Sheets웹AI-구글트렌드-RSS)
- **🖥️ Track B (로컬 Qoder) 첫 실습**: [Lab B1. 구글 트렌드 급상승 RSS 자동 수집 스킬](B1-실습-Qoder-구글트렌드-RSS)
- **🔒 함께 볼 기본 가이드**: [00장. 시작 전 PC 초기 세팅 (Python·Git·Qoder)](00-시작-전-PC-초기-세팅-가이드) · [02장. 안전한 AI 활용과 보안 수칙](02-안전한-AI-활용과-보안-수칙) · [12장. 템플릿 및 실습 키트 모음](12-트랙별-복붙-템플릿과-프롬프트-모음) · [13장. 공식 링크 모음](13-공식-링크-및-참고-자료-모음)

<!-- WIKI_ONLY_START -->
---

| ◀ 이전 장 | 🏠 목차 | 다음 장 ▶ |
| :--- | :---: | ---: |
| [← 🏠 가이드북 대문](Home) | [홈으로](Home) | [Lab A1. 구글 트렌드 RSS (Sheets+웹 AI) →](A1-실습-Sheets웹AI-구글트렌드-RSS) |
<!-- WIKI_ONLY_END -->
