---
layout: home

hero:
  name: "AI 에이전트 실무 가이드북"
  text: "웹 AI(ChatGPT·Gemini·Claude) vs 로컬(Qoder) 2-트랙 매뉴얼"
  actions:
    - theme: brand
      text: 00장 · 내 환경 10초 세팅 진단 →
      link: /guide/00-시작-전-PC-초기-세팅-가이드
    - theme: alt
      text: 🌐 Track A (웹 AI 3종)
      link: /guide/03-웹AI-초기-세팅과-플랜-보안
    - theme: alt
      text: 🖥️ Track B (로컬 Qoder)
      link: /guide/07-Qoder-초기-세팅과-로컬-파일-실무
    - theme: alt
      text: 📥 통합 PDF 다운로드
      link: https://github.com/Jeongmingz/ai-agent-guidebook/raw/main/dist/AI-%EC%97%90%EC%9D%B4%EC%A0%84%ED%8A%B8-%EC%8B%A4%EB%AC%B4-%EA%B0%80%EC%9D%B4%EB%93%9C%EB%B6%81.pdf

features:
  - icon: 🧭
    title: 공통 필수 (00~02장)
    details: macOS·Windows·웹 환경별 Python·Git·Qoder 초기 세팅, 웹 AI vs 로컬 Qoder 트랙 선택, 웹·로컬 분리 보안 수칙
    link: /guide/00-시작-전-PC-초기-세팅-가이드
    linkText: 공통 필수 보기
  - icon: 🌐
    title: Track A · 웹 AI 실무 (03~06장 · L0 · A1~A5)
    details: 설치 없이 브라우저에서 ChatGPT·Gemini·Claude 초기 세팅, Projects·Gems·GPTs 맞춤화, 4대 실무, Google Sheets 연동 5대 API 실습
    link: /guide/03-웹AI-초기-세팅과-플랜-보안
    linkText: Track A 시작하기
  - icon: 🖥️
    title: Track B · 로컬 Qoder 실무 (07~11장 · L0 · B1~B5)
    details: 내 PC 폴더 대량 파일 정리, AGENTS.md·Rules(DESIGN.md)·SKILL.md, Git 팀 공유, 사내망 자동화, Python 기반 5대 API 스킬 실습
    link: /guide/07-Qoder-초기-세팅과-로컬-파일-실무
    linkText: Track B 시작하기
---

<div class="gh-docs-section">
  <TrackSwitcher variant="inline" />

  <h2>트랙별 전체 목차 (본문 14장 · 실전 API 실습 11편)</h2>
  <div class="gh-docs-grid">
    <div class="gh-docs-card">
      <h3>🧭 공통 필수 &amp; 부록 (00~02 · 12~13장)</h3>
      <ul>
        <li><a href="./guide/00-시작-전-PC-초기-세팅-가이드.html">00장. 시작 전 PC 초기 세팅 가이드 (macOS·Windows·웹)</a></li>
        <li><a href="./guide/01-트랙-선택-웹AI-vs-로컬Qoder.html">01장. 웹 AI vs 로컬 Qoder 트랙 선택 가이드</a></li>
        <li><a href="./guide/02-안전한-AI-활용과-보안-수칙.html">02장. 안전한 AI 활용과 보안 수칙 (웹 vs 로컬)</a></li>
        <li><a href="./guide/12-트랙별-복붙-템플릿과-프롬프트-모음.html">12장. 트랙별 복붙 템플릿과 프롬프트 모음</a></li>
        <li><a href="./guide/13-공식-링크-및-참고-자료-모음.html">13장. 공식 링크 및 참고 자료 모음</a></li>
      </ul>
    </div>
    <div class="gh-docs-card" data-track-only="track-a">
      <h3>🌐 Track A · 웹 AI 본문 (03~06장)</h3>
      <ul>
        <li><a href="./guide/03-웹AI-초기-세팅과-플랜-보안.html">03장. 웹 AI 3종 초기 세팅과 플랜·보안 설정</a></li>
        <li><a href="./guide/04-웹AI-맞춤화-지침-Projects-Gems-GPTs.html">04장. 웹 AI 맞춤화: Projects · Gems · GPTs</a></li>
        <li><a href="./guide/05-웹AI-4대-실무-문서-메일-엑셀-리서치.html">05장. 웹 AI 4대 실무: 문서·메일·엑셀·리서치</a></li>
        <li><a href="./guide/06-웹AI-심화-연결-병렬-리서치와-HTML-대시보드.html">06장. 웹 AI 심화: 연결·병렬 &amp; HTML 대시보드</a></li>
      </ul>
    </div>
    <div class="gh-docs-card" data-track-only="track-a">
      <h3>🧪 Track A 실습 · Sheets + 웹 AI (L0 · A1~A5)</h3>
      <ul>
        <li><a href="./guide/L0-API-인증-및-키-발급-가이드.html">🔑 L0. API 인증 및 키 발급 가이드 (필독)</a></li>
        <li><a href="./guide/A1-실습-Sheets웹AI-구글트렌드-RSS.html">A1. [기초] 구글 트렌드 RSS 브리핑</a></li>
        <li><a href="./guide/A2-실습-Sheets웹AI-네이버-검색-API.html">A2. [초중급] 네이버 검색 API 뉴스·블로그 모니터링</a></li>
        <li><a href="./guide/A3-실습-Sheets웹AI-네이버-데이터랩.html">A3. [초중급] 네이버 데이터랩 검색어 트렌드</a></li>
        <li><a href="./guide/A4-실습-Sheets웹AI-구글-서치콘솔.html">A4. [심화] 구글 서치콘솔(GSC) SEO 순위 분석</a></li>
        <li><a href="./guide/A5-실습-Sheets웹AI-네이버-검색광고.html">A5. [심화] 네이버 검색광고 월간 검색량 조회</a></li>
      </ul>
    </div>
    <div class="gh-docs-card" data-track-only="track-b">
      <h3>🖥️ Track B · 로컬 Qoder 본문 (07~11장)</h3>
      <ul>
        <li><a href="./guide/07-Qoder-초기-세팅과-로컬-파일-실무.html">07장. Qoder 초기 세팅과 로컬 파일 실무 첫걸음</a></li>
        <li><a href="./guide/08-Qoder-설정-파일-최적화-AGENTS-RULES-SKILL.html">08장. Qoder 설정 파일: AGENTS · Rules · SKILL</a></li>
        <li><a href="./guide/09-Qoder-스킬-설계-보안감사와-파이프라인.html">09장. 스킬 설계·외부 스킬 보안 감사·파이프라인</a></li>
        <li><a href="./guide/10-Qoder-스킬-Git-팀공유와-사내망-PC-자동화.html">10장. 스킬 Git 팀 공유 &amp; 사내망 PC 자동화</a></li>
        <li><a href="./guide/11-Qoder-로컬-CSV-연동-HTML-대시보드-자동-빌드.html">11장. 로컬 CSV HTML 대시보드 자동 빌드 &amp; 배포</a></li>
      </ul>
    </div>
    <div class="gh-docs-card" data-track-only="track-b">
      <h3>🛠️ Track B 실습 · 로컬 Qoder 스킬 (L0 · B1~B5)</h3>
      <ul>
        <li><a href="./guide/L0-API-인증-및-키-발급-가이드.html">🔑 L0. API 인증 및 키 발급 가이드 (필독)</a></li>
        <li><a href="./guide/B1-실습-Qoder-구글트렌드-RSS.html">B1. [기초] 구글 트렌드 RSS 자동 수집 스킬</a></li>
        <li><a href="./guide/B2-실습-Qoder-네이버-검색-API.html">B2. [초중급] 네이버 검색 API 순위 모니터링 스킬</a></li>
        <li><a href="./guide/B3-실습-Qoder-네이버-데이터랩.html">B3. [초중급] 네이버 데이터랩 트렌드 대시보드 스킬</a></li>
        <li><a href="./guide/B4-실습-Qoder-구글-서치콘솔.html">B4. [심화] 구글 서치콘솔(GSC) SEO 순위 스킬</a></li>
        <li><a href="./guide/B5-실습-Qoder-네이버-검색광고.html">B5. [심화] 네이버 검색광고 키워드 검색량 스킬</a></li>
      </ul>
    </div>
    <div class="gh-docs-card">
      <h3>📦 스타터 키트 &amp; 다운로드</h3>
      <ul>
        <li><a href="https://github.com/Jeongmingz/ai-agent-guidebook/tree/main/templates/labs">📦 API 실습 스타터 · 정답 키트 (templates/labs/)</a></li>
        <li><a href="https://github.com/Jeongmingz/ai-agent-guidebook/tree/main/templates">📂 표준 템플릿 원본 (AGENTS · DESIGN · SKILL)</a></li>
        <li><a href="https://github.com/Jeongmingz/ai-agent-guidebook/tree/main/samples">🧪 비식별 가상 실습 샘플 (samples/)</a></li>
        <li><a href="https://github.com/Jeongmingz/ai-agent-guidebook/wiki">📖 GitHub Wiki 버전 바로가기</a></li>
      </ul>
    </div>
  </div>
</div>
