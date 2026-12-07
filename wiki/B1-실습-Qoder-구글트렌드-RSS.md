<!-- WIKI_ONLY_START -->
<a id="top"></a>

[🏠 Home](Home) › **Track B 실습 (로컬 Qoder)** › `Lab B1. 구글 트렌드 RSS 수집 스킬`

<p>
  <img src="https://img.shields.io/badge/Track%20B-%EB%A1%9C%EC%BB%AC%20Qoder-6D28D9?style=flat-square" alt="Track B">
  <img src="https://img.shields.io/badge/%EB%82%9C%EC%9D%B4%EB%8F%84-%EA%B8%B0%EC%B4%88%20%E2%98%85%E2%98%86%E2%98%86%E2%98%86%E2%98%86-15803D?style=flat-square" alt="기초">
  <img src="https://img.shields.io/badge/%EC%A4%80%EB%B9%84%EB%AC%BC-Qoder%20(%ED%82%A4%20%EB%B6%88%ED%95%84%EC%9A%94)-475569?style=flat-square" alt="키 불필요">
  <img src="https://img.shields.io/badge/%EC%86%8C%EC%9A%94-%EC%95%BD%2015%EB%B6%84-0284C7?style=flat-square" alt="15분">
</p>

---
<!-- WIKI_ONLY_END -->

# Lab B1. [기초] Qoder로 구글 트렌드 급상승 RSS 자동 수집 스킬 만들기

> [!TIP]
> **📦 이 실습 기본 템플릿 다운로드 (압축 풀고 Qoder로 바로 열기)**
> - **다운로드**: [lab-b1-google-trends-rss.zip 내려받기](https://github.com/Jeongmingz/ai-agent-guidebook/raw/main/templates/labs/zips/lab-b1-google-trends-rss.zip)
> - **포함 파일**: `README-시작하기.md`, `.qoder/skills/google-trends-rss-briefing/SKILL.md`(스타터), `reference/`(정답 코드), `.gitignore`, `.env.example`, `input/` · `output/`
> - **초보자 안내 — `.env` 파일이 필요한가요?**: 이 실습은 공개 RSS를 사용하므로 **API 키와 `.env` 파일 없이** 압축을 풀고 Qoder로 열자마자 바로 실행할 수 있습니다. (폴더를 Qoder로 열면 `.qoder/skills/` 경로가 자동 인식됩니다.)

> **실습 정보 한눈에 보기**
> - **난이도**: ★☆☆☆☆ (기초 — API 키 발급·패키지 설치 없이 Python 표준 라이브러리만으로 100% 즉시 실행!)
> - **필수 준비물**: Qoder + Python 3 (전용 작업 폴더 `ai-workspace` · 설치가 아직이라면 [00장 초기 세팅](00-시작-전-PC-초기-세팅-가이드) 참고)
> - **검증 수준**: 참고 정답(`fetch_google_trends.py`)은 실제 `https://trends.google.com/trending/rss?geo=KR` 라이브 호출까지 실행 검증을 완료했습니다.

> 마지막 확인일: 2026-12-07 | 대상: Qoder · Google Trends 공개 RSS · Python 3

> [!WARNING]
> **비공식 공개 피드 안내**: `https://trends.google.com/trending/rss?geo=KR`는 구글 공식 유료 API가 아닌 **공개 RSS 피드**이므로 예고 없이 주소나 XML 구조가 변경될 수 있습니다.

---

## 🎯 오늘의 미션 & 완성 모습
1. `.qoder/skills/google-trends-rss-briefing/SKILL.md`를 내 업종 기준에 맞게 직접 완성합니다.
2. Qoder 채팅창에 **`"오늘 구글 급상승 검색어 정리해줘"`** 한 마디만 치면 실시간 RSS를 수집해 `output/YYYYMMDD_google_trends.md` 브리핑 파일이 자동 생성됩니다.

---

## 🔑 Step 1. 준비물 확인 (0분)
API 키가 필요 없습니다! [L0. 공통 인증 가이드 — 2. 구글 트렌드 RSS](L0-API-인증-및-키-발급-가이드#google-trends-rss)에서 RSS 접속만 10초 확인하고, 작업 폴더에 `templates/labs/.gitignore`를 복사해 두세요.

- [ ] Qoder에서 전용 작업 폴더(`ai-workspace`)를 열었다.
- [ ] `templates/labs/b1-google-trends-rss/SKILL.starter.md`를 `.qoder/skills/google-trends-rss-briefing/SKILL.md`로 복사했다.

---

## 🛠️ Step 2. 스스로 빈칸 채우고 Qoder에게 시켜 만들기

1. `.qoder/skills/google-trends-rss-briefing/SKILL.md`를 열어 **`TODO`** 표시된 4곳(`description`, `우리 팀/업종명`, `관심 키워드`, `상위 개수`)을 내 업무에 맞게 직접 채웁니다.
2. Qoder **Agent 모드**에 아래 프롬프트를 입력해 수집 스크립트까지 직접 생성·실행시켜 보세요:
   ```text
   .qoder/skills/google-trends-rss-briefing/SKILL.md를 읽고,
   추가 pip 설치 없이 Python 3 표준 라이브러리(urllib.request, xml.etree.ElementTree)만 사용하는
   수집 스크립트(.qoder/skills/google-trends-rss-briefing/scripts/fetch_google_trends.py)를 만들어줘.
   실행 전 코드를 먼저 보여주고 내가 승인하면 오늘 날짜 브리핑을 output/에 생성해줘.
   ```
3. 이제 새 채팅을 열어 `"오늘 구글 급상승 검색어 브리핑 만들어줘"`라고 입력해 스킬이 자동 호출되는지 테스트합니다.

<details>
<summary>💡 막혔을 때만 열기 — 참고 정답 비교 & 즉시 실행 명령</summary>

- XML 네임스페이스(`ht:approx_traffic`, `ht:news_item`) 파싱에서 막히면 저장소의 참고 정답과 비교해 보세요:
  - `templates/labs/b1-google-trends-rss/reference/SKILL.md`
  - `templates/labs/b1-google-trends-rss/reference/fetch_google_trends.py`
- 터미널에서 바로 라이브 테스트:
  ```bash
  python3 templates/labs/b1-google-trends-rss/reference/fetch_google_trends.py --geo KR --limit 10
  ```

</details>

---

## 🚀 Step 3. 실행 검증 & 오류 자가 해결표

- [ ] `output/YYYYMMDD_google_trends.md` 파일이 생성되고 표(순위·키워드·추정 검색량·뉴스 링크)가 깨지지 않았다.
- [ ] 새 채팅에서 자연어 요청으로 스킬이 정상 트리거되었다.

| 오류 증상 | 원인 | 자가 해결 방법 |
| :--- | :--- | :--- |
| `URLError` / `SSL: CERTIFICATE_VERIFY_FAILED` / `Timeout` | 사내 방화벽·프록시·SSL 인증서 간섭 | 사내 IT팀에 `trends.google.com` 허용 여부 및 사내 프록시 환경변수(`HTTPS_PROXY`) 확인 ([10장 사내망 가이드](10-Qoder-스킬-Git-팀공유와-사내망-PC-자동화)) |
| 추정 검색량이 빈칸(`-`)으로 나옴 | `ht` 네임스페이스(`https://trends.google.com/trending/rss`) 누락 | `ET.fromstring()` 조회 시 `namespaces={"ht": "https://trends.google.com/trending/rss"}` 지정 확인 |
| 스킬이 자동 호출되지 않음 | `SKILL.md` 상단 `description`이 추상적임 | `description`에 실제 발화 예시(`"구글 급상승 검색어"`, `"구글 트렌드"`)를 명시하거나 `/google-trends-rss-briefing`으로 직접 호출 |

---

## 🏆 Step 4. 나만의 업무로 응용 미션 (Challenge)
1. **매일 아침 자동 실행**: [10장 'PC 켜두기' 스케줄러](10-Qoder-스킬-Git-팀공유와-사내망-PC-자동화)를 적용해 매일 오전 8시 30분 자동으로 오늘의 브리핑 파일이 쌓이게 연결해 보세요.
2. **관심 키워드 강조 필터**: 스크립트에 `--watch "AI,삼성,쿠팡"` 옵션을 추가해 관심 키워드가 급상승에 뜨면 맨 위 경고 배너로 띄우게 확장해 보세요.

### 🔗 관련 문서
- **같은 API를 Sheets + 웹 AI로 실습하기**: [Lab A1. 구글 트렌드 RSS (Track A)](A1-실습-Sheets웹AI-구글트렌드-RSS)
- **함께 보면 좋은 가이드**: [08장. SKILL.md 구조](08-Qoder-설정-파일-최적화-AGENTS-RULES-SKILL) · [09장. 스킬 설계·보안 감사](09-Qoder-스킬-설계-보안감사와-파이프라인) · [02장. 보안 수칙](02-안전한-AI-활용과-보안-수칙)

<!-- WIKI_ONLY_START -->
---

| ◀ 이전 장 | 🏠 목차 | 다음 장 ▶ |
| :--- | :---: | ---: |
| [← Lab A5. 네이버 검색광고 키워드 (심화)](A5-실습-Sheets웹AI-네이버-검색광고) | [홈으로](Home) | [Lab B2. 네이버 검색 API (로컬 Qoder) →](B2-실습-Qoder-네이버-검색-API) |
<!-- WIKI_ONLY_END -->
