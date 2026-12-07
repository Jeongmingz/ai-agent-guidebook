<!-- WIKI_ONLY_START -->
<a id="top"></a>

[🏠 Home](Home) › **Track B. 로컬 Qoder** › `10장. Git 팀 공유 & 사내망 PC 자동화`

<p>
  <img src="https://img.shields.io/badge/Track-Track%20B%20%EB%A1%9C%EC%BB%AC%20Qoder-6D28D9?style=flat-square" alt="Track B">
  <img src="https://img.shields.io/badge/%EB%82%9C%EC%9D%B4%EB%8F%84-%EC%8B%AC%ED%99%94-7C3AED?style=flat-square" alt="심화">
  <img src="https://img.shields.io/badge/%EB%8F%84%EA%B5%AC-Qoder%20%C2%B7%20Git%20%C2%B7%20Scheduler-475569?style=flat-square" alt="Git·자동화">
  <img src="https://img.shields.io/badge/%EC%98%88%EC%83%81%20%EC%86%8C%EC%9A%94-%EC%95%BD%2025%EB%B6%84-0284C7?style=flat-square" alt="약 25분">
</p>

---
<!-- WIKI_ONLY_END -->

# 10장. [Track B] Qoder 스킬 Git 팀 공유 & 사내망·VPN 'PC 켜두기' 자동화

> **이 장에서 배우는 것**
> - "카톡으로 `SKILL_최종_진짜최종.md` 주고받기"를 끝내는 **비전공자용 Git 5대 개념과 Qoder 자연어 Git 워크플로우**
> - 사내 고정 IP·VPN 제약으로 클라우드 자동화(Zapier/Make 등)가 막힐 때 쓰는 **'PC 켜두기' 로컬 정기 자동화** 아키텍처
> - 절전 방지, VPN 끊김 감지, 로그·실패 알림, Dry-run, 그리고 IT팀/사내 서버 이관 기준

> [!WARNING]
> **실습 전 30초 보안 체크**
> 1) Git 저장소에는 반드시 `.gitignore`로 실제 고객 CSV, `output/`, `.env`(비밀번호·API 키)를 차단하세요.
> 2) 사내망·ERP·DB에 자동 접근하는 스크립트는 반드시 **IT/보안 담당자의 사전 승인**을 받고, 대외 발송·정산 확정은 사람이 최종 확인(Human-in-the-loop)합니다. ([02장 보안 수칙](02-안전한-AI-활용과-보안-수칙))

---

## 1. Part A — Qoder 스킬 Git 관리와 팀 공유

### 비전공자가 알아야 할 Git 개념 딱 5가지
(더 자세한 기초 설명은 [GitHub 시작 가이드(한국어)](https://docs.github.com/ko/get-started)를 참고하세요.)
| Git 용어 | 쉬운 비유 | 실무 역할 |
| :--- | :--- | :--- |
| **Repository (저장소)** | 팀 공용 공식 캐비닛 | `AGENTS.md`, `DESIGN.md`, `.qoder/skills/` 보관 |
| **Branch (브랜치)** | 내 책상 위 수정 사본 | 공식본(`main`)을 건드리지 않고 내 수정본 작업 |
| **Commit (커밋)** | 변경 사유가 붙은 저장 | *"부가세 별도 규칙 추가"*처럼 이유를 남겨 저장 |
| **Pull Request (PR)** | 팀장·동료 결재 상신 | 검토·승인 후 공식본(`main`)에 반영 |
| **Pull / Push** | 최신본 받기 / 수정본 올리기 | 아침에 `Pull`, 개선 후 `Push` |

### 팀 공용 스킬 저장소 표준 구조 (비공개 Private 권장)
```text
team-ai-skills/
├── .gitignore                 # input/, output/, .env, 실제 CSV 절대 제외
├── README.md                  # 팀원 온보딩 안내 및 스킬 목록
├── CHANGELOG.md               # 날짜별 변경 이력
├── AGENTS.md                  # 팀 공통 기본 규칙서
├── DESIGN.md                  # 팀 공통 디자인 기준
└── .qoder/
    ├── rules/design.md        # Qoder Rules 등록용
    └── skills/
        ├── weekly-report-builder/SKILL.md
        └── settlement-checker/SKILL.md
```

### Qoder에서 명령어 외우지 않고 자연어로 Git 운영하기
> 마지막 확인일: 2026-12-07 | 대상 도구: Qoder

- **아침에 최신 팀 스킬 동기화하기**:
  ```text
  현재 저장소에서 main 브랜치의 최신 변경사항을 안전하게 내려받아줘(git pull).
  내가 로컬에서 수정 중인 파일이 있으면 먼저 알려줘.
  ```
- **개선한 스킬을 팀에 PR로 제안하기**:
  ```text
  수정한 .qoder/skills/weekly-report-builder/SKILL.md를 팀에 공유하고 싶어.
  1) 새 브랜치(docs/update-weekly-report)를 만들고
  2) 변경 이유를 한국어 커밋 메시지로 커밋한 뒤
  3) 팀원이 리뷰하기 좋은 Pull Request 제목과 요약을 작성해줘.
  실제 push 전에 나에게 먼저 확인을 받아줘.
  ```

---

## 2. Part B — 사내망·VPN 환경과 'PC 켜두기' 자동화 운영

사내 ERP·정산 어드민·파일 서버는 보안을 위해 **허용된 사내 고정 IP 또는 VPN 내부 접속만 허용**합니다. 외부 클라우드 SaaS 자동화가 방화벽에 막힐 때, 승인된 사내 PC(또는 팀 공용 맥미니/업무 PC)에서 Qoder가 만든 로컬 스크립트를 정기 실행하는 패턴이 가장 현실적입니다.

```mermaid
flowchart LR
    VPN["사내망 / VPN 연결 확인"] --> Fetch["1단계: 로컬 PC에서 승인된 사내 CSV·파일 수집"]
    Fetch --> Clean["2단계: Python 스크립트로 정제·비식별화·검산"]
    Clean --> AI["3단계: 리포트·HTML 대시보드 생성 (Qoder / 승인 AI)"]
    AI --> Out["4단계: 결과 저장 + 로그 기록 + 담당자 알림 (Draft/확인)"]
```

### 'PC 켜두기' 자동화 4대 핵심 요소
1. **OS 정기 스케줄러**:
   - **macOS**: `launchd` (잠자기 해제 후 누락 작업 처리에 유리) 또는 `cron`
   - **Windows**: **작업 스케줄러(Task Scheduler)** ("매일 오전 8시 30분 실행" GUI 설정)
2. **절전 방지 & 화면 잠금**:
   - 전원 연결 시 절전 모드 해제(macOS `caffeinate -dims` / Windows 전원 옵션). 단, 자리를 비울 때 **화면 잠금(Lock Screen)은 반드시 유지**합니다.
3. **사전 점검(Preflight Check)**:
   - 실행 시작 시 ① 사내망/VPN 연결 정상 여부, ② 오늘 처리할 입력 파일 도착 여부, ③ 오늘 이미 실행했는지(중복 실행 방지) 3가지를 먼저 검사합니다.
4. **실행 로그 & 장애 알림**:
   - 매 실행 결과를 `logs/YYYYMMDD_run.log`에 남기고, 실패·0건·이상치 감지 시 사내 승인 메신저(Teams/Slack 웹훅)로 즉시 알립니다.

### Qoder로 안전한 정기 자동화 스크립트 생성하기 (복붙 프롬프트)
> 마지막 확인일: 2026-12-07 | 대상 도구: Qoder

```text
매일 오전 8시 30분에 input/ 폴더의 오늘 날짜 CSV를 읽어 정산 요약 보고서를 output/에 저장하는 파이썬 자동화 스크립트를 만들어줘.
[필수 안전 요구사항]
1) --dry-run 옵션을 지원해, 테스트 시에는 파일 저장·알림 없이 예정 작업만 출력할 것.
2) 원본 파일이 없거나 0건이면 logs/YYYYMMDD.log에 원인을 기록하고 안전 종료할 것.
3) 웹훅 URL·토큰은 코드에 적지 말고 .env에서 읽도록 하고 .env.example만 생성할 것.
4) 동료가 휴가 중에도 끄고 켤 수 있는 1페이지 운영 매뉴얼(RUNBOOK.md)과 macOS(launchd)·Windows(작업 스케줄러) 등록 가이드를 함께 작성해줘.
```

---

## 3. 자동화 운영 안전 체크리스트 & IT 이관 기준

### 배포 전 5대 체크리스트
- [ ] `--dry-run` 모드로 정상 / 빈 파일 / 오류 파일 3가지 시나리오를 통과했는가?
- [ ] 같은 날 실수로 두 번 실행해도 중복 합산·중복 알림이 발생하지 않는가(멱등성)?
- [ ] 코드와 Git에 비밀번호·토큰이 전혀 없고 `.env`가 `.gitignore`에 포함되었는가? ([L0. API 키 보안 수칙](L0-API-인증-및-키-발급-가이드) 참고)
- [ ] 담당자 부재 시 동료가 중단·재실행할 수 있는 `RUNBOOK.md`가 있는가?
- [ ] 대외 발송·금전 확정·DB 쓰기는 자동 실행하지 않고 사람 검수 단계를 분리했는가?

### 언제 'PC 켜두기'를 졸업하고 IT팀/사내 서버로 이관할까요?
- 전사·다수 부서가 매일 의존하는 핵심 지표가 되었을 때
- 고객 개인정보나 대규모 재무 원장을 직접 처리해야 할 때
- 주말·야간 포함 24시간 365일 무중단 실행이 필요할 때

---

## 4. 다음 단계
자동 정제된 로컬 CSV 데이터를 매달 클릭 한 번(또는 스케줄러 자동 실행)으로 **오프라인 호환 HTML 대시보드**로 빌드하고 사내에 안전하게 배포하는 마지막 챕터로 이동합니다.
- **다음 장**: [11장. Qoder 로컬 CSV 연동 HTML 대시보드 자동 빌드 & 사내 배포](11-Qoder-로컬-CSV-연동-HTML-대시보드-자동-빌드)
- **정기 자동화 연계 API 실습**: [B1. 구글 트렌드 RSS 스킬](B1-실습-Qoder-구글트렌드-RSS) · [B2. 네이버 검색 API 스킬](B2-실습-Qoder-네이버-검색-API)을 스케줄러에 등록해 매일 아침 자동 리포트를 받아보세요.

<!-- WIKI_ONLY_START -->
---

| ◀ 이전 장 | 🏠 목차 | 다음 장 ▶ |
| :--- | :---: | ---: |
| [← 09장. 스킬 설계·보안감사·파이프라인](09-Qoder-스킬-설계-보안감사와-파이프라인) | [홈으로](Home) | [11장. 로컬 CSV HTML 대시보드 자동 빌드 →](11-Qoder-로컬-CSV-연동-HTML-대시보드-자동-빌드) |
<!-- WIKI_ONLY_END -->
