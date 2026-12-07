<!-- WIKI_ONLY_START -->
<a id="top"></a>

> _이 위키는 [Jeongmingz/ai-agent-guidebook](https://github.com/Jeongmingz/ai-agent-guidebook) 저장소의 `wiki/`에서 자동 동기화되며, 수정 시 **GitHub Docs 사이트 + 통합 PDF + Wiki**가 함께 갱신됩니다._

<p align="center">
  <img src="assets/banner.svg" alt="사내 비개발 직군을 위한 AI 에이전트 실무 가이드북" width="100%">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Track%20A-ChatGPT%20%7C%20Gemini%20%7C%20Claude-0969DA?style=flat-square" alt="Track A 웹 AI">
  <img src="https://img.shields.io/badge/Track%20B-Qoder%20(%EB%A1%9C%EC%BB%AC%20%EC%97%90%EC%9D%B4%EC%A0%84%ED%8A%B8)-6D28D9?style=flat-square" alt="Track B 로컬 Qoder">
  <img src="https://img.shields.io/badge/Structure-14%EC%9E%A5%20%2B%20API%20%EC%8B%A4%EC%8A%B5%2011%ED%8E%B8-15803D?style=flat-square" alt="14장 + API 실습 11편">
</p>

<p align="center">
  <a href="https://jeongmingz.github.io/ai-agent-guidebook/"><img height="32" src="https://img.shields.io/badge/%F0%9F%8C%90_GitHub_Docs_%EC%82%AC%EC%9D%B4%ED%8A%B8_%EC%97%B4%EA%B8%B0-0969DA?style=for-the-badge" alt="GitHub Docs 사이트"></a>
  &nbsp;
  <a href="https://github.com/Jeongmingz/ai-agent-guidebook/raw/main/dist/AI-%EC%97%90%EC%9D%B4%EC%A0%84%ED%8A%B8-%EC%8B%A4%EB%AC%B4-%EA%B0%80%EC%9D%B4%EB%93%9C%EB%B6%81.pdf"><img height="32" src="https://img.shields.io/badge/%F0%9F%93%A5_%EC%B5%9C%EC%8B%A0_%ED%86%B5%ED%95%A9_PDF_%EB%8B%A4%EC%9A%B4%EB%A1%9C%EB%93%9C-15803D?style=for-the-badge" alt="최신 통합 PDF"></a>
  &nbsp;
  <a href="https://github.com/Jeongmingz/ai-agent-guidebook/tree/main/templates"><img height="32" src="https://img.shields.io/badge/%F0%9F%93%82_%ED%91%9C%EC%A4%80_%ED%85%9C%ED%94%8C%EB%A6%BF-475569?style=for-the-badge" alt="표준 템플릿"></a>
</p>

---
<!-- WIKI_ONLY_END -->

# 사내 비개발 직군을 위한 AI 에이전트 실무 가이드북

기획·영업·CS·운영 등 **비개발 실무자**가 업무 성격에 따라 **웹 AI 에이전트**(ChatGPT · Gemini · Claude)와 **로컬 에이전트**(Qoder)를 명확히 구분해 안전하고 효율적으로 활용할 수 있도록 만든 사내 레퍼런스 매뉴얼입니다.

> [!NOTE]
> **트랙별로 골라 읽으세요!**
> 모든 분이 **공통 필수**(0~2장)를 먼저 읽은 뒤, 브라우저에서 바로 일하고 싶다면 **Track A**(웹 AI · 3~6장), 내 PC 폴더 자동화와 팀 스킬 운영까지 확장하고 싶다면 **Track B**(로컬 Qoder · 7~11장)로 이동하시면 됩니다.

---

## 1. 두 가지 트랙 한눈에 고르기

| 구분 | 🌐 Track A · 웹 에이전트 (ChatGPT · Gemini · Claude) | 🖥️ Track B · 로컬 에이전트 (Qoder) |
| :--- | :--- | :--- |
| **실행 방식** | 웹 브라우저에서 별도 설치 없이 즉시 사용 | 내 PC에 설치해 작업 폴더(Workspace)를 직접 열고 실행 |
| **핵심 강점** | 문서·회의록·메일 작성, Deep Research 리서치, Google Workspace 연동, CSV 업로드 분석, Canvas/Artifacts 미리보기 | 수십 개 로컬 파일 정리·변환, 대용량 엑셀 로컬 정제, `AGENTS.md`·`SKILL.md`·`DESIGN.md` 파일 관리, Git 팀 공유, 사내망 정기 자동화 |
| **맞춤화 방식** | UI 설정 화면(Custom Instructions · Projects · Gems · GPTs) | 표준 마크다운 파일(`AGENTS.md`, `.qoder/rules/`, `.qoder/skills/`) |
| **추천 독자** | 당장 내일부터 문서·메일·리서치 생산성을 높이고 싶은 모든 실무자 | 반복 파일·정산·대시보드 업무를 팀 단위 시스템으로 자동화하고 싶은 실무자 |
| **바로 시작** | [03장. 웹 AI 초기 세팅](03-웹AI-초기-세팅과-플랜-보안) | [07장. Qoder 초기 세팅과 로컬 실무](07-Qoder-초기-세팅과-로컬-파일-실무) |

---

## 2. 전체 커리큘럼 (3부 트랙 · 14장)

### 공통 필수 (00~02장)
- [00장. 시작 전 PC 초기 세팅 가이드 (macOS · Windows · 웹 환경별)](00-시작-전-PC-초기-세팅-가이드)
- [01장. AI 에이전트란? 웹 AI vs 로컬 Qoder 트랙 선택 가이드](01-트랙-선택-웹AI-vs-로컬Qoder)
- [02장. 안전한 AI 활용과 보안 수칙 (웹 보안 vs 로컬 보안)](02-안전한-AI-활용과-보안-수칙)

### Track A. 웹 에이전트 실무 — ChatGPT · Gemini · Claude (03~06장)
- [03장. 웹 AI 3종 초기 세팅과 플랜·보안 설정](03-웹AI-초기-세팅과-플랜-보안)
- [04장. 웹 AI 맞춤화: Custom Instructions · Projects · Gems · GPTs](04-웹AI-맞춤화-지침-Projects-Gems-GPTs)
- [05장. 웹 AI 4대 실무: 문서·메일·엑셀·Deep Research 리서치](05-웹AI-4대-실무-문서-메일-엑셀-리서치)
- [06장. 웹 AI 심화: 다단계 연결·병렬 리서치 & HTML 대시보드](06-웹AI-심화-연결-병렬-리서치와-HTML-대시보드)

### Track B. 로컬 에이전트 실무 — Qoder (07~11장)
- [07장. Qoder 초기 세팅과 로컬 파일 실무 첫걸음](07-Qoder-초기-세팅과-로컬-파일-실무)
- [08장. Qoder 설정 파일 최적화: AGENTS.md · Rules(DESIGN.md) · SKILL.md](08-Qoder-설정-파일-최적화-AGENTS-RULES-SKILL)
- [09장. Qoder 스킬 설계·외부 스킬 보안 감사·연결/병렬 파이프라인](09-Qoder-스킬-설계-보안감사와-파이프라인)
- [10장. Qoder 스킬 Git 팀 공유 & 사내망·VPN 'PC 켜두기' 자동화](10-Qoder-스킬-Git-팀공유와-사내망-PC-자동화)
- [11장. Qoder 로컬 CSV 연동 HTML 대시보드 자동 빌드 & 사내 배포](11-Qoder-로컬-CSV-연동-HTML-대시보드-자동-빌드)

### 부록 (12~13장)
- [12장. 트랙별 복붙 템플릿과 프롬프트 모음](12-트랙별-복붙-템플릿과-프롬프트-모음)
- [13장. 공식 링크 및 참고 자료 모음](13-공식-링크-및-참고-자료-모음)

### 실전 API 연동 실습 (공통 인증 + Track A 5편 + Track B 5편)
- **[🔑 L0. API 인증 및 키 발급 완벽 가이드 (공통 단일 원본)](L0-API-인증-및-키-발급-가이드)**
- **Track A 실습 (Google Sheets + 웹 AI)**:
  - [Lab A1. [기초] 구글 트렌드 급상승 RSS](A1-실습-Sheets웹AI-구글트렌드-RSS)
  - [Lab A2. [초중급] 네이버 검색 API 노출 순위](A2-실습-Sheets웹AI-네이버-검색-API)
  - [Lab A3. [초중급] 네이버 데이터랩 트렌드 비교](A3-실습-Sheets웹AI-네이버-데이터랩)
  - [Lab A4. [심화] 구글 서치콘솔 SEO 순위](A4-실습-Sheets웹AI-구글-서치콘솔)
  - [Lab A5. [심화] 네이버 검색광고 월간 검색량](A5-실습-Sheets웹AI-네이버-검색광고)
- **Track B 실습 (로컬 Qoder 스킬)**:
  - [Lab B1. [기초] 구글 트렌드 급상승 RSS 수집 스킬](B1-실습-Qoder-구글트렌드-RSS)
  - [Lab B2. [초중급] 네이버 검색 API 순위 스킬](B2-실습-Qoder-네이버-검색-API)
  - [Lab B3. [초중급] 네이버 데이터랩 + HTML 대시보드 스킬](B3-실습-Qoder-네이버-데이터랩)
  - [Lab B4. [심화] 구글 서치콘솔 SEO 순위 스킬](B4-실습-Qoder-구글-서치콘솔)
  - [Lab B5. [심화] 네이버 검색광고 검색량 스킬](B5-실습-Qoder-네이버-검색광고)

---

## 3. 업데이트 및 배포 안내
- **도구별 최신성 표기**: AI 도구는 메뉴와 기능이 수시로 바뀝니다. 각 도구별 섹션 상단에 `마지막 확인일: YYYY-MM-DD`를 기록해 두었으니, 화면이 조금 다르다면 최신 메뉴명을 확인해 주세요.
- **3중 자동 동기화**: `wiki/` 원본을 수정해 `main`에 푸시하면 **GitHub Docs 사이트(Pages) + GitHub Wiki + 통합 PDF**가 자동으로 함께 갱신됩니다.
