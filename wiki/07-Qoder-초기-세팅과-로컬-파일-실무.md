<!-- WIKI_ONLY_START -->
<a id="top"></a>

[🏠 Home](Home) › **Track B. 로컬 Qoder** › `07장. Qoder 초기 세팅과 로컬 파일 실무`

<p>
  <img src="https://img.shields.io/badge/Track-Track%20B%20%EB%A1%9C%EC%BB%AC%20Qoder-6D28D9?style=flat-square" alt="Track B">
  <img src="https://img.shields.io/badge/%EB%82%9C%EC%9D%B4%EB%8F%84-%EC%9E%85%EB%AC%B8-15803D?style=flat-square" alt="입문">
  <img src="https://img.shields.io/badge/%EB%8F%84%EA%B5%AC-Qoder%20(%EB%A1%9C%EC%BB%AC%20IDE)-475569?style=flat-square" alt="Qoder">
  <img src="https://img.shields.io/badge/%EC%98%88%EC%83%81%20%EC%86%8C%EC%9A%94-%EC%95%BD%2020%EB%B6%84-0284C7?style=flat-square" alt="약 20분">
</p>

---
<!-- WIKI_ONLY_END -->

# 07장. [Track B] Qoder 초기 세팅과 로컬 파일 실무 첫걸음

> **이 장에서 배우는 것**
> - 비개발자 눈높이로 **Qoder**를 10분 만에 안전하게 설치·초기 세팅하는 법
> - **전용 작업 폴더(`ai-workspace`)** 구조와 **Ask 모드 vs Agent 모드**의 차이
> - 코딩을 몰라도 Qoder로 당장 해볼 수 있는 **로컬 실무 3종**(파일 대량 정리, 로컬 CSV 정제·검산, 메일 Draft 파일 일괄 생성)

> [!WARNING]
> **실습 전 30초 보안 체크**
> 절대 `C:\` 전체나 `내 문서`·`공유 드라이브(NAS)`를 통째로 열지 마세요. 반드시 전용 폴더(`ai-workspace`)를 새로 만들고 `samples/` 가상 파일을 복사해 연습합니다. ([02장 보안 수칙](02-안전한-AI-활용과-보안-수칙))

---

## 1. Qoder 초기 세팅 (10분 완성)

> 마지막 확인일: 2026-12-07 | 대상 도구: [Qoder](https://qoder.com) · [Qoder 공식 문서](https://docs.qoder.com)

### Step 1. 설치 및 프라이버시 설정
1. 아직 Python 3·Git·Qoder 설치 전이라면 [00장. 시작 전 PC 초기 세팅 가이드 (macOS · Windows)](00-시작-전-PC-초기-세팅-가이드)를 먼저 완료하세요.
2. [Qoder 공식 사이트](https://qoder.com)에서 OS(macOS / Windows)용 **Qoder**를 설치하고 사내 승인 계정으로 로그인합니다. (설치·업데이트 세부 안내는 [Qoder 공식 문서](https://docs.qoder.com) 참고)
3. **Settings → Privacy**에서 코드·문서 학습 제외 및 프라이버시 옵션을 사내 보안 정책에 맞게 설정합니다.

### Step 2. 표준 전용 작업 폴더(`ai-workspace`) 만들기
내 PC의 안전한 위치(예: `~/Documents/ai-workspace` 또는 `C:\Users\이름\ai-workspace`)에 아래 4개 하위 폴더를 만들고, Qoder에서 **File → Open Folder**로 이 폴더만 엽니다.

```text
ai-workspace/
├── input/      # 작업할 원본 파일 복사본을 넣는 곳 (원본 보존)
├── output/     # Qoder가 새로 생성하는 결과물 저장소
├── templates/  # 보고서 양식·설정 파일 보관
└── logs/       # 자동화 실행 로그 (10장 연계)
```

### Step 3. Ask 모드 vs Agent 모드 & 수동 승인 이해하기
| 모드 | 하는 일 | 언제 쓰나요? |
| :--- | :--- | :--- |
| **Ask / Chat 모드** | 파일 수정 없이 **질문·분석·설명만** 수행 | 외부 스킬 안전성 검토, 파일 내용 요약, 계획 상담 |
| **Agent 모드** | 실제로 **파일을 생성·수정하고 스크립트를 실행** | 파일 이름 일괄 변경, CSV 정제, 대시보드 빌드, Git 작업 |

> [!IMPORTANT]
> **초기에는 반드시 "수동 승인(Manual Approval)" 상태를 유지하세요.**
> Qoder가 터미널 명령이나 파일 수정 팝업을 띄우면, 내용을 5초간 읽고(삭제·외부 전송이 없는지 확인) **Approve**(승인)를 누르는 습관이 가장 안전합니다.

---

## 2. Qoder 첫 테스트 (읽기 전용 확인)
Qoder 채팅창을 열고 아래 한 줄을 입력해 보세요.
```text
현재 작업 폴더에 어떤 폴더와 파일이 있는지 목록만 알려줘. 어떤 파일도 수정하거나 생성하지 마.
```
폴더 구조가 정확히 출력되면 Qoder 준비 완료입니다!

---

## 3. 비전공자를 위한 Qoder 로컬 실무 3종

### 실무 1. 수십 개 파일 이름 일괄 정리 (Dry-run 필수 패턴)
지저분하게 쌓인 영수증·회의록·계약서 사본 파일 이름을 규칙대로 한 번에 정리합니다.
```text
input/ 폴더 안의 파일들을 'YYYYMMDD_카테고리_원본명' 규칙으로 정리하고 싶어.
지금 바로 이름을 바꾸지 말고(Dry-run), 먼저 [현재 파일명 | 변경 예정 파일명 | 분류 근거] 표만 보여줘.
내가 확인하고 "실행해"라고 답하면 그때 output/renamed/ 폴더에 복사본으로 저장해줘.
```

### 실무 2. 민감·대용량 CSV 로컬 정제 및 재사용 스크립트 생성 (`samples/sample-sales-settlement.csv`)
웹 AI에 올리기 부담스러운 엑셀·CSV를 **내 PC 안에서 직접 Python 스크립트로 정제·검산**합니다.
1. `samples/sample-sales-settlement.csv`를 `input/` 폴더에 복사합니다.
2. Qoder Agent 모드에 아래처럼 지시합니다:
   ```text
   input/sample-sales-settlement.csv를 분석하고 정제해줘.
   1) 중복 주문번호(ORD-2026-003) 1건 제거, 날짜를 YYYY-MM-DD로 통일, 금액 누락 행은 별도 오류 목록으로 분리.
   2) 정제 결과는 output/cleaned_settlement.csv, 채널별 집계 요약은 output/summary.md로 저장.
   3) 다음 달에도 재사용할 수 있도록 정제 스크립트를 output/clean_settlement.py로 남겨줘.
   4) 원본 input/ 파일은 절대 수정하지 마.
   ```

### 실무 3. CSV 기반 개인화 업무 메일 Draft 일괄 생성 (`samples/sample-mail-recipients.csv`)
웹 AI에서는 50명에게 보낼 개인화 메일을 하나씩 복사해야 하지만, Qoder는 **수신자별 초안 파일을 5초 만에 일괄 생성**합니다. (실제 발송은 반드시 사람이 검수 후 진행 — **Human-in-the-loop**)
```text
input/sample-mail-recipients.csv를 읽고 각 담당자별 "12월 정기 점검 안내" 개인화 메일 초안을 작성해줘.
실제 메일을 발송하지 말고, output/mail-drafts/ 폴더에 "<고객사명>_<담당자명>.md" 파일로 저장한 뒤
[고객사명 | 담당자 | 이메일 | 점검일 | 생성된 파일명] 검수표를 출력해줘.
```

---

## 4. 로컬 실무 검수 체크리스트
- [ ] `input/` 원본 파일이 수정되거나 삭제되지 않았는가?
- [ ] 생성된 CSV 합계가 원본 엑셀 `SUM` 검산과 일치하는가?
- [ ] 메일 초안 파일 3건 이상을 열어 수신자·회사명·일정이 엇갈리지 않았는지 확인했는가?

---

## 5. 다음 단계
Qoder로 로컬 작업을 한 번 해봤다면, 이제 매번 길게 설명하지 않아도 Qoder가 자동으로 읽어 적용하는 **3대 표준 설정 파일**(`AGENTS.md`, `.qoder/rules/design.md`, `.qoder/skills/<이름>/SKILL.md`)을 배웁니다.
- **다음 장**: [08장. Qoder 설정 파일 최적화: AGENTS.md · Rules(DESIGN.md) · SKILL.md](08-Qoder-설정-파일-최적화-AGENTS-RULES-SKILL)
- **첫 API 스킬 바로 만들기**: 키 없이 10분 만에 실행하는 [B1. 구글 트렌드 RSS 자동 수집 스킬 실습](B1-실습-Qoder-구글트렌드-RSS)

<!-- WIKI_ONLY_START -->
---

| ◀ 이전 장 | 🏠 목차 | 다음 장 ▶ |
| :--- | :---: | ---: |
| [← 06장. 웹 AI 심화 (연결·병렬·HTML 대시보드)](06-웹AI-심화-연결-병렬-리서치와-HTML-대시보드) | [홈으로](Home) | [08장. Qoder 설정 파일 최적화 (AGENTS·Rules·SKILL) →](08-Qoder-설정-파일-최적화-AGENTS-RULES-SKILL) |
<!-- WIKI_ONLY_END -->
