<!-- WIKI_ONLY_START -->
<a id="top"></a>

[🏠 Home](Home) › **Track A. 웹 AI** › `04장. 웹 AI 맞춤화 (Projects·Gems·GPTs)`

<p>
  <img src="https://img.shields.io/badge/Track-Track%20A%20%EC%9B%B9%20AI-0969DA?style=flat-square" alt="Track A">
  <img src="https://img.shields.io/badge/%EB%82%9C%EC%9D%B4%EB%8F%84-%EA%B8%B0%EC%B4%88-2563EB?style=flat-square" alt="기초">
  <img src="https://img.shields.io/badge/%EB%8F%84%EA%B5%AC-Projects%20%C2%B7%20Gems%20%C2%B7%20GPTs-475569?style=flat-square" alt="맞춤화">
  <img src="https://img.shields.io/badge/%EC%98%88%EC%83%81%20%EC%86%8C%EC%9A%94-%EC%95%BD%2015%EB%B6%84-0284C7?style=flat-square" alt="약 15분">
</p>

---
<!-- WIKI_ONLY_END -->

# 04장. [Track A] 웹 AI 맞춤화: Custom Instructions · Projects · Gems · GPTs

> **이 장에서 배우는 것**
> - 웹 AI 3종에서 **매번 같은 업무 규칙과 양식을 반복 입력하지 않는 방법**
> - 에이전트 3대 설계 개념(**기본 규칙 · 업무 절차 · 디자인 기준**)을 웹 UI 기능에 1:1로 매핑하는 법
> - ChatGPT(Projects · Custom GPTs), Gemini(Gems), Claude(Projects · Styles) 실전 세팅 예시

---

## 1. 웹 AI에서 "맞춤화"가 중요한 이유

웹 AI를 매번 빈 새 채팅에서 시작하면, AI는 우리 회사의 보고서 양식도, 팀 용어도, 금지 사항도 모릅니다.
Track B(Qoder)에서는 이를 `AGENTS.md`, `SKILL.md`, `DESIGN.md` 파일로 폴더에 두지만, **Track A(웹 AI)에서는 각 서비스의 전용 UI 메뉴에 지침과 참고 파일을 한 번 등록해 두면 모든 대화가 우리 팀 기준으로 시작**됩니다.

### 3대 설정 개념 ↔ 웹 AI 3종 UI 매핑표

> 마지막 확인일: 2026-12-07 | 대상 도구: ChatGPT, Gemini, Claude

| 설정 역할 (개념) | ChatGPT (웹) | Gemini (웹) | Claude (웹) |
| :--- | :--- | :--- | :--- |
| **기본 태도·말투** (`AGENTS.md` 역할) | **Custom Instructions** (전역) 또는 **Project 지침** | **Gem 지침(Instructions)** | **Project Instructions** + **Custom Styles** |
| **반복 업무 절차** (`SKILL.md` 역할) | 업무별 **Project** 또는 **Custom GPT** 생성 | 업무별 **Gem** 생성 (예: `주간보고 Gem`) | 업무별 **Project** 생성 (또는 Claude Skills) |
| **양식·용어·디자인 기준** (`DESIGN.md` 역할) | **Project Files / GPT Knowledge**에 `DESIGN.md`·양식 파일 업로드 | **Gem 지식 파일** 업로드 (또는 Google Drive 기준 문서 연결) | **Project Knowledge**에 `DESIGN.md`·용어집·보고서 양식 업로드 |

---

## 2. ChatGPT 맞춤화: Projects vs Custom GPTs

> 마지막 확인일: 2026-12-07 | 대상 도구: ChatGPT

비전공자들이 가장 많이 헷갈리는 **Projects**와 **Custom GPTs**의 차이는 간단합니다.

| 구분 | Projects (추천: 내 업무 폴더) | Custom GPTs (추천: 팀 공유 전용 봇) |
| :--- | :--- | :--- |
| **개념** | 같은 주제(예: `12월 프로모션`, `주간보고`)의 채팅·지침·파일을 모아두는 폴더 | 특정 반복 업무 1개에 특화된 미니 봇 (예: `CS 답변 교정기`) |
| **장점** | 관련 대화 이력이 한 폴더에 쌓여 맥락 관리가 쉬움 | 링크 하나로 팀원들과 동일한 지침·양식을 공유 가능 |
| **세팅 팁** | Project 지침에 [12장 AGENTS.md](12-트랙별-복붙-템플릿과-프롬프트-모음) 핵심 규칙을 붙여넣고, 파일란에 `DESIGN.md`·보고서 양식 업로드 | Instructions에 5요소(목적·입력·단계·출력 양식·금지사항)를 넣고, CSV 분석이 필요하면 **Code Interpreter(데이터 분석)** 체크 |

---

## 3. Gemini 맞춤화: Gems로 나만의 업무 비서 만들기

> 마지막 확인일: 2026-12-07 | 대상 도구: Gemini

1. 좌측 메뉴 **Gem 관리자(Gem Manager) → 새 Gem 만들기** 클릭
2. **이름**: 직관적으로 작성 (예: `주간보고서 작성 비서`, `경쟁사 리서치 정리기`)
3. **지침(Instructions)**: 아래 4블록 구조로 작성하면 답변 품질이 크게 안정됩니다.
   ```text
   [역할] 너는 [부서명]의 주간보고서 정리 전문가다.
   [입력] 내가 주간 업무 메모를 붙여넣으면 완료/진행/이슈/차주 계획으로 분류한다.
   [출력 형식] 1) 상단 3줄 핵심 요약 2) 항목별 마크다운 표 3) 메신저 공유용 5줄 요약.
   [금지 사항] 메모에 없는 수치·일정은 절대 지어내지 말고 [확인 필요]로 표기한다.
   ```
4. **지식(Knowledge)**: 팀 표준 용어집, 보고서 양식, `DESIGN.md` 파일을 업로드해 두면 매번 첨부하지 않아도 자동 참조합니다.

---

## 4. Claude 맞춤화: Projects + Custom Styles 조합

> 마지막 확인일: 2026-12-07 | 대상 도구: Claude

Claude의 **Projects**는 긴 문맥 유지력이 뛰어나 보고서·기획서·메일 업무에 가장 강력합니다.

1. 좌측 **Projects → Create Project** 클릭 (예: `영업기획팀 보고·메일 워크스페이스`)
2. **Project instructions**: [12장 AGENTS.md](12-트랙별-복붙-템플릿과-프롬프트-모음) 내용을 복사해 붙여넣기
3. **Project knowledge**: `DESIGN.md`, `tone-and-glossary.md`(팀 용어집), 과거 우수 보고서 샘플(비식별본) 1~2개 업로드
4. **Custom Style 활용**: 잘 쓴 우리 팀 보고서나 메일 샘플 1건을 올려 **"우리 팀 임원 보고체"** 스타일로 저장해 두면 버튼 하나로 문체를 맞출 수 있습니다.

---

## 5. 웹 AI 지침 작성 최적화 4원칙

1. **추상어 대신 측정 가능한 규칙 쓰기**: "깔끔하게 써줘" 대신 "상단 3줄 요약 + 항목별 표 + 개조식(`~완료`, `~예정`)"으로 명시합니다.
2. **길이는 1페이지 이내로 유지**: 지침이 너무 길면 AI가 뒷부분 규칙을 놓칩니다. 세부 양식·용어집은 지침에 다 쓰지 말고 **Knowledge 파일로 분리 업로드**하세요.
3. **업무마다 Project/Gem을 분리**: 회의록·정산·메일을 한 프로젝트에 다 넣지 말고, 업무 목적별로 3~4개만 깔끔하게 나눕니다.
4. **우수 출력 예시(Few-shot) 1개 포함**: 설명 10줄보다 "이런 모양으로 출력해줘" 샘플 1개가 품질을 훨씬 높입니다.

---

## 6. 다음 단계
웹 AI 3종에 우리 팀 기준을 입혔다면, 이제 실제 4대 핵심 실무(문서·메일·엑셀·Deep Research 리서치)를 도구별 강점에 맞춰 실행해 봅니다.
- **다음 장**: [05장. 웹 AI 4대 실무: 문서·메일·엑셀·Deep Research 리서치](05-웹AI-4대-실무-문서-메일-엑셀-리서치)
- **연계 실습**: 맞춤화한 Project/Gem에 실시간 검색어 표를 붙여넣어 아침 브리핑을 만드는 [A1. 구글 트렌드 RSS 실습](A1-실습-Sheets웹AI-구글트렌드-RSS) · [A2. 네이버 검색 API 실습](A2-실습-Sheets웹AI-네이버-검색-API)

<!-- WIKI_ONLY_START -->
---

| ◀ 이전 장 | 🏠 목차 | 다음 장 ▶ |
| :--- | :---: | ---: |
| [← 03장. 웹 AI 3종 초기 세팅과 플랜·보안](03-웹AI-초기-세팅과-플랜-보안) | [홈으로](Home) | [05장. 웹 AI 4대 실무 (문서·메일·엑셀·리서치) →](05-웹AI-4대-실무-문서-메일-엑셀-리서치) |
<!-- WIKI_ONLY_END -->
