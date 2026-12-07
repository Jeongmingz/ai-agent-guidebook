<!-- WIKI_ONLY_START -->
<a id="top"></a>

[🏠 Home](Home) › **Track B 실습 (로컬 Qoder)** › `Lab B2. 네이버 검색 API 순위 스킬`

<p>
  <img src="https://img.shields.io/badge/Track%20B-%EB%A1%9C%EC%BB%AC%20Qoder-6D28D9?style=flat-square" alt="Track B">
  <img src="https://img.shields.io/badge/%EB%82%9C%EC%9D%B4%EB%8F%84-%EC%B4%88%EC%A4%91%EA%B8%89%20%E2%98%85%E2%98%85%E2%98%86%E2%98%86%E2%98%86-2563EB?style=flat-square" alt="초중급">
  <img src="https://img.shields.io/badge/%EC%A4%80%EB%B9%84%EB%AC%BC-NCP%20NAVER%20API%20HUB%20%ED%82%A4-475569?style=flat-square" alt="NCP 키">
  <img src="https://img.shields.io/badge/%EC%86%8C%EC%9A%94-%EC%95%BD%2020%EB%B6%84-0284C7?style=flat-square" alt="20분">
</p>

---
<!-- WIKI_ONLY_END -->

# Lab B2. [초중급] Qoder로 네이버 검색 API 노출 순위 모니터링 스킬 만들기

> [!TIP]
> **📦 이 실습 기본 템플릿 다운로드 (압축 풀고 Qoder로 바로 열기)**
> - **다운로드**: [lab-b2-naver-search-rank.zip 내려받기](https://github.com/Jeongmingz/ai-agent-guidebook/raw/main/templates/labs/zips/lab-b2-naver-search-rank.zip)
> - **포함 파일**: `README-시작하기.md`, `.qoder/skills/naver-search-rank/SKILL.md`(스타터), `reference/`(정답 코드), `.gitignore`, `.env.example`, `input/` · `output/`
> - **초보자 안내 — `.env` 파일이 뭔가요?**: `.env`는 코드와 분리해 **내 PC에만 보관하는 API 비밀번호 메모장**입니다. 파일명이 점(`.`)으로 시작해 Mac/Windows 탐색기에선 숨겨지지만, **압축 푼 폴더를 Qoder로 열면 좌측에 `.env.example`이 바로 보입니다.** Qoder 채팅창에 *"`.env.example`을 복사해서 `.env` 파일 만들어줘"*라고 입력한 뒤 발급받은 키만 채우세요! (이미 `.gitignore`가 포함돼 Git에 올라가지 않으며, 키 없이도 `--mock`으로 먼저 실행할 수 있습니다. 키 발급: [L0 가이드](L0-API-인증-및-키-발급-가이드#naver-apihub))

> **실습 정보 한눈에 보기**
> - **난이도**: ★★☆☆☆ (초중급)
> - **필수 준비물**: Qoder + **NCP NAVER API HUB 키 2종** (키가 없어도 `--mock` 모드로 구조 실습 먼저 가능!)
> - **검증 수준 (투명 고지)**: 참고 정답 스크립트는 **모의 응답(`--mock`) 및 Python 구문 검증**을 완료했습니다. 실제 NCP API 호출은 본인 키를 `.env`에 입력한 뒤 확인하세요.

> 마지막 확인일: 2026-12-07 | 대상: Qoder · NCP NAVER API HUB 검색 API · Python 3

> [!NOTE]
> **쇼핑 검색 API 종료 안내**: 네이버 쇼핑 검색 API는 2026년 7월 31일 종료되었으며 NAVER API HUB 이관 대상에서도 제외되었습니다([네이버 공식 이관 공지](https://developers.naver.com/notice/article/32530)). 본 실습은 **뉴스 · 블로그 · 웹문서** 검색을 대상으로 합니다.

> [!CAUTION]
> **🔒 키 보안 필수 수칙**: `.env` 파일은 절대 Git에 커밋하지 마세요! 시작 전 `templates/labs/.gitignore`를 작업 폴더 루트에 복사하고, 팀 저장소에는 GitHub **Secret Scanning & Push Protection**을 켜두세요.

---

## 🎯 오늘의 미션 & 완성 모습
1. `.env`의 NCP 키를 안전하게 읽어 **네이버 뉴스 · 블로그 · 웹문서 상위 20위**를 조회하는 Qoder 스킬을 직접 만듭니다.
2. 지정 키워드에서 **우리 브랜드가 몇 위에 노출되는지** 자동 판정해 `output/YYYYMMDD_naver_search_rank.md`를 생성합니다.

---

## 🔑 Step 1. 인증·키 발급 및 `.env` 세팅
[L0. 공통 인증 가이드 — 3. NCP NAVER API HUB](L0-API-인증-및-키-발급-가이드#naver-apihub)에서 키를 발급받은 뒤 작업 폴더에 `.env`를 준비합니다.

- [ ] `templates/labs/.gitignore`와 `.env.example`을 작업 폴더에 복사했다.
- [ ] `.env.example`을 `.env`로 복사해 `NCP_API_KEY_ID`, `NCP_API_KEY`를 입력했다.
- [ ] [NCP 공식 한도·요금 FAQ](https://guide.ncloud-docs.com/docs/apihub-overview)에서 현재 한시적 무료 정책(검색 카테고리 합산 월 최대 775,000건, 한도 도달 시 호출 차단)과 유료 전환 여부를 확인했다.

---

## 🛠️ Step 2. 스스로 빈칸 채우고 Qoder에게 시켜 만들기

1. `templates/labs/b2-naver-search-rank/SKILL.starter.md`를 `.qoder/skills/naver-search-rank-monitor/SKILL.md`로 복사하고 `TODO` 빈칸(키워드·영역·브랜드명)을 채웁니다.
2. Qoder **Agent 모드**에 아래 프롬프트를 입력해 스크립트를 직접 생성시켜 보세요:
   ```text
   .qoder/skills/naver-search-rank-monitor/SKILL.md 규칙에 맞춰 Python 3 표준 라이브러리만으로
   NCP NAVER API HUB 검색 API를 호출하는 스크립트(scripts/fetch_naver_search.py)를 만들어줘.
   [필수 요구사항]
   1) .env에서 NCP_API_KEY_ID, NCP_API_KEY를 읽어 X-NCP-APIGW-API-KEY-ID, X-NCP-APIGW-API-KEY 헤더로 전송.
   2) 실제 키 없이도 먼저 테스트할 수 있도록 --mock 옵션을 지원할 것.
   3) HTML 강조 태그(<b>)를 제거하고, 자사 브랜드 포함 여부와 최초 노출 순위를 요약할 것.
   4) HTTP 429 발생 시 명확한 안내 메시지를 출력하고 키 값은 절대 출력/로그에 남기지 말 것.
   ```
3. 먼저 **`--mock` 모드**로 결과 표가 원하는 모양대로 나오는지 확인한 뒤, 실제 `.env` 키로 라이브 실행합니다.

<details>
<summary>💡 막혔을 때만 열기 — 참고 정답 비교 & --mock 실행 명령</summary>

- 참고 정답 경로:
  - `templates/labs/b2-naver-search-rank/reference/SKILL.md`
  - `templates/labs/b2-naver-search-rank/reference/fetch_naver_search.py`
- 모의 응답 검증 실행:
  ```bash
  python3 templates/labs/b2-naver-search-rank/reference/fetch_naver_search.py --keyword "AI 에이전트" --brand "우리회사" --mock
  ```

</details>

---

## 🚀 Step 3. 실행 검증 & 오류 자가 해결표

| 오류 코드 / 증상 | 원인 | 자가 해결 방법 |
| :--- | :--- | :--- |
| **`HTTP 401` / `403`** | `X-Naver-Client-Id` 구 헤더 사용 또는 NCP 앱에서 검색 API 미체크 | `X-NCP-APIGW-API-KEY-ID` · `X-NCP-APIGW-API-KEY` 헤더와 NCP 콘솔 체크 여부 확인 |
| **`HTTP 404`** | NCP 콘솔 문서의 검색 API 엔드포인트 경로 불일치 | `.env`의 `NAVER_SEARCH_BASE_URL`을 NCP NAVER API HUB API 가이드 최신 URL로 맞춤 |
| **`HTTP 429`** | 초당 한도 또는 월간 한도(검색 카테고리 합산 월 775,000건, 한도 도달 시 호출 차단) 초과 | 다중 키워드 반복 시 `time.sleep(0.5)` 삽입 및 [NCP 공식 FAQ](https://guide.ncloud-docs.com/docs/apihub-overview)·콘솔 사용량 확인 |
| **`Timeout` / `SSL` / `407 Proxy`** | 사내 방화벽·프록시 차단 | 사내 IT팀에 `naverapihub.apigw.ntruss.com` 허용 요청 ([10장 사내망 가이드](10-Qoder-스킬-Git-팀공유와-사내망-PC-자동화)) |

---

## 🏆 Step 4. 나만의 업무로 응용 미션 (Challenge)
1. **키워드 목록 CSV 입력**: `input/keywords.csv`에 10개 키워드를 적어두고 한 번에 전체 노출 순위표를 뽑아보세요(반복 간 `time.sleep(0.5)` 필수!).
2. **전일 대비 순위 변동 기록**: 어제 `output/` 파일과 오늘 결과를 비교해 순위가 3계단 이상 하락한 키워드만 표시하게 확장해 보세요.

### 🔗 관련 문서
- **같은 API를 Sheets + 웹 AI로 실습하기**: [Lab A2. 네이버 검색 API (Track A)](A2-실습-Sheets웹AI-네이버-검색-API)
- **함께 보면 좋은 가이드**: [L0. NAVER API HUB 키 발급](L0-API-인증-및-키-발급-가이드#naver-apihub) · [08장. Qoder 설정 파일](08-Qoder-설정-파일-최적화-AGENTS-RULES-SKILL) · [02장. 보안 수칙](02-안전한-AI-활용과-보안-수칙)

<!-- WIKI_ONLY_START -->
---

| ◀ 이전 장 | 🏠 목차 | 다음 장 ▶ |
| :--- | :---: | ---: |
| [← Lab B1. 구글 트렌드 RSS (로컬 Qoder)](B1-실습-Qoder-구글트렌드-RSS) | [홈으로](Home) | [Lab B3. 네이버 데이터랩 (로컬 Qoder) →](B3-실습-Qoder-네이버-데이터랩) |
<!-- WIKI_ONLY_END -->
