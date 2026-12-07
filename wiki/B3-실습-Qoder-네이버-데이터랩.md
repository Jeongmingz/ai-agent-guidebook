<!-- WIKI_ONLY_START -->
<a id="top"></a>

[🏠 Home](Home) › **Track B 실습 (로컬 Qoder)** › `Lab B3. 네이버 데이터랩 트렌드 스킬`

<p>
  <img src="https://img.shields.io/badge/Track%20B-%EB%A1%9C%EC%BB%AC%20Qoder-6D28D9?style=flat-square" alt="Track B">
  <img src="https://img.shields.io/badge/%EB%82%9C%EC%9D%B4%EB%8F%84-%EC%B4%88%EC%A4%91%EA%B8%89%20%E2%98%85%E2%98%85%E2%98%86%E2%98%86%E2%98%86-2563EB?style=flat-square" alt="초중급">
  <img src="https://img.shields.io/badge/%EC%A4%80%EB%B9%84%EB%AC%BC-NCP%20NAVER%20API%20HUB%20%ED%82%A4-475569?style=flat-square" alt="NCP 키">
  <img src="https://img.shields.io/badge/%EC%86%8C%EC%9A%94-%EC%95%BD%2020%EB%B6%84-0284C7?style=flat-square" alt="20분">
</p>

---
<!-- WIKI_ONLY_END -->

# Lab B3. [초중급] Qoder로 네이버 데이터랩 트렌드 비교 + HTML 대시보드 스킬 만들기

> [!TIP]
> **📦 이 실습 기본 템플릿 다운로드 (압축 풀고 Qoder로 바로 열기)**
> - **다운로드**: [lab-b3-naver-datalab-trend.zip 내려받기](https://github.com/Jeongmingz/ai-agent-guidebook/raw/main/templates/labs/zips/lab-b3-naver-datalab-trend.zip)
> - **포함 파일**: `README-시작하기.md`, `.qoder/skills/naver-datalab-trend/SKILL.md`(스타터), `reference/`(정답 코드), `.gitignore`, `.env.example`, `input/` · `output/`
> - **초보자 안내 — `.env` 파일이 뭔가요?**: `.env`는 **내 PC에만 두는 API 비밀번호 메모장**입니다. 압축을 푼 폴더를 Qoder로 열면 좌측에 `.env.example`이 바로 보이며, Qoder에 *"`.env.example`을 복사해서 `.env` 만들어줘"*라고 지시한 뒤 NCP 키를 입력하면 됩니다. (Lab B2와 같은 키 재사용 가능, 키가 없어도 `--mock` 먼저 실행 가능 · [L0 가이드](L0-API-인증-및-키-발급-가이드#naver-apihub))

> **실습 정보 한눈에 보기**
> - **난이도**: ★★☆☆☆ (초중급)
> - **필수 준비물**: Qoder + **NCP NAVER API HUB 키 2종** (Lab B2와 동일한 키 공유 / `--mock` 우선 테스트 가능)
> - **검증 수준 (투명 고지)**: 참고 정답 스크립트는 **모의 응답(`--mock`) 및 Python 구문 검증**을 완료했습니다. 실제 NCP 데이터랩 호출은 `.env` 키 입력 후 확인하세요.

> 마지막 확인일: 2026-12-07 | 대상: Qoder · NCP NAVER API HUB 데이터랩 API · `DESIGN.md`

> [!CAUTION]
> **🔒 키 보안 & 지표 주의**: `.env`는 절대 Git에 커밋하지 마세요. 데이터랩 수치는 기간 내 최고점을 `100`으로 환산한 **상대 검색지수**이므로, 리포트나 HTML 대시보드에 절대 "실제 검색건수"로 오표기하지 않도록 주의하세요.

---

## 🎯 오늘의 미션 & 완성 모습
1. 자사 브랜드 vs 경쟁사 키워드 그룹의 6개월 검색 추이를 자동 수집하는 Qoder 스킬을 완성합니다.
2. 수집 결과를 [11장 HTML 대시보드](11-Qoder-로컬-CSV-연동-HTML-대시보드-자동-빌드)와 연결해 **`DESIGN.md`(`.qoder/rules/design.md`) 브랜드 컬러가 적용된 오프라인 단일 HTML 트렌드 차트**까지 자동 빌드합니다.

---

## 🔑 Step 1. 인증·키 확인
[L0. 공통 인증 가이드 — 3. NCP NAVER API HUB](L0-API-인증-및-키-발급-가이드#naver-apihub)에서 **Data Lab** 항목이 활성화되어 있는지 확인하세요.

- [ ] NCP Application에 **Data Lab**이 체크되어 있고 `.env`에 `NCP_API_KEY_ID`, `NCP_API_KEY`가 있다.
- [ ] 작업 폴더에 `.qoder/rules/design.md`([12장 DESIGN.md](12-트랙별-복붙-템플릿과-프롬프트-모음))가 등록되어 있다.

---

## 🛠️ Step 2. 스스로 빈칸 채우고 Qoder에게 시켜 만들기

1. `templates/labs/b3-naver-datalab-trend/SKILL.starter.md`를 `.qoder/skills/naver-datalab-trend-compare/SKILL.md`로 복사하고 `TODO` 빈칸(기간·자사 브랜드·경쟁사)을 채웁니다.
2. Qoder **Agent 모드**에 아래 프롬프트를 입력해 수집 + HTML 차트 빌더를 만들어 보세요:
   ```text
   .qoder/skills/naver-datalab-trend-compare/SKILL.md를 읽고,
   POST https://naverapihub.apigw.ntruss.com/search-trend/v1/search 를 호출하는
   Python 3 표준 라이브러리 스크립트(scripts/fetch_naver_datalab.py)를 만들어줘.
   [필수 요구사항]
   1) .env에서 NCP_API_KEY_ID, NCP_API_KEY를 읽어 헤더로 전송하고 --mock 옵션을 지원할 것.
   2) 1차로 마크다운 비교표를 출력하고, 2차로 .qoder/rules/design.md(DESIGN.md) 색상 규칙을 따른
      외부 CDN 없는 순수 SVG 선 그래프 HTML 대시보드(output/datalab_dashboard.html)도 함께 생성할 것.
   ```

<details>
<summary>💡 막혔을 때만 열기 — 참고 정답 비교 & --mock 실행 명령</summary>

- 참고 정답 경로:
  - `templates/labs/b3-naver-datalab-trend/reference/SKILL.md`
  - `templates/labs/b3-naver-datalab-trend/reference/fetch_naver_datalab.py`
- 모의 응답 검증 실행:
  ```bash
  python3 templates/labs/b3-naver-datalab-trend/reference/fetch_naver_datalab.py --mock
  ```

</details>

---

## 🚀 Step 3. 실행 검증 & 오류 자가 해결표

| 오류 코드 / 증상 | 원인 | 자가 해결 방법 |
| :--- | :--- | :--- |
| **`HTTP 400`** | `keywordGroups`가 5개 초과하거나 날짜 형식 오류 | 그룹을 5개 이하로 조정하고 `YYYY-MM-DD` 형식 확인 |
| **`HTTP 401` / `403`** | Data Lab API 미신청 또는 헤더 오타 | NCP 콘솔 Application에서 **Data Lab** 체크 확인 |
| **`HTTP 429`** | 월간 한도(검색어 트렌드 · 쇼핑 인사이트 각 월 최대 50,000건, 한도 도달 시 호출 차단) 초과 | 호출 빈도 조절 및 [NCP 공식 FAQ](https://guide.ncloud-docs.com/docs/apihub-overview)·콘솔 사용량 확인 |
| **`Timeout` / `407 Proxy`** | 사내망 프록시·방화벽 차단 | IT팀에 `naverapihub.apigw.ntruss.com` 허용 문의 ([10장](10-Qoder-스킬-Git-팀공유와-사내망-PC-자동화)) |

---

## 🏆 Step 4. 나만의 업무로 응용 미션 (Challenge)
1. **연령·기기별 분할 비교**: `device: "mo"`(모바일) vs `device: "pc"`를 각각 조회해 모바일 유입 비중 변화까지 대시보드에 추가해 보세요.
2. **파이프라인 연결**: [Lab B2(검색 노출 순위)](B2-실습-Qoder-네이버-검색-API) 결과와 본 실습의 데이터랩 추이를 합쳐 "검색 관심도 + 실제 노출 순위" 통합 월간 리포트로 연결해 보세요.

### 🔗 관련 문서
- **같은 API를 Sheets + 웹 AI로 실습하기**: [Lab A3. 네이버 데이터랩 (Track A)](A3-실습-Sheets웹AI-네이버-데이터랩)
- **함께 보면 좋은 가이드**: [11장. 로컬 CSV HTML 대시보드 자동 빌드](11-Qoder-로컬-CSV-연동-HTML-대시보드-자동-빌드) · [08장. Rules(`DESIGN.md`)](08-Qoder-설정-파일-최적화-AGENTS-RULES-SKILL) · [09장. 스킬 파이프라인](09-Qoder-스킬-설계-보안감사와-파이프라인)

<!-- WIKI_ONLY_START -->
---

| ◀ 이전 장 | 🏠 목차 | 다음 장 ▶ |
| :--- | :---: | ---: |
| [← Lab B2. 네이버 검색 API (로컬 Qoder)](B2-실습-Qoder-네이버-검색-API) | [홈으로](Home) | [Lab B4. 구글 서치콘솔 SEO (심화) →](B4-실습-Qoder-구글-서치콘솔) |
<!-- WIKI_ONLY_END -->
