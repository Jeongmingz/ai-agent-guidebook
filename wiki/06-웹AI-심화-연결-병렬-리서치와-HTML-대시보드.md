<!-- WIKI_ONLY_START -->
<a id="top"></a>

[🏠 Home](Home) › **Track A. 웹 AI** › `06장. 웹 AI 심화 (연결·병렬·HTML 대시보드)`

<p>
  <img src="https://img.shields.io/badge/Track-Track%20A%20%EC%9B%B9%20AI-0969DA?style=flat-square" alt="Track A">
  <img src="https://img.shields.io/badge/%EB%82%9C%EC%9D%B4%EB%8F%84-%EC%8B%AC%ED%99%94-7C3AED?style=flat-square" alt="심화">
  <img src="https://img.shields.io/badge/%EB%8F%84%EA%B5%AC-Artifacts%20%C2%B7%20Canvas%20%C2%B7%20Deep%20Research-475569?style=flat-square" alt="웹 AI 심화">
  <img src="https://img.shields.io/badge/%EC%98%88%EC%83%81%20%EC%86%8C%EC%9A%94-%EC%95%BD%2020%EB%B6%84-0284C7?style=flat-square" alt="약 20분">
</p>

---
<!-- WIKI_ONLY_END -->

# 06장. [Track A] 웹 AI 심화: 다단계 연결·병렬 리서치 & HTML 대시보드

> **이 장에서 배우는 것**
> - 별도 프로그램 설치 없이 **웹 AI 3종만으로 복잡한 과제를 쪼개 연결(Chaining)·병렬 실행**하는 실전 패턴
> - **Claude Artifacts · ChatGPT Canvas · Gemini Canvas**로 `DESIGN.md` 기반 인터랙티브 **HTML 대시보드**를 5분 만에 만들어 공유하는 법
> - 웹 AI의 한계를 느끼고 **Track B**(Qoder 로컬)로 넘어갈 시점 판단 기준

---

## 1. 웹 AI 다단계 연결 (Chaining) & 병렬 실행 패턴

하나의 긴 채팅창에서 "조사도 하고, 엑셀 분석도 하고, 보고서 쓰고, 대시보드까지 만들어줘"라고 시키면 AI가 앞의 지시를 잊어버립니다. 웹 AI 3종을 **역할별 파이프라인**으로 연결하면 품질이 극적으로 올라갑니다.

```mermaid
flowchart LR
    subgraph Parallel["1단계: 브라우저 멀티 탭 병렬 조사"]
        direction TB
        G1["Gemini Deep Research: 경쟁사 A"]
        G2["Gemini Deep Research: 경쟁사 B"]
        C1["ChatGPT Data Analysis: 자사 매출 CSV 집계"]
    end

    subgraph Chain["2~3단계: 웹 핸드오프 (순차 가공)"]
        direction LR
        S1["Claude Project: 통합 비교표 + 임원 보고서"] --> S2["Claude Artifacts: 원페이지 HTML 대시보드"]
    end

    G1 --> S1
    G2 --> S1
    C1 --> S1
```

### 실전 웹 병렬·연결 3가지 테크닉
> 마지막 확인일: 2026-12-07 | 대상 도구: Gemini, ChatGPT, Claude

1. **멀티 탭 병렬 Deep Research (Gemini / ChatGPT)**:
   - 경쟁사 3곳을 한 번에 묻지 말고, 브라우저 탭 3개를 열어 각각 Deep Research를 동시에 실행합니다(대기 시간 1/3 단축, 각 경쟁사별 조사 깊이 3배 증가).
2. **멀티 관점 동시 리뷰 (Claude / ChatGPT)**:
   - 중요한 기획서 초안을 새 탭 3개에 동시에 올려 **탭 1: 영업팀장 관점 / 탭 2: CS팀장 관점 / 탭 3: 재무·임원 관점**으로 피드백을 받고, 마지막 대화에서 3개 리뷰를 통합합니다.
3. **대화창 분리(컨텍스트 리셋) 원칙**:
   - 1단계(정제/조사)가 끝나면 **확정된 요약표만 복사해 새 대화창**에서 2단계(보고서/대시보드)를 시작하세요. 시행착오 대화가 섞이지 않아 훨씬 정확합니다.

---

## 2. 웹 AI로 5분 만에 HTML 대시보드 만들기 (Artifacts / Canvas)

> [!WARNING]
> **공유 전 30초 보안 체크**
> HTML 파일 안에 데이터를 직접 넣어 공유하면 받는 사람이 "소스 보기"로 원본 숫자를 그대로 볼 수 있습니다. **고객 실명·개별 단가 원장을 넣지 말고, 반드시 집계·비식별화된 요약 수치만 포함**하세요. ([02장 보안 수칙](02-안전한-AI-활용과-보안-수칙))

### 웹 AI 3종 HTML 대시보드 제작 비교
> 마지막 확인일: 2026-12-07 | 대상 도구: Claude, ChatGPT, Gemini

| 도구 | 제작 화면 | 강점 | 추천 용도 |
| :--- | :--- | :--- | :--- |
| **Claude (1순위)** | **Artifacts** (우측 실시간 미리보기) | 디자인 완성도가 가장 높고, 클릭·필터 동작을 채팅창 옆에서 즉시 눌러보며 수정 가능 | 임원 보고용 인터랙티브 원페이지 대시보드 시안 |
| **ChatGPT** | **Data Analysis + Canvas** | CSV 업로드 → Python 집계·검산 → 단일 HTML 코드 다운로드까지 한 흐름으로 처리 | 원본 CSV 정제부터 대시보드까지 원스톱 처리 |
| **Gemini** | **Canvas** | Google Sheets 요약 수치를 바탕으로 깔끔한 단일 HTML 시안 생성 및 공유 | 구글 시트 기반 주간·월간 리포트 시각화 |

### 실전 실습: `DESIGN.md` + `sample-sales-settlement.csv`로 대시보드 뽑기
1. Claude Project(또는 ChatGPT/Gemini)에 [12장 DESIGN.md](12-트랙별-복붙-템플릿과-프롬프트-모음) 내용과 5장에서 정제한 요약표(또는 `samples/sample-sales-settlement.csv`)를 함께 넣습니다.
2. 아래 프롬프트를 입력합니다:
   ```text
   DESIGN.md의 색상(#1E3A8A 네이비, #2563EB 블루)·폰트·컴포넌트 규칙을 엄격히 따라,
   아래 매출·정산 데이터를 시각화하는 단일 HTML 대시보드를 만들어줘.
   [필수 조건]
   1) 외부 인터넷이 차단된 사내망에서도 깨지지 않도록 외부 CDN(Chart.js 등) 없이 순수 HTML/CSS/SVG/JS만으로 구현할 것.
   2) 상단 헤더(제목·기준일·인쇄 버튼) → KPI 카드 4개(순매출·수수료·정산예정액·유효건수) → 채널별 필터 버튼 → SVG 차트 → 하단 상세 표 순서.
   3) 금액 누락/확인 필요 건은 상단 경고 배너에 별도 표시할 것.
   4) 숫자는 천 단위 콤마와 tabular-nums를 적용하고, 푸터에 기준일·작성 부서를 명시할 것.
   ```
3. **다운로드 및 검수**:
   - Claude Artifacts 우측 하단 **Download**(또는 코드 복사 → `dashboard.html` 저장)로 내 PC에 저장해 Chrome에서 열어봅니다.
   - 인터넷을 잠시 끄거나 사내망에서 열어도 차트가 깨지지 않는지, **KPI 4개 숫자가 원본 엑셀 검산 결과와 1원 단위까지 일치하는지** 확인합니다.

---

## 3. 웹 AI만으로 충분할 때 vs Track B(Qoder 로컬)로 넘어갈 때

| 지금 겪고 있는 상황 | 추천 선택 |
| :--- | :--- |
| 하루 몇 건의 문서·메일·리서치·단일 CSV 분석 위주다 | **Track A**(웹 AI)로 충분합니다! |
| 매달 폴더 안의 CSV 20개를 합쳐 정산하고 메일 초안 50개를 만들어야 한다 | **Track B**(Qoder)로 넘어가세요 ([07장](07-Qoder-초기-세팅과-로컬-파일-실무)) |
| 팀원들과 `AGENTS.md`·`SKILL.md`를 Git으로 버전 관리하고 싶다 | **Track B**(Qoder)로 넘어가세요 ([10장](10-Qoder-스킬-Git-팀공유와-사내망-PC-자동화)) |
| 매일 아침 정해진 시간에 사내망 데이터를 자동 정리하고 싶다 | **Track B**(Qoder)로 넘어가세요 ([10장](10-Qoder-스킬-Git-팀공유와-사내망-PC-자동화)) |

---

## 4. 다음 단계
Track A(웹 AI) 본문 과정을 모두 마쳤습니다! 이제 Google Sheets + 웹 AI로 실제 검색·트렌드 API를 연동해 보거나, 내 PC 폴더 자동화와 팀 스킬 운영을 위한 **Track B**(Qoder)로 확장하세요.
- **Track A 실전 API 실습 (추천)**: [L0. API 인증·키 발급 가이드](L0-API-인증-및-키-발급-가이드) → [A1. 구글 트렌드 RSS](A1-실습-Sheets웹AI-구글트렌드-RSS) → [A2. 네이버 검색](A2-실습-Sheets웹AI-네이버-검색-API) → [A3. 네이버 데이터랩](A3-실습-Sheets웹AI-네이버-데이터랩) → [A4. 구글 서치콘솔](A4-실습-Sheets웹AI-구글-서치콘솔) → [A5. 네이버 검색광고](A5-실습-Sheets웹AI-네이버-검색광고)
- **Track B 시작 (로컬 자동화)**: [07장. Qoder 초기 세팅과 로컬 파일 실무 첫걸음](07-Qoder-초기-세팅과-로컬-파일-실무)
- **웹 복붙 템플릿 바로가기**: [12장. 트랙별 복붙 템플릿과 프롬프트 모음](12-트랙별-복붙-템플릿과-프롬프트-모음)

<!-- WIKI_ONLY_START -->
---

| ◀ 이전 장 | 🏠 목차 | 다음 장 ▶ |
| :--- | :---: | ---: |
| [← 05장. 웹 AI 4대 실무 (문서·메일·엑셀·리서치)](05-웹AI-4대-실무-문서-메일-엑셀-리서치) | [홈으로](Home) | [07장. Qoder 초기 세팅과 로컬 파일 실무 →](07-Qoder-초기-세팅과-로컬-파일-실무) |
<!-- WIKI_ONLY_END -->
