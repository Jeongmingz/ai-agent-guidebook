<!-- WIKI_ONLY_START -->
<a id="top"></a>

[🏠 Home](Home) › **Track B. 로컬 Qoder** › `08장. Qoder 설정 파일 최적화 (AGENTS·Rules·SKILL)`

<p>
  <img src="https://img.shields.io/badge/Track-Track%20B%20%EB%A1%9C%EC%BB%AC%20Qoder-6D28D9?style=flat-square" alt="Track B">
  <img src="https://img.shields.io/badge/%EB%82%9C%EC%9D%B4%EB%8F%84-%EA%B8%B0%EC%B4%88-2563EB?style=flat-square" alt="기초">
  <img src="https://img.shields.io/badge/%EB%8F%84%EA%B5%AC-AGENTS.md%20%C2%B7%20Rules%20%C2%B7%20SKILL.md-475569?style=flat-square" alt="설정 파일">
  <img src="https://img.shields.io/badge/%EC%98%88%EC%83%81%20%EC%86%8C%EC%9A%94-%EC%95%BD%2015%EB%B6%84-0284C7?style=flat-square" alt="약 15분">
</p>

---
<!-- WIKI_ONLY_END -->

# 08장. [Track B] Qoder 설정 파일 최적화: AGENTS.md · Rules(DESIGN.md) · SKILL.md

> **이 장에서 배우는 것**
> - 구어적 이름(`agent.md`, `skills.md`, `design.md`)과 **Qoder가 실제 자동 인식하는 표준 파일명·폴더 경로**
> - 프로젝트 전체 기본 규칙서 **`AGENTS.md`** 작성 및 토큰 최적화 원칙
> - **`DESIGN.md`를 Qoder `.qoder/rules/`에 등록하는 4가지 적용 모드**
> - 스킬 폴더 구조(`.qoder/skills/<이름>/SKILL.md`)와 Progressive Disclosure 원리

---

## 1. Qoder가 자동 인식하는 표준 파일명·경로 매핑표

> 마지막 확인일: 2026-12-07 | 대상 도구: [Qoder](https://qoder.com) · [Qoder 공식 문서](https://docs.qoder.com) · [agents.md](https://agents.md) · [agentskills.io](https://agentskills.io)

| 구어적 표현 | Qoder 실제 인식 파일명 / 경로 | 역할 | 비유 |
| :--- | :--- | :--- | :--- |
| `agent.md` | **`AGENTS.md`** (프로젝트 최상단 루트) | 프로젝트 전체의 기본 태도·말투·폴더 구조·안전 규칙 | 팀 온보딩 사규집 |
| `design.md` | **`.qoder/rules/design.md`** (또는 루트 `DESIGN.md` 참조) | 보고서·이메일·HTML 대시보드의 브랜드 컬러·폰트·레이아웃 기준 | 회사 브랜드 디자인 가이드(BI) |
| `skills.md` | **`.qoder/skills/<스킬명>/SKILL.md`**<br>(개인 전역: `~/.qoder/skills/<스킬명>/SKILL.md`) | 특정 반복 업무를 처리하는 단계별 절차(SOP) + 참고 자료 패키지 | 주간보고·정산 업무 매뉴얼 |

> [!CAUTION]
> **파일명 대소문자와 폴더 구조를 꼭 지켜 주세요!**
> 소문자 `agent.md`나 단일 파일 `skills.md`로 저장하면 Qoder가 자동 인식하지 못합니다. 반드시 **`AGENTS.md`**, **`.qoder/rules/design.md`**, **`.qoder/skills/<스킬명>/SKILL.md`** 경로에 배치하세요.

---

## 2. `AGENTS.md` 작성과 최적화

`AGENTS.md`([agents.md 공식 표준](https://agents.md))는 Qoder가 작업 폴더를 열자마자 자동으로 읽는 "에이전트용 README"입니다. (원본 템플릿은 [12장](12-트랙별-복붙-템플릿과-프롬프트-모음)에서 바로 복사할 수 있습니다.)

### 필수 4대 구성 요소
1. **작업 공간 개요**: 이 폴더가 어느 팀의 무슨 업무용인지 2~3줄 요약
2. **언어·문서 형식**: 한국어, 상단 3줄 핵심 요약, 날짜(`YYYY-MM-DD`), 숫자 콤마, 저장 파일명 규칙(`output/YYYYMMDD_주제_v1.md`)
3. **안전·정확성 규칙**: `input/` 원본 덮어쓰기 금지, 삭제·발송 전 Dry-run 필수, 미확인 수치는 `[확인 필요]` 표기
4. **우선순위 선언**: 특정 스킬(`SKILL.md`) 호출 시 해당 스킬 규칙이 일반 규칙보다 우선함을 명시

### Bad vs Good 비교
- **Bad**: *"보고서를 전문적이고 깔끔하게 만들어줘. 실수하지 말고 잘 정리해."*
- **Good**: *"모든 보고서는 상단 3줄 요약으로 시작한다. 근거 없는 수치는 `[확인 필요]`로 적고, 원본 `input/`은 수정하지 않고 `output/`에만 새 파일을 만든다."*

---

## 3. `DESIGN.md`를 Qoder Rules(`.qoder/rules/`)로 등록하는 법

> 마지막 확인일: 2026-12-07 | 대상 도구: [Qoder](https://qoder.com) · [Qoder 공식 문서](https://docs.qoder.com) · [agents.md](https://agents.md) · [agentskills.io](https://agentskills.io)

Qoder는 `.qoder/rules/` 폴더 안의 마크다운 파일을 **Rules**(규칙)로 관리하며, 상황에 따라 4가지 적용 방식을 고를 수 있습니다.

| Rules 적용 모드 | 동작 방식 | `design.md` 추천 여부 |
| :--- | :--- | :--- |
| **Always Apply** | 모든 채팅 요청에 무조건 규칙 주입 | 디자인 작업만 하는 폴더일 때만 추천 (일반 질문에도 토큰 소비) |
| **Model Decision** | 에이전트가 규칙 설명을 읽고 필요할 때만 자동 로드 | **★ 가장 추천!** ("HTML 대시보드, 시각 리포트, 이메일 레이아웃 작성 시 적용") |
| **Specific Files** | 특정 파일 패턴(`**/*.html`, `reports/**/*.md`) 편집 시 자동 적용 | HTML 대시보드 전용 프로젝트에 매우 적합 |
| **Apply Manually** | 채팅창에서 `@design`을 직접 입력할 때만 적용 | 예외적으로 스타일을 적용하고 싶을 때 |

### 등록 절차 (3단계)
1. 작업 폴더 안에 `.qoder/rules/design.md` 파일을 만들고 [12장 DESIGN.md 템플릿](12-트랙별-복붙-템플릿과-프롬프트-모음)을 붙여넣습니다.
2. Qoder의 **Rules 관리 패널**에서 `design.md`의 적용 모드를 **Model Decision**(또는 `**/*.html` Specific Files)으로 지정합니다.
3. 프로젝트 루트에 `DESIGN.md`를 별도로 두고 팀원들과 공유한다면, `AGENTS.md`에 *"HTML·시각 리포트 작성 시 `DESIGN.md`를 따른다"*를 한 줄 추가해 두면 일관성이 유지됩니다.

---

## 4. 스킬 폴더 안의 `SKILL.md` 구조와 Progressive Disclosure

Qoder의 스킬([agentskills.io 오픈 표준](https://agentskills.io))은 파일 하나가 아니라 **폴더 1개 패키지**로 구성합니다.

```text
.qoder/skills/weekly-report-builder/    # 영문 소문자 + 하이픈(kebab-case)
├── SKILL.md                            # [필수] YAML 머리말 + 단계별 실행 지침
├── references/                         # [선택] 팀 용어집, 결재 기준 등 참고 문서
│   └── tone-and-glossary.md
├── assets/                             # [선택] 고정 보고서 양식, 템플릿
│   └── report-format.md
└── scripts/                            # [선택] 반복 계산용 파이썬 스크립트
```

### 필수 YAML Frontmatter
```yaml
---
name: weekly-report-builder
description: 주간 업무 메모나 회의록 텍스트를 입력받아 팀 표준 주간보고서 마크다운과 메신저용 5줄 요약을 생성한다. "주간보고 작성", "이번 주 실적 정리" 요청 시 사용한다.
---
```

> [!TIP]
> **Progressive Disclosure(점진적 로딩) 원리**
> Qoder는 시작 시 모든 스킬 본문을 통째로 읽지 않고, 각 `SKILL.md` 맨 위의 `name`과 `description`만 가볍게 읽습니다. 사용자의 요청 의도가 `description`과 맞을 때(또는 `/weekly-report-builder`로 직접 호출할 때) 비로소 전체 본문과 `references/`·`assets/`를 불러옵니다. 따라서 **`description`에 입력·출력·호출 발화 예시를 명확히 적는 것**이 최적화의 핵심입니다.

---

## 5. 토큰 효율 & 충돌 방지 최적화 체크리스트
- [ ] `AGENTS.md`는 100~150줄 이내로 간결하게 유지하고, 세부 업무 절차는 `.qoder/skills/`로 분리했는가?
- [ ] `AGENTS.md`와 개별 `SKILL.md` 사이에 서로 모순되는 규칙(예: "3줄 요약" vs "상세 서술")이 없는가?
- [ ] `design.md`를 Always Apply 대신 **Model Decision** 또는 **Specific Files**(`**/*.html`)로 등록해 불필요한 토큰 낭비를 줄였는가?

---

## 6. 다음 단계
설정 파일의 구조를 완벽히 익혔다면, 이제 우리 팀만의 스킬을 직접 설계하고, 외부 스킬을 안전하게 감사해 도입하며, 여러 스킬을 연결·병렬 파이프라인으로 돌리는 방법을 배웁니다.
- **다음 장**: [09장. Qoder 스킬 설계·외부 스킬 보안 감사·연결/병렬 파이프라인](09-Qoder-스킬-설계-보안감사와-파이프라인)
- **실전 `SKILL.md` 완성 예제**: [B1. 구글 트렌드](B1-실습-Qoder-구글트렌드-RSS) · [B2. 네이버 검색](B2-실습-Qoder-네이버-검색-API) · [B3. 네이버 데이터랩](B3-실습-Qoder-네이버-데이터랩) 스킬 실습에서 스타터와 정답 패키지를 바로 확인할 수 있습니다.

<!-- WIKI_ONLY_START -->
---

| ◀ 이전 장 | 🏠 목차 | 다음 장 ▶ |
| :--- | :---: | ---: |
| [← 07장. Qoder 초기 세팅과 로컬 파일 실무](07-Qoder-초기-세팅과-로컬-파일-실무) | [홈으로](Home) | [09장. 스킬 설계·보안감사·파이프라인 →](09-Qoder-스킬-설계-보안감사와-파이프라인) |
<!-- WIKI_ONLY_END -->
