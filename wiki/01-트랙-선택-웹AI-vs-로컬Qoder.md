<!-- WIKI_ONLY_START -->
<a id="top"></a>

[🏠 Home](Home) › **공통 필수** › `01장. 웹 AI vs 로컬 Qoder 트랙 선택`

<p>
  <img src="https://img.shields.io/badge/Track-%EA%B3%B5%ED%86%B5%20%ED%95%84%EC%88%98-0F172A?style=flat-square" alt="공통 필수">
  <img src="https://img.shields.io/badge/%EB%82%9C%EC%9D%B4%EB%8F%84-%EC%9E%85%EB%AC%B8-15803D?style=flat-square" alt="입문">
  <img src="https://img.shields.io/badge/%EC%A3%BC%EC%A0%9C-%ED%8A%B8%EB%9E%99%20%EC%84%A0%ED%83%9D%20%EA%B8%B0%EC%A4%80-475569?style=flat-square" alt="트랙 선택 기준">
  <img src="https://img.shields.io/badge/%EC%98%88%EC%83%81%20%EC%86%8C%EC%9A%94-%EC%95%BD%2010%EB%B6%84-0284C7?style=flat-square" alt="약 10분">
</p>

---
<!-- WIKI_ONLY_END -->

# 01장. AI 에이전트란? 웹 AI vs 로컬 Qoder 트랙 선택 가이드

> **이 장에서 배우는 것**
> - 단순 챗봇과 **AI 에이전트**의 결정적 차이
> - 왜 **Track A**(웹 AI: ChatGPT · Gemini · Claude)와 **Track B**(로컬 에이전트: Qoder)를 나눠서 배워야 하는지
> - 4개 도구의 세부 강점·한계 및 직무별(기획·영업·CS·운영) 추천 트랙 조합
> - 내 업무에 맞는 트랙과 도구를 10초 만에 고르는 **2단계 의사결정 흐름도**

---

## 1. 챗봇 vs AI 에이전트, 무엇이 다른가요?

비전공자 입장에서 가장 쉬운 비유는 **질문에 답만 해주는 백과사전**과 **목표를 주면 스스로 조사하고 파일을 만들어 가져오는 신입 사원**의 차이입니다.

| 구분 | 기존 AI 챗봇 (문답형) | AI 에이전트 (실행형) |
| :--- | :--- | :--- |
| **일하는 방식** | 한 번 물으면 한 번 답함 | 목표를 주면 계획을 세우고 여러 단계를 스스로 수행 |
| **도구 사용** | 텍스트 생성 위주 | 웹 검색, Python 데이터 분석, 파일 읽기·쓰기, 외부 앱 연동 |
| **기억과 규칙** | 대화창마다 매번 새로 설명 | 웹은 Projects·Gems·GPTs, 로컬은 `AGENTS.md`·`SKILL.md`로 팀 규칙을 기억 |
| **실무 체감** | "보고서 초안 문장 좀 써줘" | "이 폴더의 정산 CSV 5개를 합쳐 오류 행을 걸러내고 보고서와 대시보드까지 만들어줘" |

> [!TIP]
> **실무자의 역할 변화**: AI 에이전트를 잘 쓰는 사람은 코딩을 잘하는 사람이 아니라, **① 일을 명확하게 지시하고(목표·형식·제약), ② 중간 결과를 확인하고, ③ 최종 수치와 책임(검수)을 챙기는 사람**입니다.

---

## 2. 왜 "웹 AI 3종"과 "로컬 Qoder"를 두 트랙으로 나눌까요?

실무 현장에서 AI 도구는 실행 환경에 따라 성격이 완전히 둘로 갈립니다. 두 영역을 섞어서 배우면 웹 사용자에게는 불필요한 폴더·Git 이야기가 어렵게 느껴지고, 로컬 자동화 사용자에게는 실행·권한 설정이 부족합니다.

> 마지막 확인일: 2026-12-07 | 대상 도구: ChatGPT, Gemini, Claude, Qoder

### Track A(웹 AI) vs Track B(로컬 Qoder) 7가지 핵심 차이

| 비교 기준 | 🌐 [Track A · 웹 AI (03~06장)](03-웹AI-초기-세팅과-플랜-보안) | 🖥️ [Track B · 로컬 Qoder (07~11장)](07-Qoder-초기-세팅과-로컬-파일-실무) |
| :--- | :--- | :--- |
| **1. 실행 위치** | 웹 브라우저 / 공식 데스크톱 채팅 앱 | 내 PC에 설치된 데스크톱 IDE (로컬 작업 폴더 직접 열기) |
| **2. 파일 처리 방식** | 필요한 파일을 매번 드래그·업로드 → 결과를 다운로드/복사 | **내 PC 폴더 안의 수십~수백 개 파일을 직접 읽고·정리·생성** ([07장](07-Qoder-초기-세팅과-로컬-파일-실무)) |
| **3. 강점 업무** | [기획서·보고서·메일·Deep Research·엑셀 분석](05-웹AI-4대-실무-문서-메일-엑셀-리서치), [HTML 시안 미리보기](06-웹AI-심화-연결-병렬-리서치와-HTML-대시보드) | 대량 파일명 정리·다중 CSV 정산, [사내망 정기 자동화](10-Qoder-스킬-Git-팀공유와-사내망-PC-자동화), [CSV 연동 대시보드 자동 빌드](11-Qoder-로컬-CSV-연동-HTML-대시보드-자동-빌드) |
| **4. 맞춤화(기억) 방법** | UI 메뉴 입력 ([Custom Instructions · Projects · Gems · GPTs](04-웹AI-맞춤화-지침-Projects-Gems-GPTs)) | 표준 파일 배치 ([`AGENTS.md` · `.qoder/rules/` · `SKILL.md`](08-Qoder-설정-파일-최적화-AGENTS-RULES-SKILL)) |
| **5. 팀 공유 방식** | 기업 플랜의 Shared Projects / Shared GPTs / 문서 복붙 | [**Git / GitHub 저장소**](10-Qoder-스킬-Git-팀공유와-사내망-PC-자동화)로 버전·이력·PR 리뷰 관리 |
| **6. 보안 핵심 리스크** | 외부 클라우드 업로드·학습 노출 위험 ([02장 웹 보안](02-안전한-AI-활용과-보안-수칙)) | 내 PC 오삭제·외부 스킬 실행 위험 ([02장 로컬 보안](02-안전한-AI-활용과-보안-수칙) · [09장 감사](09-Qoder-스킬-설계-보안감사와-파이프라인)) |
| **7. 실전 API 연동** | Google Sheets(Apps Script) + 웹 AI ([L0 인증](L0-API-인증-및-키-발급-가이드) · [A1~A5 실습](A1-실습-Sheets웹AI-구글트렌드-RSS)) | 로컬 Python 스크립트 + `SKILL.md` 스킬 ([L0 인증](L0-API-인증-및-키-발급-가이드) · [B1~B5 실습](B1-실습-Qoder-구글트렌드-RSS)) |
| **8. 진입 난이도** | ★☆☆☆☆ (로그인만 하면 1분 만에 시작) | ★★☆☆☆ (전용 폴더·승인 모드 이해에 15분 투자 필요) |

---

## 3. Track A — 웹 AI 3종 세부 비교 (ChatGPT · Gemini · Claude)

같은 웹 AI라도 3개 도구는 강점이 뚜렷하게 다릅니다.

> 마지막 확인일: 2026-12-07 | 대상 도구: ChatGPT, Gemini, Claude

| 비교 항목 | [ChatGPT](https://chatgpt.com) | [Gemini](https://gemini.google.com) | [Claude](https://claude.ai) |
| :--- | :--- | :--- | :--- |
| **대표 기능** | [Projects · Custom GPTs](04-웹AI-맞춤화-지침-Projects-Gems-GPTs), Canvas, [Deep Research](05-웹AI-4대-실무-문서-메일-엑셀-리서치), **Data Analysis(Python)** | **Google Workspace(Docs·Sheets·Gmail) 연동**, [Gems](04-웹AI-맞춤화-지침-Projects-Gems-GPTs), [Deep Research](05-웹AI-4대-실무-문서-메일-엑셀-리서치), Canvas | [**Projects**](04-웹AI-맞춤화-지침-Projects-Gems-GPTs), [**Artifacts(실시간 HTML 미리보기)**](06-웹AI-심화-연결-병렬-리서치와-HTML-대시보드), Custom Styles, 긴 PDF 분석 |
| **한국어 문서·메일 품질** | 매우 우수 (구조화·기획 강점) | 우수 (요약·Workspace 연동 강점) | **최상** (자연스러운 비즈니스 톤, AI 특유의 과장 적음) |
| **엑셀·CSV 분석** | **최상** (파일 업로드 후 자체 Python으로 집계·차트 즉시 생성) | 양호 (Google Sheets 연동 시 강력) | 우수 (수식 작성·분석 및 Artifacts 차트 시각화) |
| **시장·경쟁사 리서치** | 최상 (Deep Research) | **최상** (Deep Research + 구글 생태계) | 양호 (업로드된 복수 자료 정밀 비교에 특화) |
| **한 줄 포지셔닝** | "만능 올라운더 & 엑셀 데이터 분석 조수" | "구글 워크스페이스 & 초대형 웹 리서치 파트너" | "보고서·메일 문장력 & 즉시 HTML 미리보기 최강자" |

---

## 4. Track B — 로컬 에이전트 Qoder 세부 역량

> 마지막 확인일: 2026-12-07 | 대상 도구: Qoder

웹 AI에서 매번 "파일 올리고 → 코드 복사하고 → 엑셀에 붙여넣기"를 반복하는 순간, **[Qoder](https://qoder.com)**([공식 문서](https://docs.qoder.com))로 넘어올 타이밍입니다.

- **로컬 폴더 직접 작업**: `input/` 폴더에 넣은 파일 50개의 이름을 규칙대로 바꾸거나, 월별 정산 CSV 12개를 한 번에 합쳐 `output/연간정산.xlsx`로 저장합니다.
- **표준 설정 파일 네이티브 지원**: [AGENTS.md](https://agents.md) 오픈 표준(팀 규칙), `.qoder/rules/design.md`(디자인 기준), [SKILL.md](https://agentskills.io) 오픈 표준(`.qoder/skills/<스킬명>/SKILL.md`)을 자동으로 인식합니다([08장 설정 파일 가이드](08-Qoder-설정-파일-최적화-AGENTS-RULES-SKILL)).
- **사내망·정기 자동화 연결**: 외부 SaaS가 막힌 사내 IP/VPN 환경에서도 내 PC 스케줄러(`launchd` / Windows 작업 스케줄러)와 결합해 반복 업무를 자동화할 수 있습니다([10장 사내망 자동화](10-Qoder-스킬-Git-팀공유와-사내망-PC-자동화)).
- **비전공자용 자연어 Git 운영**: 복잡한 Git 명령어를 외우지 않고 한국어로 팀 스킬을 동기화하고 PR을 올립니다([10장 Git 팀 공유](10-Qoder-스킬-Git-팀공유와-사내망-PC-자동화)).

---

## 5. 직무별 추천 트랙 조합

| 직무 | 주력 트랙 (80%) | 확장 트랙 (20%) | 대표 활용 시나리오 |
| :--- | :--- | :--- | :--- |
| **기획 / PM** | **Track A** (Claude + Gemini) | **Track B** (Qoder) | Gemini Deep Research 시장조사 → Claude 기획서·시안(Artifacts) → Qoder 팀 스킬 Git 관리 |
| **영업 / 사업개발** | **Track A** (Claude + ChatGPT) | **Track B** (Qoder) | 고객사 제안 메일·경쟁사 비교(Track A) + 다수 고객사 개인화 메일 Draft 일괄 생성(Track B) |
| **CS / 고객지원** | **Track A** (Claude + Gemini) | **Track B** (Qoder) | 클레임 톤 교정·FAQ 정리(Track A) + 주간 문의 로그 CSV 분류 자동화(Track B) |
| **운영 / 정산 / 백오피스** | **Track B** (Qoder) + **Track A** (ChatGPT) | — | 다중 정산 CSV 로컬 정제·검산·사내망 정기 실행·HTML 대시보드 자동 빌드(Track B) |

---

## 6. 2단계 트랙·도구 선택 흐름도

업무를 시작할 때 **1단계**(웹 vs 로컬 트랙)를 먼저 나누고, **2단계**(구체 도구)를 고르면 10초 만에 결정됩니다.

```mermaid
flowchart TD
    Start["업무 시작"] --> Sec{"민감 데이터·개인정보 포함?"}
    Sec -- "예" --> Mask["02장 보안 수칙: 비식별화 또는 승인 환경 확인"]
    Sec -- "아니오" --> Track{"내 PC 폴더 파일 다수 처리 · 정기 자동화 · Git 공유 필요?"}
    Mask --> Track

    Track -- "예 → Track B (로컬)" --> Qoder["Track B: Qoder (07~11장)"]
    Track -- "아니오 → Track A (웹)" --> WebTask{"Track A: 어떤 성격의 업무?"}

    WebTask -- "보고서·메일·긴 PDF·즉시 HTML 미리보기" --> Claude["Claude (Projects · Artifacts)"]
    WebTask -- "Google Docs/Sheets/Gmail · 대규모 웹 조사" --> Gemini["Gemini (Workspace · Deep Research)"]
    WebTask -- "엑셀/CSV 업로드 분석·차트 · 범용 기획" --> ChatGPT["ChatGPT (Data Analysis · Projects)"]
```

> [!IMPORTANT]
> **두 트랙은 경쟁 관계가 아니라 콤보입니다.**
> 예를 들어 **Track A**(Gemini Deep Research)로 시장 데이터를 조사하고 → **Track A**(Claude)로 보고서 문장을 다듬고 → **Track B**(Qoder)로 사내 정산 CSV와 합쳐 HTML 대시보드를 자동 빌드하는 식으로 조합할 때 생산성이 극대화됩니다.

---

## 7. 다음 단계
어느 트랙을 쓰든 시작 전 반드시 알아야 할 **웹 보안 수칙과 로컬(Qoder) 실행 보안 수칙**을 먼저 확인합니다.
- **공통 필수**: [02장. 안전한 AI 활용과 보안 수칙](02-안전한-AI-활용과-보안-수칙) · [L0. API 인증 및 키 발급 가이드](L0-API-인증-및-키-발급-가이드)
- **Track A (웹 AI 3종)**: [03장. 웹 AI 초기 세팅](03-웹AI-초기-세팅과-플랜-보안) · [A1. 구글 트렌드 RSS 실습](A1-실습-Sheets웹AI-구글트렌드-RSS)
- **Track B (로컬 Qoder)**: [07장. Qoder 초기 세팅](07-Qoder-초기-세팅과-로컬-파일-실무) · [B1. 구글 트렌드 RSS 스킬 실습](B1-실습-Qoder-구글트렌드-RSS)

<!-- WIKI_ONLY_START -->
---

| ◀ 이전 장 | 🏠 목차 | 다음 장 ▶ |
| :--- | :---: | ---: |
| [← 00장. 시작 전 PC 초기 세팅 가이드](00-시작-전-PC-초기-세팅-가이드) | [홈으로](Home) | [02장. 안전한 AI 활용과 보안 수칙 →](02-안전한-AI-활용과-보안-수칙) |
<!-- WIKI_ONLY_END -->
