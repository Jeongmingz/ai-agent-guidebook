<!-- WIKI_ONLY_START -->
<a id="top"></a>

[🏠 Home](Home) › **Part 2. 심화편** › `09장. 스킬 Git 관리와 팀 공유`

<p>
  <img src="https://img.shields.io/badge/Part-Part%202.%20%EC%8B%AC%ED%99%94%ED%8E%B8-6D28D9?style=flat-square" alt="Part: Part 2. 심화편">
  <img src="https://img.shields.io/badge/%EB%82%9C%EC%9D%B4%EB%8F%84-%EC%8B%AC%ED%99%94-7C3AED?style=flat-square" alt="난이도: 심화">
  <img src="https://img.shields.io/badge/%EC%A3%BC%EC%A0%9C-Git%C2%B7%ED%8C%80%20%EA%B3%B5%EC%9C%A0-475569?style=flat-square" alt="주제: Git·팀 공유">
  <img src="https://img.shields.io/badge/%EC%98%88%EC%83%81%20%EC%86%8C%EC%9A%94-%EC%95%BD%2015%EB%B6%84-0284C7?style=flat-square" alt="예상 소요: 약 15분">
</p>

---
<!-- WIKI_ONLY_END -->

# 09장. [심화] 스킬 Git 관리와 팀 공유

> **이 장에서 배우는 것**
> - "카톡/메일로 `SKILL_최종_진짜최종.md` 주고받기"를 끝내는 **비전공자용 최소 Git/GitHub 워크플로우**
> - 팀 공용 스킬 저장소(Repository) 표준 폴더 구조
> - 터미널 명령어를 외우지 않고 **Qoder에게 자연어로 Git 작업 시키기** + ChatGPT/Claude/Gemini로 변경 리뷰하기

---

## 1. 왜 팀 스킬을 Git으로 관리해야 하나요?

팀원이 5명만 되어도 메신저로 설정 파일을 주고받으면 바로 문제가 생깁니다.
- *"지난주에 바꾼 정산 규칙이 김대리 PC 스킬에는 반영이 안 되어 있었어요!"*
- *"누가 보고서 양식을 고쳤는데 예전 버전으로 되돌리고 싶어요."*

**Git과 GitHub**을 쓰면 구글 드라이브처럼 파일을 공유하면서도 **① 누가 언제 왜 고쳤는지 100% 기록**(이력)되고, **② 팀장이 검토 후 승인**(Pull Request)해야 공식 버전에 반영되며, **③ 팀원 누구나 한 번의 동기화(Pull)로 최신 스킬을 받게** 됩니다.

---

## 2. 비전공자가 알아야 할 Git 개념 딱 5가지

개발 용어에 겁먹을 필요 없습니다. 문서 결재 과정과 똑같습니다.

| Git 용어 | 비전공자 쉬운 비유 | 실무에서 하는 일 |
| :--- | :--- | :--- |
| **Repository (저장소)** | 팀 공용 공식 캐비닛 | 우리 팀의 `AGENTS.md`, `DESIGN.md`, `.qoder/skills/`를 모아두는 폴더 |
| **Branch (브랜치)** | 내 책상 위 수정용 사본 | 공식본(`main`)을 바로 건드리지 않고 내 수정본을 따로 작업하는 공간 |
| **Commit (커밋)** | 변경 메모가 붙은 저장 버튼 | *"부가세 별도 표기 규칙 추가"*처럼 이유를 적어 중간 저장 |
| **Pull Request (PR)** | 팀장/동료 결재 상신 | *"내가 고친 스킬 검토하고 공식본(`main`)에 합쳐주세요"* 요청 |
| **Pull / Push** | 최신본 내려받기 / 내 수정본 올리기 | 아침에 최신 스킬 받기(`Pull`), 내 수정본 상신하기(`Push`) |

---

## 3. 팀 공용 스킬 저장소 표준 구조

사내 GitHub(또는 GitLab)에 `team-ai-skills` 같은 **비공개(Private) 저장소**를 하나 만들고 아래 구조로 운영합니다.

```text
team-ai-skills/
├── README.md                          # 팀원 온보딩 안내 (처음 클론하는 법, 스킬 목록표)
├── CHANGELOG.md                       # 날짜별 주요 스킬 변경 이력
├── AGENTS.md                          # 팀 공통 기본 규칙서
├── DESIGN.md                          # 팀 공통 디자인 시스템
├── .qoder/
│   ├── rules/
│   │   └── design.md                  # Qoder Rules용 디자인 규칙
│   └── skills/
│       ├── weekly-report-builder/
│       │   ├── SKILL.md
│       │   ├── references/
│       │   └── assets/
│       └── settlement-checker/
│           └── SKILL.md
└── web-exports/                       # ChatGPT/Gemini/Claude 웹 복붙용 요약본 (선택)
    ├── chatgpt-project-instructions.md
    ├── claude-project-instructions.md
    └── gemini-gem-instructions.md
```

> [!IMPORTANT]
> **절대 Git 저장소에 올리면 안 되는 것 (`.gitignore` 필수 설정)**
> 실제 고객 CSV, 정산 원본 파일, `.env`(API 키/비밀번호), `output/` 결과물 폴더는 반드시 `.gitignore`에 등록해 사내 저장소에도 올라가지 않도록 차단합니다.

---

## 4. 4대 도구로 Git·팀 공유 쉽게 운영하기

### Qoder — "명령어 외우지 않고 자연어로 Git 실행하기"
> 마지막 확인일: 2026-12-07 | 대상 도구: Qoder

터미널에 `git checkout -b ...`을 직접 칠 필요가 없습니다. Qoder 채팅창에 한국어로 말하면 Qoder가 명령을 제안하고, 나는 내용만 보고 승인하면 됩니다.

- **아침에 팀 최신 스킬 받기**:
  ```text
  현재 저장소에서 팀 최신 변경사항(main 브랜치)을 안전하게 내려받아줘(git pull).
  내 로컬에 수정 중인 파일이 있으면 먼저 알려줘.
  ```
- **내가 개선한 스킬 팀에 제안(PR)하기**:
  ```text
  내가 수정한 .qoder/skills/weekly-report-builder/SKILL.md를 팀에 공유하고 싶어.
  1) 새 브랜치(docs/update-weekly-report)를 만들고
  2) 변경된 내용을 한눈에 알 수 있게 한국어 커밋 메시지로 커밋한 뒤
  3) 팀원이 리뷰하기 좋은 Pull Request 제목과 설명 초안을 작성해줘.
  실제 push 전에 나에게 먼저 확인을 받아줘.
  ```

### Claude / ChatGPT / Gemini — "PR 리뷰·변경 요약·웹 도구 동기화"
> 마지막 확인일: 2026-12-07 | 대상 도구: Claude, ChatGPT, Gemini

- **스킬 변경점 리뷰 (Claude / ChatGPT)**: 팀원이 수정한 `SKILL.md`의 이전 버전과 새 버전을 붙여넣고 *"기존 규칙과 충돌하는 부분이나 모호해진 표현이 없는지 리뷰해줘"*라고 요청합니다.
- **웹 도구 팀 공유 동기화**:
  - **ChatGPT Team/Enterprise**: Git에 최종 승인(`main` 병합)된 `SKILL.md` 내용을 팀 공용 **Shared GPT / Project**에 반영
  - **Claude Team**: 최종 승인된 `AGENTS.md`, `DESIGN.md`, `SKILL.md`를 팀 **Shared Project**에 반영
  - **Gemini (Workspace)**: 최신 지침을 팀 공용 **Gem** 또는 Google Drive 공용 폴더의 기준 문서에 반영
- **`CHANGELOG.md` 자동 작성**: 이번 달 PR 요약들을 붙여넣고 *"비개발 팀원들이 30초 만에 읽을 수 있는 월간 스킬 업데이트 공지(메신저용)를 써줘"*라고 지시합니다.

---

## 5. 팀 운영 그라운드 룰 (추천)

1. **`main` 브랜치 직접 수정 금지**: 아무리 작은 오타라도 브랜치 → PR → 최소 1명 동료 확인 후 병합합니다.
2. **스킬 수정 시 가상 샘플 테스트 필수**: `SKILL.md`를 고쳤다면 `samples/` 데이터로 1회 돌려보고 결과 샘플을 PR 설명에 첨부합니다.
3. **도구 UI가 바뀌면 '마지막 확인일'만 갱신**: 분기별 대규모 개편 대신, 누군가 바뀐 메뉴를 발견했을 때 즉시 PR로 고치고 확인일을 업데이트합니다.

---

## 6. 다음 단계
이제 팀의 스킬이 잘 정비되었습니다. 다음 장에서는 사내 IP 제한이나 VPN 때문에 클라우드 자동화가 막힐 때, **내 PC(또는 사내 전용 PC)를 활용해 안전하게 정기 자동화를 운영하는 현실적인 방법**을 배웁니다.
- 다음 장: [10장. 사내망·VPN 환경과 'PC 켜두기' 자동화 운영](10-심화-사내망-VPN-환경과-PC-켜두기-자동화)

<!-- WIKI_ONLY_START -->
---

| ◀ 이전 장 | 🏠 목차 | 다음 장 ▶ |
| :--- | :---: | ---: |
| [← 08장. 스킬 연결과 병렬 실행](08-심화-스킬-연결과-병렬-실행) | [홈으로](Home) | [10장. 사내망·VPN과 PC 켜두기 자동화 →](10-심화-사내망-VPN-환경과-PC-켜두기-자동화) |
<!-- WIKI_ONLY_END -->
