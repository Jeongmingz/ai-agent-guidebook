# 실전 API 연동 실습 스타터 & 참고 정답 키트 (`templates/labs/`)

이 폴더는 모든 코드를 한 번에 떠먹여주기보다 **실무자가 직접 빈칸을 채우고 AI에게 지시해 스킬을 완성하도록 돕는 실습 키트**입니다.

## 사용 순서 (권장)
1. **보안 설정 먼저**: `.gitignore`와 `.env.example`을 내 작업 폴더로 복사하고, `.env.example` → `.env`로 이름을 바꿔 키를 입력합니다. (**`.env`와 서비스 계정 JSON은 절대 Git에 커밋 금지!**)
2. **스타터로 먼저 도전**:
   - **Track A (Google Sheets + 웹 AI)**: `track-a-sheets-web/a1~a5*.starter.gs`의 `TODO` 부분을 채우고 웹 AI(ChatGPT·Gemini·Claude)에게 보완·분석 스킬을 요청해 보세요.
   - **Track B (로컬 Qoder)**: `b1~b5*/SKILL.starter.md`의 `TODO` 빈칸을 채워 `.qoder/skills/`에 넣고, Qoder Agent에게 직접 스크립트를 생성시켜 보세요.
3. **막힐 때만 `reference/` 비교**: 각 `b1~b5*/reference/` 폴더에 참고용 `SKILL.md`와 실행 스크립트가 들어 있습니다.

## 검증 범위 (투명 공개 — 확인일: 2026-12-07)
| 대상 | 검증 방식 | 비고 |
| :--- | :--- | :--- |
| **`b1-google-trends-rss/reference/fetch_google_trends.py`** | **실제 라이브 호출 검증 완료** | API 키 불필요 (`https://trends.google.com/trending/rss?geo=KR` 실측) |
| **`b2` ~ `b4` `reference/*.py`** | **모의 응답(`--mock`) + Python 구문 검증** | 실 API 키 미보유로 실제 외부 호출은 사용자 환경에서 키 입력 후 확인 필요 |
| **`b5-naver-searchad-keyword/reference/fetch_naver_searchad.py`** | **모의 응답(`--mock`) + HMAC-SHA256 서명 단위 검증** | 실 광고주 키 연동은 사용자 환경에서 확인 필요 |
| **`track-a-sheets-web/a1~a5*.starter.gs`** | **정적 JS 문법 검사(`vm.Script`)** | Google Apps Script 클라우드 런타임(권한 승인·실제 시트 쓰기·트리거)은 Google Sheets 편집기에서 직접 확인 필요 |
