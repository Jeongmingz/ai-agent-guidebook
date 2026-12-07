<!-- WIKI_ONLY_START -->
<a id="top"></a>

[🏠 Home](Home) › **Part 1. 입문편** › `04장. 설정 파일 기초 (AGENTS·SKILL·DESIGN)`

<p>
  <img src="https://img.shields.io/badge/Part-Part%201.%20%EC%9E%85%EB%AC%B8%ED%8E%B8-1E3A8A?style=flat-square" alt="Part: Part 1. 입문편">
  <img src="https://img.shields.io/badge/%EB%82%9C%EC%9D%B4%EB%8F%84-%EA%B8%B0%EC%B4%88-2563EB?style=flat-square" alt="난이도: 기초">
  <img src="https://img.shields.io/badge/%EC%A3%BC%EC%A0%9C-%EC%84%A4%EC%A0%95%20%ED%8C%8C%EC%9D%BC-475569?style=flat-square" alt="주제: 설정 파일">
  <img src="https://img.shields.io/badge/%EC%98%88%EC%83%81%20%EC%86%8C%EC%9A%94-%EC%95%BD%2015%EB%B6%84-0284C7?style=flat-square" alt="예상 소요: 약 15분">
</p>

---
<!-- WIKI_ONLY_END -->

# 04장. 설정 파일 기초: AGENTS.md, SKILL.md, DESIGN.md

> **이 장에서 배우는 것**
> - 비전공자가 왜 `.md`(마크다운) 설정 파일을 알아야 하는지
> - 구어적 이름(`agent.md`, `skills.md`, `design.md`)과 **실제 도구가 자동 인식하는 표준 파일명·폴더 경로** 매핑
> - **`AGENTS.md`**, **스킬 폴더 안의 `SKILL.md`**, **`DESIGN.md`를 Rules로 등록하는 법**
> - 로컬 도구(Qoder)와 웹 도구(ChatGPT·Gemini·Claude)에 같은 설정을 이식하는 방법

---

## 1. 왜 `.md` 설정 파일을 써야 하나요?

매번 새 채팅을 열 때마다 *"우리 팀은 존댓말 써줘, 결론 먼저 써줘, 숫자는 천 단위 콤마 찍어줘, 브랜드 색상은 네이비야"*라고 반복 입력하는 것은 시간 낭비입니다.

`.md`(마크다운) 파일은 **메모장으로 열 수 있는 평범한 텍스트 문서**입니다. 제목(`#`), 목록(`-`), 강조(`**`)만 살짝 쓰면 **사람도 읽기 쉽고 AI 에이전트도 100% 정확히 이해하는 업무 매뉴얼**이 됩니다.

### 3대 설정 파일의 역할 분담

| 파일 (구어적 표현) | 실제 표준 파일명 / 위치 | 한 줄 역할 | 비유 |
| :--- | :--- | :--- | :--- |
| `agent.md` | **`AGENTS.md`** (프로젝트 루트)<br>Claude는 `CLAUDE.md`, Qoder 규칙은 `.qoder/rules/*.md` | 프로젝트 전체에서 지켜야 할 **기본 태도·말투·금지 규칙** | 신입 사원 온보딩 사규집 |
| `skills.md` | **`<스킬폴더>/SKILL.md`**<br>(예: `.qoder/skills/weekly-report/SKILL.md`) | 특정 반복 업무를 처리하는 **단계별 작업 절차(SOP)** | 주간보고 작성 매뉴얼 |
| `design.md` | **`DESIGN.md`**<br>Qoder에서는 `.qoder/rules/design.md`로 등록 | 보고서·이메일·HTML 대시보드의 **브랜드 색상·폰트·레이아웃 기준** | 회사 브랜드 디자인 가이드(BI) |

> [!CAUTION]
> **파일명 대소문자와 폴더 구조를 꼭 지켜 주세요!**
> 소문자 `agent.md`나 단일 파일 `skills.md`로 저장하면 Qoder나 Agent Skills 호환 에이전트가 자동으로 읽지 못합니다. 반드시 **`AGENTS.md`**, **`<스킬폴더>/SKILL.md`**, **`DESIGN.md`**(또는 `.qoder/rules/design.md`) 규칙을 사용하세요.

---

## 2. `AGENTS.md` 기초: 우리 팀 기본 규칙서 쓰기

`AGENTS.md`는 에이전트가 작업 폴더를 열자마자 가장 먼저 읽는 "에이전트용 README"입니다.

### 잘 쓰는 4가지 핵심 구역
1. **역할과 대상**: 이 폴더가 어떤 팀의 무슨 업무 공간인지 2~3줄로 정의
2. **문서·언어 규칙**: 한국어 기본, 결론 우선(두괄식), 날짜 형식(`YYYY-MM-DD`), 숫자 천 단위 콤마 등
3. **작업·안전 규칙**: 원본 파일 덮어쓰기 금지, 삭제/발송 전 Dry-run 필수, 모르면 `[확인 필요]` 표기
4. **폴더 구조 안내**: `input/`(원본), `output/`(결과물), `templates/`(양식) 등 폴더 역할

### Bad vs Good 비교

| 구분 | 예시 | 문제점 / 장점 |
| :--- | :--- | :--- |
| **Bad (추상적)** | *"보고서를 잘 써줘. 전문적이고 깔끔하게 만들어. 실수하지 마."* | 기준이 모호해 매번 다른 형식으로 나옴 |
| **Good (구체적)** | *"모든 보고서 상단에 3줄 핵심 요약을 둔다. 출처 없는 수치는 쓰지 말고 `[확인 필요]`로 표시한다. 파일명은 `YYYYMMDD_주제_v1.md`로 저장한다."* | 누가 시켜도 동일한 품질과 형식이 유지됨 |

---

## 3. 스킬 폴더 안의 `SKILL.md` 기초

`AGENTS.md`가 "항상 켜두는 기본 규칙"이라면, **Skill**(스킬)은 "**필요할 때만 꺼내 쓰는 업무 매뉴얼 패키지**"입니다.

### 표준 스킬 폴더 구조
스킬은 파일 하나가 아니라 **폴더 하나**로 구성합니다.

```text
.qoder/skills/weekly-report/        # 스킬 이름과 같은 폴더 (영문 소문자 + 하이픈 권장)
├── SKILL.md                        # [필수] YAML 머리말 + 단계별 실행 지침
├── references/                     # [선택] 팀 용어집, 결재 기준 등 참고 문서
│   └── tone-and-glossary.md
├── assets/                         # [선택] 고정 보고서 양식, 템플릿
│   └── report-format.md
└── scripts/                        # [선택] 반복 계산용 파이썬 스크립트
```

### `SKILL.md` 필수 머리말 (YAML Frontmatter)
`SKILL.md` 맨 위에는 반드시 `---` 사이에 `name`과 `description`을 적어야 합니다.

```yaml
---
name: weekly-report
description: 팀 주간 업무 메모를 받아 임원 보고용 주간보고서 마크다운으로 정리한다. "주간보고 써줘", "이번 주 실적 정리" 요청 시 사용한다.
---
```

> [!TIP]
> **왜 `description`이 가장 중요할까요? (Progressive Disclosure 원리)**
> 에이전트는 평소에 모든 스킬 본문을 다 읽지 않고(토큰 절약), 맨 위의 **`name`과 `description`만 보고 "지금 이 스킬을 꺼낼 차례인가?"를 판단**합니다. 따라서 `description`에 **무슨 입력을 받아 무엇을 만드는지 + 언제 호출되는지**를 또렷하게 적는 것이 핵심입니다.

---

## 4. `DESIGN.md`를 Rules로 등록하는 법

AI에게 보고서나 [11장 HTML 대시보드](11-심화-HTML-대시보드-제작과-사내-배포)를 만들게 하면 매번 촌스러운 보라색 그라데이션이나 제각각인 폰트로 만들어 줍니다. `DESIGN.md`에 우리 회사의 색상·폰트·여백·표 스타일을 적어두고 **Rules**(규칙)로 등록하면 모든 시각 산출물이 통일됩니다.

### Qoder에서 `DESIGN.md`를 Rules로 등록하기
> 마지막 확인일: 2026-12-07 | 대상 도구: Qoder

Qoder는 프로젝트 내 `.qoder/rules/` 폴더에 있는 `.md` 파일을 규칙(Rules)으로 관리하며, 4가지 적용 방식을 지원합니다.

1. 프로젝트 루트에 `DESIGN.md` 원본을 두거나, `.qoder/rules/design.md` 파일을 생성합니다.
2. Qoder 설정(Rules 패널) 또는 파일 상단 규칙 설정에서 적용 범위를 지정합니다:
   - **Always Apply (항상 적용)**: 모든 문서·웹 산출물에 우리 브랜드 스타일을 강제하고 싶을 때
   - **Model Decision (모델 판단, 추천)**: "HTML 대시보드, 슬라이드, 보고서, 이메일 레이아웃을 만들 때 적용"이라고 설명을 적어두면, 디자인 작업일 때만 자동으로 로드되어 토큰을 아낍니다.
   - **Specific Files (특정 파일 패턴)**: `**/*.html`, `reports/**/*.md` 등 특정 파일 편집 시에만 자동 적용
   - **Apply Manually (수동 호출)**: 필요할 때 채팅창에서 `@design`으로 직접 호출
3. 만약 프로젝트 루트에 `DESIGN.md`를 그대로 두고 싶다면, `AGENTS.md` 안에 아래 한 줄을 추가해 참조하게 합니다.
   ```markdown
   - HTML, 대시보드, 시각 리포트 작성 시 프로젝트 루트의 `DESIGN.md` 색상·타이포그래피·레이아웃 규칙을 반드시 따른다.
   ```

---

## 5. 웹 도구(ChatGPT·Gemini·Claude) vs 로컬 도구(Qoder) 적용 매핑표

웹 기반 도구는 내 PC 폴더를 직접 보지 않으므로, 동일한 3대 설정 파일 내용을 아래 위치에 복사·업로드해 사용합니다.

> 마지막 확인일: 2026-12-07 | 대상 도구: ChatGPT, Gemini, Claude, Qoder

| 설정 파일 | Qoder (로컬) | Claude (웹/앱) | ChatGPT (웹/앱) | Gemini (웹/Workspace) |
| :--- | :--- | :--- | :--- | :--- |
| **`AGENTS.md`** (기본 규칙) | 프로젝트 루트 `AGENTS.md` 또는 `.qoder/rules/` | **Project Instructions** (또는 Claude Code `CLAUDE.md`) | **Custom Instructions** 또는 **Project 지침** | **Gem 지침(Instructions)** |
| **`SKILL.md`** (업무 절차) | `.qoder/skills/<이름>/SKILL.md` (개인 전역: `~/.qoder/skills/`) | **Claude Skills** 또는 업무별 **Project**로 분리 | 업무별 **Custom GPT** 또는 **Project** | 업무별 **Gem**으로 생성 |
| **`DESIGN.md`** (시각 기준) | `.qoder/rules/design.md` (Model Decision / Specific Files) | **Project Knowledge**에 `DESIGN.md` 파일 업로드 | **Project Files**에 `DESIGN.md` 파일 업로드 | **Gem 지식 파일** 업로드 또는 지침에 핵심 토큰 복사 |

---

## 6. 설정 파일 최적화 4가지 팁 (토큰 절약 & 품질 유지)

1. **길다고 좋은 게 아니다**: `AGENTS.md`는 A4 1~2장(약 100~150줄) 이내로 간결하게 유지하세요. 모든 예외를 한 파일에 몰아넣으면 AI가 중요한 규칙을 놓칩니다.
2. **역할 분리(모듈화)**: 공통 규칙만 `AGENTS.md`에 남기고, 특정 업무(주간보고, 정산, 메일링) 절차는 각각 별도 `SKILL.md`로 뺍니다.
3. **충돌 규칙 제거**: `AGENTS.md`에는 "3줄 이내 초간단 요약"이라고 써놓고, `SKILL.md`에는 "상세히 서술"이라고 쓰면 AI가 혼란스러워합니다. **특정 스킬이 `AGENTS.md`보다 우선**함을 명시하세요.
4. **구체적 예시(Few-shot) 1개 넣기**: 10줄 설명보다 원하는 출력 예시 1개를 코드블록으로 넣어주는 것이 품질을 2배 높입니다.

---

## 7. 다음 단계
설정의 뼈대를 이해했다면, 이제 실제 업무(문서·메일·엑셀·리서치)에 4대 도구를 투입해 봅니다.
- 다음 장: [05장. 실무 활용: 문서·메일·엑셀·리서치](05-실무-활용-문서-메일-엑셀-리서치)
- 바로 쓸 원본 파일 보기: [06장. 바로 복사해서 쓰는 템플릿 모음](06-바로-복사해서-쓰는-템플릿-모음)

<!-- WIKI_ONLY_START -->
---

| ◀ 이전 장 | 🏠 목차 | 다음 장 ▶ |
| :--- | :---: | ---: |
| [← 03장. 4대 도구 초기 세팅 가이드](03-4대-도구-초기-세팅-가이드) | [홈으로](Home) | [05장. 실무 활용 (문서·메일·엑셀·리서치) →](05-실무-활용-문서-메일-엑셀-리서치) |
<!-- WIKI_ONLY_END -->
