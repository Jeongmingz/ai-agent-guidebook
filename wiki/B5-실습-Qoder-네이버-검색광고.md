<!-- WIKI_ONLY_START -->
<a id="top"></a>

[🏠 Home](Home) › **Track B 실습 (로컬 Qoder)** › `Lab B5. 네이버 검색광고 검색량 스킬 (심화)`

<p>
  <img src="https://img.shields.io/badge/Track%20B-%EB%A1%9C%EC%BB%AC%20Qoder-6D28D9?style=flat-square" alt="Track B">
  <img src="https://img.shields.io/badge/%EB%82%9C%EC%9D%B4%EB%8F%84-%EC%8B%AC%ED%99%94%20%E2%98%85%E2%98%85%E2%98%85%E2%98%85%E2%98%85-B91C1C?style=flat-square" alt="심화 최고난도">
  <img src="https://img.shields.io/badge/%EC%A4%80%EB%B9%84%EB%AC%BC-%EA%B2%80%EC%83%89%EA%B4%91%EA%B3%A0%20%EA%B3%84%EC%A0%95%20%2B%20HMAC-B91C1C?style=flat-square" alt="검색광고 계정 필수">
  <img src="https://img.shields.io/badge/%EC%86%8C%EC%9A%94-%EC%95%BD%2030%EB%B6%84-0284C7?style=flat-square" alt="30분">
</p>

---
<!-- WIKI_ONLY_END -->

# Lab B5. [심화] Qoder로 네이버 검색광고 월간 검색량 조회 스킬 만들기

> [!TIP]
> **📦 이 실습 기본 템플릿 다운로드 (압축 풀고 Qoder로 바로 열기)**
> - **다운로드**: [lab-b5-naver-searchad-keyword.zip 내려받기](https://github.com/Jeongmingz/ai-agent-guidebook/raw/main/templates/labs/zips/lab-b5-naver-searchad-keyword.zip)
> - **포함 파일**: `README-시작하기.md`, `.qoder/skills/naver-searchad-keyword/SKILL.md`(스타터), `reference/`(정답 코드), `.gitignore`, `.env.example`, `input/` · `output/`
> - **초보자 안내 — `.env` 파일이 뭔가요?**: `.env`는 코드와 분리해 **내 PC에만 보관하는 API 비밀번호 메모장**입니다. 압축 푼 폴더를 Qoder로 열면 좌측에 `.env.example`이 바로 보이며, Qoder에 *"`.env.example`을 복사해서 `.env` 만들어줘"*라고 입력한 뒤 발급받은 키 2개(액세스라이선스·비밀키)와 광고계정 번호(`CUSTOMER_ID`)를 넣으면 됩니다. (이미 `.gitignore`가 포함돼 Git에 올라가지 않으며, 키가 없어도 `--mock --self-test`로 서명과 출력을 먼저 검증할 수 있습니다. [L0 가이드](L0-API-인증-및-키-발급-가이드#naver-searchad))

> **실습 정보 한눈에 보기 (⚠️ 심화 · 광고주 계정 + HMAC-SHA256 서명)**
> - **난이도**: ★★★★★ (심화 — 3종 키 인증과 `HMAC-SHA256` 서명 알고리즘이 필요합니다)
> - **필수 준비물**: Qoder + **네이버 검색광고 광고주 계정(책임자 권한)** 키 2개(액세스라이선스·비밀키) + 광고계정 번호(`CUSTOMER_ID`) *(계정이 없어도 `--mock --self-test`로 서명 알고리즘과 출력 구조를 검증해 볼 수 있습니다)*
> - **검증 수준 (투명 고지)**: 참고 정답 스크립트는 **모의 응답(`--mock`) + HMAC-SHA256 서명 알고리즘 단위 검증**(`--self-test`)을 완료했습니다. 실제 API 호출은 본인 광고주 키를 `.env`에 입력한 뒤 확인하세요.

> 마지막 확인일: 2026-12-07 | 대상: Qoder · 네이버 검색광고 API (`/keywordstool`) · Python 3

> [!CAUTION]
> **🔒 인증 정보(키 2개 + 고객번호) 보안 절대 수칙**: `NAVER_SEARCHAD_SECRET_KEY`가 노출되면 광고 계정 API 권한이 탈취될 수 있습니다. 반드시 `.gitignore`로 차단된 `.env`에만 저장하고, **서명 계산 함수 내부에서만 사용하며 절대 로그나 HTTP 헤더에 원문을 출력하지 마세요.**

---

## 🎯 오늘의 미션 & 완성 모습
1. 시드 키워드 2~5개를 입력하면 **HMAC-SHA256 서명**을 자동 생성해 네이버 검색광고 `/keywordstool` API를 호출합니다.
2. `< 10` 같은 특수 문자열 검색량을 안전하게 정제해 **월간 총 검색량(PC + 모바일) 순위와 경쟁도 표**를 자동 생성하는 Qoder 스킬을 완성합니다.

---

## 🔑 Step 1. 키 2개 발급 + 광고계정 번호 확인
[L0. 공통 인증 가이드 — 5. 네이버 검색광고 API](L0-API-인증-및-키-발급-가이드#naver-searchad)의 SVG 안내(①②③)를 따라 `광고주센터 → 검색광고 → 도구 → SA API 사용 관리`에서 발급받은 키 2개와 광고계정 번호를 `.env`에 저장하세요. ([광고주센터 도움말](https://ads.naver.com/help/faq/1669))

- [ ] `.env`에 `NAVER_SEARCHAD_CUSTOMER_ID`(광고계정 번호), `NAVER_SEARCHAD_API_KEY`(액세스라이선스), `NAVER_SEARCHAD_SECRET_KEY`(비밀키)를 등록했다.
- [ ] `.gitignore`에 `.env`가 포함되어 있고 Git 상태(`git status`)에 `.env`가 뜨지 않는다.

---

## 🛠️ Step 2. 스스로 빈칸 채우고 Qoder에게 시켜 만들기

1. `templates/labs/b5-naver-searchad-keyword/SKILL.starter.md`를 `.qoder/skills/naver-searchad-keyword-volume/SKILL.md`로 복사해 시드 키워드 `TODO`를 채웁니다.
2. Qoder **Agent 모드**에 아래 프롬프트를 입력해 서명 함수와 단위 테스트까지 함께 만들어 보세요:
   ```text
   .qoder/skills/naver-searchad-keyword-volume/SKILL.md를 읽고,
   Python 3 표준 라이브러리(hmac, hashlib, base64, urllib.request)만으로
   네이버 검색광고 API(GET https://api.searchad.naver.com/keywordstool)를 호출하는
   스크립트(scripts/fetch_naver_searchad.py)를 만들어줘.
   [필수 요구사항]
   1) 서명 원문은 "{timestamp_ms}.GET./keywordstool" (쿼리스트링 제외!)로 HMAC-SHA256 + Base64 생성.
   2) --self-test 옵션으로 서명 알고리즘이 정확한지 자체 단위 테스트를 통과하게 작성.
   3) --mock 옵션으로 실제 키 없이도 '< 10' 문자열 처리 및 총검색량 내림차순 정렬 표를 검증할 것.
   4) .env 키 값은 절대 print/로그에 남기지 말 것.
   ```

<details>
<summary>💡 막혔을 때만 열기 — 참고 정답 비교 & --mock --self-test 실행 명령</summary>

- 참고 정답 경로:
  - `templates/labs/b5-naver-searchad-keyword/reference/SKILL.md`
  - `templates/labs/b5-naver-searchad-keyword/reference/fetch_naver_searchad.py`
- 서명 단위 테스트 + 모의 응답 실행:
  ```bash
  python3 templates/labs/b5-naver-searchad-keyword/reference/fetch_naver_searchad.py --mock --self-test
  ```

</details>

---

## 🚀 Step 3. 실행 검증 & 오류 자가 해결표

| 오류 코드 / 증상 | 원인 | 자가 해결 방법 |
| :--- | :--- | :--- |
| **`HTTP 403` / `Invalid Signature`** | 서명 원문 URI에 `?hintKeywords=...`가 포함되었거나 PC 시스템 시계 오차 | 서명용 `uri`는 반드시 **`/keywordstool`만** 사용, PC 시간 자동 동기화 확인 |
| **`HTTP 400`** | 시드 키워드에 공백 포함 또는 5개 초과 | 키워드 공백 제거(`AI에이전트,업무자동화`), 5개 초과 시 5개씩 분할 호출 + `time.sleep(1)` |
| **`HTTP 429`** | 짧은 시간 내 연속 대량 호출 | 배치 호출 간 `time.sleep(1.0)` 이상 확보 |
| **`Timeout` / `SSL` / `407 Proxy`** | 사내 방화벽·프록시 차단 | 사내 IT팀에 `api.searchad.naver.com` 허용 확인 ([10장 사내망 가이드](10-Qoder-스킬-Git-팀공유와-사내망-PC-자동화)) |

---

## 🏆 Step 4. 나만의 업무로 응용 미션 (Challenge)
1. **데이터랩 + 검색량 결합 대시보드**: 여기서 뽑은 **월간 실제 검색량 TOP 5**를 [Lab B3(데이터랩)](B3-실습-Qoder-네이버-데이터랩)으로 넘겨 "검색 규모(절대량) × 6개월 추이(상승세)" 2축 HTML 대시보드를 `DESIGN.md` 스타일로 만들어 보세요!
2. **경쟁도 낮은 블루오션 필터**: `--max-comp 낮음 --min-volume 500` 옵션을 추가해 우리 팀 블로그·상품명 기획용 키워드만 CSV로 자동 추출해 보세요.

### 🔗 관련 문서
- **같은 API를 Sheets + 웹 AI로 실습하기**: [Lab A5. 네이버 검색광고 (Track A)](A5-실습-Sheets웹AI-네이버-검색광고)
- **함께 보면 좋은 가이드**: [L0. 네이버 검색광고 키 발급](L0-API-인증-및-키-발급-가이드#naver-searchad) · [09장. 스킬 설계·보안 감사](09-Qoder-스킬-설계-보안감사와-파이프라인) · [02장. 보안 수칙](02-안전한-AI-활용과-보안-수칙)

<!-- WIKI_ONLY_START -->
---

| ◀ 이전 장 | 🏠 목차 | 다음 장 ▶ |
| :--- | :---: | ---: |
| [← Lab B4. 구글 서치콘솔 SEO (심화)](B4-실습-Qoder-구글-서치콘솔) | [홈으로](Home) | [12장. 트랙별 복붙 템플릿과 프롬프트 →](12-트랙별-복붙-템플릿과-프롬프트-모음) |
<!-- WIKI_ONLY_END -->
