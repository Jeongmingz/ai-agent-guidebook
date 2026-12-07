<!-- WIKI_ONLY_START -->
<a id="top"></a>

[🏠 Home](Home) › **Track B. 로컬 Qoder** › `11장. 로컬 CSV HTML 대시보드 자동 빌드`

<p>
  <img src="https://img.shields.io/badge/Track-Track%20B%20%EB%A1%9C%EC%BB%AC%20Qoder-6D28D9?style=flat-square" alt="Track B">
  <img src="https://img.shields.io/badge/%EB%82%9C%EC%9D%B4%EB%8F%84-%EC%8B%AC%ED%99%94-7C3AED?style=flat-square" alt="심화">
  <img src="https://img.shields.io/badge/%EB%8F%84%EA%B5%AC-Qoder%20%C2%B7%20DESIGN.md%20%C2%B7%20HTML-475569?style=flat-square" alt="대시보드">
  <img src="https://img.shields.io/badge/%EC%98%88%EC%83%81%20%EC%86%8C%EC%9A%94-%EC%95%BD%2020%EB%B6%84-0284C7?style=flat-square" alt="약 20분">
</p>

---
<!-- WIKI_ONLY_END -->

# 11장. [Track B] Qoder 로컬 CSV 연동 HTML 대시보드 자동 빌드 & 사내 배포

> **이 장에서 배우는 것**
> - 웹 AI(6장)에서 한 번 만들고 끝나는 대시보드와 달리, **Qoder로 매달 CSV만 갈아 끼우면 1초 만에 최신 HTML 대시보드가 자동 재생성되는 파이프라인**을 만드는 법
> - `.qoder/rules/design.md`(`DESIGN.md`)를 자동 적용해 브랜드 톤과 오프라인(No-CDN) 호환성을 보장하는 방법
> - 완성된 HTML 대시보드를 **사내에 안전하게 배포하는 3가지 방법**과 배포 전 보안 검수 체크리스트

> [!WARNING]
> **실습 전 30초 보안 체크**
> 단일 HTML 파일 안에 데이터가 포함되면 받는 사람 누구나 "소스 보기(`Ctrl+U`)"로 숫자를 확인할 수 있습니다. **고객 실명·개별 단가 원장 전체를 HTML에 넣지 말고, 반드시 집계·비식별화된 요약 지표만 포함**하세요. ([02장 보안 수칙](02-안전한-AI-활용과-보안-수칙))

---

## 1. Track A(웹 AI) vs Track B(Qoder) 대시보드 제작의 차이

| 구분 | 🌐 Track A (Claude Artifacts / ChatGPT Canvas) | 🖥️ Track B (Qoder 로컬 자동 빌드) |
| :--- | :--- | :--- |
| **적합한 상황** | 1회성 임원 보고용 시안을 5분 만에 뽑을 때 | **매주·매달 반복해서 갱신되는 정기 대시보드** |
| **데이터 갱신** | 매달 새 숫자를 다시 복사·업로드해 재생성 | `input/` 폴더에 새 CSV만 넣고 `python3 build_dashboard.py` 1초 실행 |
| **사내망·자동화 연계** | 수동 다운로드 후 공유 | [10장 스케줄러](10-Qoder-스킬-Git-팀공유와-사내망-PC-자동화)와 연결해 매일 아침 자동 갱신 가능 |

---

## 2. 실전 실습: Qoder로 재사용 가능한 대시보드 빌더 만들기

> 마지막 확인일: 2026-12-07 | 대상 도구: Qoder

### Step 1. 준비물 확인
- `.qoder/rules/design.md` ([08장](08-Qoder-설정-파일-최적화-AGENTS-RULES-SKILL)에서 등록한 `DESIGN.md` 규칙)
- `input/sample-sales-settlement.csv` (`samples/`에서 복사한 가상 매출·정산 CSV)

### Step 2. Qoder Agent 모드 실행 프롬프트
```text
.qoder/rules/design.md의 색상(#1E3A8A 네이비, #2563EB 블루)·폰트·컴포넌트 규칙을 따라,
input/sample-sales-settlement.csv를 읽어 output/sales-dashboard.html을 자동 생성하는
파이썬 빌드 스크립트(scripts/build_dashboard.py)를 만들고 실행해줘.

[데이터 정제·집계 규칙]
1) 중복 주문(ORD-2026-003)은 1건만 반영하고, 금액 누락 행(ORD-2026-007)은 집계에서 제외하되
   대시보드 상단 경고 배너에 "확인 필요 1건"으로 별도 표시할 것.
2) 환불(음수 금액)은 순매출에 반영하고 환불 건수·금액을 보조 지표로 표시할 것.
3) HTML 내부에는 개별 원장 행 전체를 넣지 말고, 집계 요약 데이터와 확인 필요 오류 행만 포함할 것.

[화면 구성 및 오프라인 호환]
1) 외부 인터넷이 차단된 사내망에서도 깨지지 않도록 외부 CDN 없이 순수 HTML/CSS/SVG/JS만으로 구현.
2) 상단 헤더(제목·기준일·인쇄/PDF 버튼) → KPI 카드 4개 → 채널별 필터 버튼 → SVG 차트 → 하단 집계표 → 푸터.
3) 빌드 완료 후 터미널에 KPI 4개 검산 수치를 출력해 내가 원본 엑셀과 대조할 수 있게 해줘.
```

### Step 3. 다음 달 갱신 방법 (1초 완료)
다음 달 정산 파일이 나오면 `input/`에 새 CSV를 넣고 Qoder(또는 터미널·[10장 스케줄러](10-Qoder-스킬-Git-팀공유와-사내망-PC-자동화))에서 스크립트만 다시 실행하면 동일한 디자인의 최신 대시보드가 즉시 생성됩니다.

---

## 3. 사내 배포 3가지 방식 비교

| 배포 방식 | 공유 방법 | 장점 | 주의사항 |
| :--- | :--- | :--- | :--- |
| **1. 단일 HTML 파일 공유** | 사내 메신저(Teams/Slack)·공유폴더(NAS)에 `.html` 게시 | 서버 설정 불필요, 10초 만에 공유 | 일부 사내 메일 보안 정책상 `.html` 첨부 차단 가능 (공유폴더/압축 링크 활용) |
| **2. 사내 인트라넷 / SharePoint / 사내 웹서버** | 공용 웹 경로에 업로드 후 내부 URL 공유 | 링크 클릭만으로 항상 최신 버전 열람 | 부서별 접근 권한 및 업로드 절차 사전 확인 |
| **3. 사내 GitHub Pages (Private/Enterprise)** | [10장](10-Qoder-스킬-Git-팀공유와-사내망-PC-자동화) Git 자동화와 연계해 자동 웹 게시 ([GitHub Pages 문서](https://docs.github.com/ko/pages)) | 매일 아침 최신 대시보드 자동 반영 | **절대 Public(공개) 저장소에 사내 데이터 대시보드를 올리지 말 것!** |

---

## 4. 사내 배포 전 최종 검수 체크리스트
- [ ] **민감 데이터 차단**: HTML 소스(`Ctrl+U`)에 고객 실명·연락처·개별 계약 단가가 숨어 있지 않은가?
- [ ] **수치 100% 일치**: KPI 카드·차트·상세 표의 합계가 서로 맞고 원본 엑셀 `SUM` 검산과 일치하는가?
- [ ] **오프라인·사내망 호환**: 인터넷을 끈 상태에서도 차트·필터·표가 깨지지 않는가?
- [ ] **인쇄/PDF 호환**: 브라우저 `Cmd/Ctrl + P` 인쇄 미리보기에서 잘림 없이 A4에 들어가는가?
- [ ] **메타 표기**: 하단 푸터에 기준일, 데이터 출처, 작성 부서가 명시되어 있는가?

---

## 5. 다음 단계
Track B(로컬 Qoder) 본문 과정을 모두 완주했습니다! 이제 실제 검색·트렌드 API를 연동해 스킬과 대시보드를 자동 빌드하는 **Track B 실전 API 실습**으로 이어가거나, 12장 템플릿 원본을 바로 활용하세요.
- **Track B 실전 API 실습 (추천)**: [L0. API 인증·키 발급 가이드](L0-API-인증-및-키-발급-가이드) → [B1. 구글 트렌드](B1-실습-Qoder-구글트렌드-RSS) → [B2. 네이버 검색](B2-실습-Qoder-네이버-검색-API) → [B3. 네이버 데이터랩 대시보드](B3-실습-Qoder-네이버-데이터랩) → [B4. 구글 서치콘솔 SEO](B4-실습-Qoder-구글-서치콘솔) → [B5. 네이버 검색광고](B5-실습-Qoder-네이버-검색광고)
- **복붙 템플릿·프롬프트 원본**: [12장. 트랙별 복붙 템플릿과 프롬프트 모음](12-트랙별-복붙-템플릿과-프롬프트-모음)

<!-- WIKI_ONLY_START -->
---

| ◀ 이전 장 | 🏠 목차 | 다음 장 ▶ |
| :--- | :---: | ---: |
| [← 10장. Git 팀 공유 & 사내망 PC 자동화](10-Qoder-스킬-Git-팀공유와-사내망-PC-자동화) | [홈으로](Home) | [12장. 트랙별 복붙 템플릿과 프롬프트 →](12-트랙별-복붙-템플릿과-프롬프트-모음) |
<!-- WIKI_ONLY_END -->
