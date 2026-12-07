<!-- WIKI_ONLY_START -->
<a id="top"></a>

[🏠 Home](Home) › **Track B 실습 (로컬 Qoder)** › `Lab B4. 구글 서치콘솔 SEO 스킬 (심화)`

<p>
  <img src="https://img.shields.io/badge/Track%20B-%EB%A1%9C%EC%BB%AC%20Qoder-6D28D9?style=flat-square" alt="Track B">
  <img src="https://img.shields.io/badge/%EB%82%9C%EC%9D%B4%EB%8F%84-%EC%8B%AC%ED%99%94%20%E2%98%85%E2%98%85%E2%98%85%E2%98%85%E2%98%86-7C3AED?style=flat-square" alt="심화">
  <img src="https://img.shields.io/badge/%EC%A4%80%EB%B9%84%EB%AC%BC-%EC%9E%90%EC%82%AC%20%EB%8F%84%EB%A9%94%EC%9D%B8%20%2B%20GCP%20JSON-B91C1C?style=flat-square" alt="도메인+GCP 필수">
  <img src="https://img.shields.io/badge/%EC%86%8C%EC%9A%94-%EC%95%BD%2030%EB%B6%84-0284C7?style=flat-square" alt="30분">
</p>

---
<!-- WIKI_ONLY_END -->

# Lab B4. [심화] Qoder로 Google Search Console 자사 SEO 순위 분석 스킬 만들기

> [!TIP]
> **📦 이 실습 기본 템플릿 다운로드 (압축 풀고 Qoder로 바로 열기)**
> - **다운로드**: [lab-b4-google-search-console.zip 내려받기](https://github.com/Jeongmingz/ai-agent-guidebook/raw/main/templates/labs/zips/lab-b4-google-search-console.zip)
> - **포함 파일**: `README-시작하기.md`, `.qoder/skills/google-search-console-seo/SKILL.md`(스타터), `reference/`(정답 코드), `.gitignore`, `.env.example`, `credentials/`(JSON 키 보관함), `input/` · `output/`
> - **초보자 안내 — `.env`와 `credentials/`가 뭔가요?**: `.env`는 **내 PC에만 두는 설정·비밀번호 메모장**이고, `credentials/`는 Google Cloud에서 내려받은 서비스 계정 JSON 키를 보관하는 안전 폴더입니다. 압축 푼 폴더를 Qoder로 연 뒤 *"`.env.example`을 복사해서 `.env` 만들어줘"*라고 입력하고, 도메인 주소와 JSON 파일 경로만 맞추면 됩니다. (이미 `.gitignore`로 Git 업로드가 차단되어 있으며, 키가 없어도 `--mock`으로 먼저 체험할 수 있습니다. [L0 가이드](L0-API-인증-및-키-발급-가이드#google-search-console))

> **실습 정보 한눈에 보기 (⚠️ 심화 · 도메인 권한 + 서비스 계정 JSON 필수)**
> - **난이도**: ★★★★☆ (심화 — Google Cloud 프로젝트, 서비스 계정 JSON, Search Console 권한 연결이 필요합니다)
> - **필수 준비물**: Qoder + **자사 도메인 소유권이 등록된 Search Console** + Google Cloud 서비스 계정 JSON 키 *(도메인이 없어도 `--mock` 모드로 구조만 먼저 체험 가능)*
> - **검증 수준 (투명 고지)**: 참고 정답 스크립트는 **모의 응답(`--mock`) 및 Python 구문 검증**을 완료했습니다. 실제 조회는 자사 도메인 권한과 `pip install google-auth google-api-python-client` 설치 후 확인하세요.

> 마지막 확인일: 2026-12-07 | 대상: Qoder · Google Search Console API · Google Cloud Service Account

> [!CAUTION]
> **🔒 서비스 계정 JSON 보안 절대 수칙**: 다운로드한 `gsc-service-account.json`은 절대로 작업 폴더 루트에 방치하거나 Git에 올리지 마세요! 반드시 `.gitignore`로 차단된 `credentials/` 폴더에만 두고, GitHub 저장소에는 **Secret Scanning & Push Protection**을 켜두세요.

---

## 🎯 오늘의 미션 & 완성 모습
1. Google Cloud 서비스 계정 JSON으로 자사 도메인의 최근 28일 키워드별 클릭수·노출수·CTR·평균 순위를 로컬에서 자동 조회합니다.
2. "**평균 순위 8~20위 + 노출 높음 + CTR 3% 미만**"인 1페이지 진입 기회 키워드만 자동 추출해 `output/YYYYMMDD_gsc_seo_report.md`를 생성합니다.

---

## 🔑 Step 1. 인증·권한 설정 체크
[L0. 공통 인증 가이드 — 4. Google Search Console API](L0-API-인증-및-키-발급-가이드#google-search-console)의 SVG 안내(①②③)를 따라 3단계를 완료하세요.

- [ ] Google Cloud에서 **Google Search Console API**를 활성화하고 서비스 계정 JSON 키를 `credentials/gsc-service-account.json`에 저장했다.
- [ ] Google Search Console **설정 → 사용자 및 권한**에 서비스 계정 이메일(`client_email`)을 추가했다(조회 전용: 제한됨/전체 권한 권장).
- [ ] `.env`에 `GSC_SERVICE_ACCOUNT_JSON`, `GSC_SITE_URL`을 등록하고 `.gitignore` 차단을 확인했다.

---

## 🛠️ Step 2. 스스로 빈칸 채우고 Qoder에게 시켜 만들기

1. `templates/labs/b4-google-search-console/SKILL.starter.md`를 `.qoder/skills/gsc-seo-rank-audit/SKILL.md`로 복사해 `TODO` 구간(개선 목표 순위 범위)을 채웁니다.
2. Qoder **Agent 모드**에 아래 프롬프트를 입력해 스크립트를 만들어 보세요:
   ```text
   .qoder/skills/gsc-seo-rank-audit/SKILL.md를 읽고,
   Google Search Console API(searchanalytics.query)로 자사 도메인 키워드 순위를 조회하는
   Python 스크립트(scripts/fetch_gsc_rank.py)를 만들어줘.
   [필수 요구사항]
   1) .env의 GSC_SERVICE_ACCOUNT_JSON, GSC_SITE_URL만 읽고, 테스트용 --mock 모드를 먼저 지원할 것.
   2) 평균 순위 8~20위 & CTR 3% 미만인 키워드에 '★ 2페이지 진입 기회' 배지를 붙인 마크다운 표를 출력할 것.
   3) JSON 키 내용은 절대 로그나 출력 파일에 노출하지 말 것.
   ```
3. 먼저 `--mock` 모드로 필터링 로직을 검증한 뒤, 실제 실행 시 필요한 라이브러리(`pip install google-auth google-api-python-client`)를 설치해 라이브 조회를 수행합니다.

<details>
<summary>💡 막혔을 때만 열기 — 참고 정답 비교 & --mock 실행 명령</summary>

- 참고 정답 경로:
  - `templates/labs/b4-google-search-console/reference/SKILL.md`
  - `templates/labs/b4-google-search-console/reference/fetch_gsc_rank.py`
- 모의 응답 검증 실행:
  ```bash
  python3 templates/labs/b4-google-search-console/reference/fetch_gsc_rank.py --mock
  ```

</details>

---

## 🚀 Step 3. 실행 검증 & 오류 자가 해결표

| 오류 코드 / 증상 | 원인 | 자가 해결 방법 |
| :--- | :--- | :--- |
| **`HTTP 403 User does not have sufficient permission`** | Search Console에 서비스 계정 이메일 미등록 또는 `GSC_SITE_URL` 오타 | [L0 가이드 Step 3](L0-API-인증-및-키-발급-가이드#google-search-console)에서 `client_email` 등록 여부와 `sc-domain:example.com` vs `https://example.com/` 형식 대조 |
| **`ModuleNotFoundError: google`** | Google 클라이언트 라이브러리 미설치 | `pip install google-auth google-api-python-client` 설치 |
| **`HTTP 429`** | 짧은 시간 내 과도한 API 호출 | 일 1회 또는 주 1회 배치로 주기 조정 |
| **`Timeout` / `SSL` / `407 Proxy`** | 사내 방화벽·프록시 차단 | 사내 IT팀에 `www.googleapis.com` 및 `oauth2.googleapis.com` 허용 확인 ([10장](10-Qoder-스킬-Git-팀공유와-사내망-PC-자동화)) |

---

## 🏆 Step 4. 나만의 업무로 응용 미션 (Challenge)
1. **주간 SEO 변동 경보 자동화**: 매주 월요일 [10장 스케줄러](10-Qoder-스킬-Git-팀공유와-사내망-PC-자동화)로 지난주 대비 평균 순위가 3계단 이상 떨어진 키워드를 자동 리포팅하게 확장해 보세요.
2. **랜딩페이지별 매핑**: `dimensions: ["query", "page"]`로 확장해 수정할 실제 URL까지 함께 출력해 보세요.

### 🔗 관련 문서
- **같은 API를 Sheets + 웹 AI로 실습하기**: [Lab A4. 구글 서치콘솔 SEO (Track A)](A4-실습-Sheets웹AI-구글-서치콘솔)
- **함께 보면 좋은 가이드**: [L0. Google Search Console 인증](L0-API-인증-및-키-발급-가이드#google-search-console) · [02장. 보안 수칙](02-안전한-AI-활용과-보안-수칙) · [11장. HTML 대시보드](11-Qoder-로컬-CSV-연동-HTML-대시보드-자동-빌드)

<!-- WIKI_ONLY_START -->
---

| ◀ 이전 장 | 🏠 목차 | 다음 장 ▶ |
| :--- | :---: | ---: |
| [← Lab B3. 네이버 데이터랩 (로컬 Qoder)](B3-실습-Qoder-네이버-데이터랩) | [홈으로](Home) | [Lab B5. 네이버 검색광고 검색량 (심화) →](B5-실습-Qoder-네이버-검색광고) |
<!-- WIKI_ONLY_END -->
