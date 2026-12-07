#!/usr/bin/env python3
"""A1~A5 / B1~B5 실전 API 실습용 기본 템플릿 ZIP 10종 자동 생성 스크립트."""

from pathlib import Path
import zipfile

ROOT = Path(__file__).resolve().parent.parent
LABS_DIR = ROOT / "templates" / "labs"
ZIPS_DIR = LABS_DIR / "zips"

GITIGNORE_TEXT = (LABS_DIR / ".gitignore").read_text(encoding="utf-8")

# 고정 타임스탬프(재현성 있는 deterministic zip 생성)
FIXED_DT = (2026, 12, 7, 12, 0, 0)


def write_zip(zip_path: Path, root_folder: str, files: dict[str, str]) -> None:
    zip_path.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for rel_path, content in sorted(files.items()):
            info = zipfile.ZipInfo(f"{root_folder}/{rel_path}", date_time=FIXED_DT)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            zf.writestr(info, content.encode("utf-8"))


TRACK_A_SPECS = [
    {
        "zip_name": "lab-a1-google-trends-rss.zip",
        "folder": "lab-a1-google-trends-rss",
        "title": "Lab A1. [기초] Google Sheets + 웹 AI 구글 트렌드 급상승 RSS 브리핑",
        "gs_file": "a1-google-trends-rss.starter.gs",
        "func_name": "fetchGoogleTrendsKR",
        "needs_key": False,
        "props_info": "이 실습은 공개 RSS 피드를 사용하므로 API 키나 스크립트 속성 설정이 필요 없습니다.",
        "prompt": """아래는 오늘 구글 트렌드 한국 급상승 검색어 표입니다.
우리 팀(마케팅/기획) 관점에서 주목할 키워드 TOP 5를 골라
[키워드 | 추정 검색량 | 핵심 배경(1줄) | 우리 팀 액션 아이디어] 표와
팀 메신저 공유용 5줄 요약을 작성해줘.
제공된 표에 없는 사실은 추측하지 말고 [확인 필요]로 표시해줘.

--- (여기에 구글 시트 결과를 붙여넣으세요) ---
""",
    },
    {
        "zip_name": "lab-a2-naver-search-api.zip",
        "folder": "lab-a2-naver-search-api",
        "title": "Lab A2. [초중급] Google Sheets + 웹 AI 네이버 검색 API 모니터링",
        "gs_file": "a2-naver-search.starter.gs",
        "func_name": "fetchNaverSearchRank",
        "needs_key": True,
        "props_list": [
            ("NCP_API_KEY_ID", "NAVER API HUB 앱의 Client ID (X-NCP-APIGW-API-KEY-ID)"),
            ("NCP_API_KEY", "NAVER API HUB 앱의 Client Secret (X-NCP-APIGW-API-KEY)"),
            ("NAVER_SEARCH_BASE_URL", "(선택) 기본값: https://naverapihub.apigw.ntruss.com/search/v1"),
        ],
        "prompt": """아래는 네이버 검색 API(뉴스/블로그/웹문서)로 수집한 상위 검색 결과 표입니다.
1) 우리 브랜드가 노출된 순위와 핵심 제목을 요약해줘.
2) 경쟁사·언론의 주요 논조를 긍정/중립/부정으로 분류해줘.
3) 오늘 실무팀이 대응하거나 참고할 포인트 3가지를 제안해줘.
표에 없는 내용은 추측하지 말고 [확인 필요]로 표시해줘.

--- (여기에 구글 시트 결과를 붙여넣으세요) ---
""",
    },
    {
        "zip_name": "lab-a3-naver-datalab.zip",
        "folder": "lab-a3-naver-datalab",
        "title": "Lab A3. [초중급] Google Sheets + 웹 AI 네이버 데이터랩 검색어 트렌드",
        "gs_file": "a3-naver-datalab.starter.gs",
        "func_name": "fetchNaverDataLabTrend",
        "needs_key": True,
        "props_list": [
            ("NCP_API_KEY_ID", "NAVER API HUB 앱의 Client ID (Data Lab 체크 필수)"),
            ("NCP_API_KEY", "NAVER API HUB 앱의 Client Secret"),
            ("NAVER_DATALAB_URL", "(선택) 기본값: https://naverapihub.apigw.ntruss.com/search-trend/v1/search"),
        ],
        "prompt": """아래는 네이버 데이터랩 검색어 트렌드(상대 지수 0~100) 월별 표입니다.
주의: 이 수치는 절대 검색량이 아니라 기간 내 최고점을 100으로 둔 상대 지수입니다.
1) 각 키워드 그룹의 최근 6개월 추세(상승/유지/하락)를 비교 표로 정리해줘.
2) 피크 시점과 급등·급락 구간을 짚어주고 계절성·캠페인 가설 3가지를 제안해줘.
3) 임원 보고용 3줄 핵심 요약을 작성해줘.

--- (여기에 구글 시트 결과를 붙여넣으세요) ---
""",
    },
    {
        "zip_name": "lab-a4-google-search-console.zip",
        "folder": "lab-a4-google-search-console",
        "title": "Lab A4. [심화] Google Sheets + 웹 AI 구글 서치콘솔(GSC) SEO 순위 분석",
        "gs_file": "a4-gsc-seo-analysis.starter.gs",
        "func_name": "fetchGscSeoQueries",
        "needs_key": True,
        "props_list": [
            ("GSC_SITE_URL", "Search Console 속성 주소 (예: sc-domain:example.com 또는 https://example.com/)"),
        ],
        "extra_note": "Apps Script에서 OAuth 자동 연결이 어렵다면, Search Console 웹 화면의 [내보내기 -> Google Sheets]로 표를 먼저 만든 뒤 아래 프롬프트만 웹 AI에 붙여넣어 실습해도 동일하게 완주할 수 있습니다.",
        "prompt": """아래는 Google Search Console(최근 28일) 검색어별 [노출수 | 클릭수 | CTR | 평균 순위] 데이터입니다.
1) 평균 순위 4~15위이면서 노출수가 높은 '조금만 개선하면 1페이지 상단 진입 가능한 키워드' TOP 10을 골라줘.
2) 노출수는 높은데 CTR(클릭률)이 낮은 키워드 5개를 뽑고, 클릭률을 높일 제목(Title)·설명(Meta Description) 개선안을 제안해줘.
3) 즉시 실행할 SEO 개선 액션 3가지를 우선순위 순으로 정리해줘.

--- (여기에 Search Console 표 또는 시트 결과를 붙여넣으세요) ---
""",
    },
    {
        "zip_name": "lab-a5-naver-searchad.zip",
        "folder": "lab-a5-naver-searchad",
        "title": "Lab A5. [심화] Google Sheets + 웹 AI 네이버 검색광고 월간 검색량 조회",
        "gs_file": "a5-naver-searchad.starter.gs",
        "func_name": "fetchNaverSearchAdVolume",
        "needs_key": True,
        "props_list": [
            ("NAVER_SEARCHAD_CUSTOMER_ID", "광고주센터 화면의 광고계정 번호 (숫자)"),
            ("NAVER_SEARCHAD_API_KEY", "SA API 사용 관리에서 발급받은 액세스라이선스"),
            ("NAVER_SEARCHAD_SECRET_KEY", "SA API 사용 관리에서 발급받은 비밀키 (절대 외부 공유 금지)"),
        ],
        "prompt": """아래는 네이버 검색광고 API로 조회한 연관 키워드별 [월간 PC 검색량 | 월간 모바일 검색량 | 경쟁 정도] 표입니다.
1) 검색량이 충분하면서 경쟁 정도가 '낮음' 또는 '중간'인 가성비 키워드 TOP 10을 추려줘.
2) PC 비중이 높은 키워드와 모바일 비중이 높은 키워드를 나눠 콘텐츠/광고 포맷을 추천해줘.
3) '< 10'으로 표기된 소량 키워드는 별도로 묶어 롱테일 아이디어만 3줄로 정리해줘.

--- (여기에 구글 시트 결과를 붙여넣으세요) ---
""",
    },
]

TRACK_B_SPECS = [
    {
        "zip_name": "lab-b1-google-trends-rss.zip",
        "folder": "lab-b1-google-trends-rss",
        "title": "Lab B1. [기초] Qoder 구글 트렌드 급상승 RSS 자동 수집 스킬",
        "src_dir": "b1-google-trends-rss",
        "skill_name": "google-trends-rss-briefing",
        "script_name": "fetch_google_trends.py",
        "needs_key": False,
        "env_example": """# ==============================================================================
# Lab B1. 구글 트렌드 RSS 실습 환경변수 안내
# ==============================================================================
# 이 실습은 공개 RSS(https://trends.google.com/trending/rss?geo=KR)를 사용하므로
# 별도의 API 키가 필요하지 않습니다! .env 파일을 만들지 않아도 바로 실행됩니다.
DEFAULT_GEO=KR
""",
        "quick_cmd": "python3 reference/fetch_google_trends.py --geo KR --limit 10",
    },
    {
        "zip_name": "lab-b2-naver-search-rank.zip",
        "folder": "lab-b2-naver-search-rank",
        "title": "Lab B2. [초중급] Qoder 네이버 검색 API 노출 순위 모니터링 스킬",
        "src_dir": "b2-naver-search-rank",
        "skill_name": "naver-search-rank",
        "script_name": "fetch_naver_search.py",
        "needs_key": True,
        "env_example": """# ==============================================================================
# Lab B2. 네이버 검색 API 환경변수 템플릿 (.env.example)
# ==============================================================================
# [초보자 사용법]
# 1) 이 파일을 복사해서 같은 폴더에 '.env' 라는 이름으로 저장하세요.
#    (Qoder 채팅창에 ".env.example 복사해서 .env 파일 만들어줘"라고 해도 됩니다!)
# 2) 아래 'your_...' 자리에 NCP NAVER API HUB에서 발급받은 실제 키를 붙여넣으세요.
# 3) '.env'는 .gitignore로 자동 차단되어 Git에 올라가지 않으니 안심하세요.
# ==============================================================================

NCP_API_KEY_ID=your_ncp_api_key_id_here
NCP_API_KEY=your_ncp_api_key_secret_here

# (선택) 기본 검색 API 주소 (뉴스: news / 블로그: blog / 웹문서: webkr)
# 참고: 네이버 쇼핑 검색 API는 2026-07-31 종료되어 제외되었습니다.
NAVER_SEARCH_BASE_URL=https://naverapihub.apigw.ntruss.com/search/v1
""",
        "quick_cmd": 'python3 reference/fetch_naver_search.py --mock --keyword "AI 에이전트" --category news',
        "live_cmd": 'python3 reference/fetch_naver_search.py --keyword "AI 에이전트" --category news',
    },
    {
        "zip_name": "lab-b3-naver-datalab-trend.zip",
        "folder": "lab-b3-naver-datalab-trend",
        "title": "Lab B3. [초중급] Qoder 네이버 데이터랩 트렌드 대시보드 스킬",
        "src_dir": "b3-naver-datalab-trend",
        "skill_name": "naver-datalab-trend",
        "script_name": "fetch_naver_datalab.py",
        "needs_key": True,
        "env_example": """# ==============================================================================
# Lab B3. 네이버 데이터랩(Data Lab) 환경변수 템플릿 (.env.example)
# ==============================================================================
# [초보자 사용법]
# 1) 이 파일을 복사해서 같은 폴더에 '.env' 라는 이름으로 저장하세요.
# 2) NCP NAVER API HUB에서 'Data Lab'을 체크해 발급받은 키를 입력하세요.
#    (Lab B2와 같은 NCP Application에 Data Lab을 추가했다면 키가 동일합니다!)
# ==============================================================================

NCP_API_KEY_ID=your_ncp_api_key_id_here
NCP_API_KEY=your_ncp_api_key_secret_here

# (선택) 기본 Data Lab 검색어 트렌드 주소
NAVER_DATALAB_URL=https://naverapihub.apigw.ntruss.com/search-trend/v1/search
""",
        "quick_cmd": "python3 reference/fetch_naver_datalab.py --mock",
        "live_cmd": "python3 reference/fetch_naver_datalab.py",
    },
    {
        "zip_name": "lab-b4-google-search-console.zip",
        "folder": "lab-b4-google-search-console",
        "title": "Lab B4. [심화] Qoder 구글 서치콘솔(GSC) SEO 순위 분석 스킬",
        "src_dir": "b4-google-search-console",
        "skill_name": "google-search-console-seo",
        "script_name": "fetch_gsc_rank.py",
        "needs_key": True,
        "has_credentials_dir": True,
        "env_example": """# ==============================================================================
# Lab B4. Google Search Console API 환경변수 템플릿 (.env.example)
# ==============================================================================
# [초보자 사용법]
# 1) 이 파일을 복사해서 같은 폴더에 '.env' 라는 이름으로 저장하세요.
# 2) Google Cloud에서 받은 서비스 계정 JSON 파일을 'credentials/gsc-service-account.json'으로 넣으세요.
# 3) GSC_SITE_URL에 본인이 소유권을 가진 도메인 속성을 입력하세요.
#    (credentials/ 폴더와 .env는 .gitignore로 자동 차단됩니다!)
# ==============================================================================

GSC_SERVICE_ACCOUNT_JSON=credentials/gsc-service-account.json
GSC_SITE_URL=sc-domain:example.com
""",
        "quick_cmd": "python3 reference/fetch_gsc_rank.py --mock",
        "live_cmd": "python3 reference/fetch_gsc_rank.py --days 28",
    },
    {
        "zip_name": "lab-b5-naver-searchad-keyword.zip",
        "folder": "lab-b5-naver-searchad-keyword",
        "title": "Lab B5. [심화] Qoder 네이버 검색광고 월간 검색량 스킬",
        "src_dir": "b5-naver-searchad-keyword",
        "skill_name": "naver-searchad-keyword",
        "script_name": "fetch_naver_searchad.py",
        "needs_key": True,
        "env_example": """# ==============================================================================
# Lab B5. 네이버 검색광고 API 환경변수 템플릿 (.env.example)
# ==============================================================================
# [초보자 사용법]
# 1) 이 파일을 복사해서 같은 폴더에 '.env' 라는 이름으로 저장하세요.
# 2) 네이버 광고주센터 -> 검색광고 -> 도구 -> SA API 사용 관리 화면에서
#    발급받은 키 2개(액세스라이선스, 비밀키)와 화면의 광고계정 번호(CUSTOMER_ID)를 입력하세요.
# 3) SECRET_KEY는 절대 타인이나 Git에 공유하지 마세요!
# ==============================================================================

NAVER_SEARCHAD_CUSTOMER_ID=1234567
NAVER_SEARCHAD_API_KEY=your_access_license_here
NAVER_SEARCHAD_SECRET_KEY=your_secret_key_here
""",
        "quick_cmd": "python3 reference/fetch_naver_searchad.py --mock --self-test",
        "live_cmd": 'python3 reference/fetch_naver_searchad.py --keywords "업무자동화,AI에이전트"',
    },
]


def build_track_a_readme(spec: dict) -> str:
    if spec["needs_key"]:
        props_lines = "\n".join(
            f"- `{k}` : {desc}" for k, desc in spec["props_list"]
        )
        key_section = f"""## 🔑 API 키는 어디에 넣나요? (구글 시트판 `.env` = 스크립트 속성)

개발자들이 쓰는 `.env` 파일은 **"비밀번호·API 키만 따로 보관하는 비밀 메모장"**입니다.
Google Sheets(Track A)에서는 PC에 `.env` 파일을 만들지 않고, Apps Script 안에 내장된 **스크립트 속성**을 비밀번호 보관함으로 사용합니다.

1. Apps Script 왼쪽 메뉴에서 **⚙️ 프로젝트 설정** 클릭
2. 맨 아래 **스크립트 속성 → 스크립트 속성 추가** 클릭
3. 아래 이름과 발급받은 키 값을 그대로 입력 후 **저장**:
{props_lines}

> ⚠️ **절대 금지**: API 키를 `.gs` 코드나 구글 시트 셀에 직접 적지 마세요! 시트를 동료에게 공유할 때 키가 그대로 노출됩니다.
"""
        if spec.get("extra_note"):
            key_section += f"\n> 💡 **참고**: {spec['extra_note']}\n"
    else:
        key_section = f"""## 🔑 API 키가 필요한가요?

{spec['props_info']}
"""

    return f"""# {spec['title']} — 실습 기본 템플릿

이 폴더는 가이드북 본문을 보며 바로 따라 할 수 있도록 미리 묶어둔 **Track A (Google Sheets + 웹 AI) 스타터 키트**입니다.

## 📁 들어있는 파일
- `{spec['gs_file']}` : Google Apps Script 편집기에 그대로 붙여넣는 스타터 코드
- `prompt-웹AI-분석용.txt` : 수집된 시트 표를 ChatGPT · Gemini · Claude에 붙여넣고 바로 쓰는 분석 프롬프트

{key_section}
## 🚀 3분 시작 순서
1. 새 **Google Sheets**를 열고 상단 메뉴 `확장 프로그램 → Apps Script`를 클릭합니다.
2. `{spec['gs_file']}` 파일을 메모장(또는 텍스트 편집기)으로 열어 **전체 복사 → Apps Script 편집기에 붙여넣기 → 저장(`Cmd/Ctrl + S`)** 합니다.
3. (키가 필요한 실습이라면) 위 안내대로 **⚙️ 프로젝트 설정 → 스크립트 속성**에 키를 등록합니다.
4. 상단 함수 드롭다운에서 **`{spec['func_name']}`** 을 선택하고 **실행**을 누릅니다. (최초 1회 구글 권한 승인 필요)
5. 시트에 채워진 표를 복사해 `prompt-웹AI-분석용.txt`와 함께 웹 AI에 붙여넣어 브리핑을 완성합니다!

---
- 온라인 가이드북: https://jeongmingz.github.io/ai-agent-guidebook/
- L0 인증·키 발급 가이드: https://jeongmingz.github.io/ai-agent-guidebook/guide/L0-API-인증-및-키-발급-가이드.html
"""


def build_track_b_readme(spec: dict) -> str:
    if spec["needs_key"]:
        env_section = f"""## 💡 `.env` 파일이 뭔가요? (처음 보셔도 1분이면 끝!)

**`.env`(닷이엔브이)**는 **"내 PC에만 보관하는 API 비밀번호·인증키 메모장"** 파일입니다.
코드 안에 내 비밀번호를 직접 적지 않고 `.env`에 따로 넣어두면, 코드를 팀원과 공유하거나 Git에 올려도 내 키가 새어나가지 않습니다.

### ❓ 압축을 풀었는데 `.env.example`이 안 보이나요?
파일 이름이 **점(`.`)으로 시작하면** macOS와 Windows가 기본적으로 숨겨서 보여줍니다.
- **가장 쉬운 방법 (추천)**: 이 폴더를 **Qoder에서 바로 열면** 좌측 파일 목록에 `.env.example`과 `.qoder/` 폴더가 숨김 없이 그대로 보입니다!
- **macOS Finder에서 보기**: 폴더 창에서 `Cmd + Shift + .`(마침표) 누르기
- **Windows 탐색기에서 보기**: 상단 메뉴 `보기 → 표시 → 숨긴 항목` 체크

### ✅ `.env` 파일 10초 만에 만들기
1. Qoder로 이 폴더(`{spec['folder']}`)를 엽니다.
2. Qoder 채팅창에 아래처럼 입력하거나, 직접 `.env.example`을 복사해 이름에서 `.example`만 지워 **`.env`**로 만듭니다:
   > `".env.example 파일을 복사해서 .env 파일을 만들어줘"`
3. 생성된 `.env` 파일을 열어 `your_...` 부분을 본인이 발급받은 키로 바꾼 뒤 저장(`Cmd/Ctrl + S`)합니다.
4. 이 폴더에는 이미 `.gitignore`가 들어있어 `.env`는 실수로 Git에 올라가지 않습니다.
"""
        run_section = f"""## 🚀 시작 순서 (키 없이 `--mock` 먼저 테스트!)

### 1단계: 키 없이 가상 데이터(`--mock`)로 먼저 실행해 보기
API 키를 아직 발급받지 않았더라도, 터미널(또는 Qoder 채팅창)에서 아래 명령을 실행하면 10초 만에 정상 동작을 확인할 수 있습니다:
```bash
{spec['quick_cmd']}
```

### 2단계: 내 업종에 맞게 `SKILL.md` 빈칸 채우기
Qoder 좌측 파일 목록에서 **`.qoder/skills/{spec['skill_name']}/SKILL.md`**를 열어 `[___]` 빈칸을 내 업무 기준으로 채워보세요. (막히면 `reference/SKILL.md` 정답을 참고하세요!)

### 3단계: `.env`에 본인 키 입력 후 실제 호출 실행
```bash
{spec['live_cmd']}
```
"""
    else:
        env_section = """## 💡 `.env` 파일이 필요한가요?

이 실습(Lab B1)은 **API 키가 전혀 필요 없는** 공개 RSS 실습입니다!
따라서 `.env` 파일을 따로 만들지 않아도 압축을 풀고 Qoder로 열자마자 바로 실행할 수 있습니다.
*(참고: 다음 실습인 B2~B5부터는 API 키를 안전하게 보관하는 비밀 메모장 파일인 `.env`를 사용합니다.)*
"""
        run_section = f"""## 🚀 3분 시작 순서

### 1단계: Qoder로 이 폴더 열기
압축을 푼 `{spec['folder']}` 폴더를 Qoder에서 바로 엽니다.
*(좌측 파일 목록에 `.qoder/skills/{spec['skill_name']}/SKILL.md`가 이미 올바른 경로에 준비되어 있습니다!)*

### 2단계: 실시간 RSS 수집 바로 실행해 보기
터미널(또는 Qoder 채팅창)에서 아래 명령을 실행하면 지금 이 순간 한국 구글 급상승 검색어가 바로 출력됩니다:
```bash
{spec['quick_cmd']}
```

### 3단계: 내 업종에 맞게 `SKILL.md` 빈칸 채우기
`.qoder/skills/{spec['skill_name']}/SKILL.md`를 열어 `[___]` 빈칸을 내 업무 기준으로 채운 뒤, Qoder 채팅창에 `"오늘 구글 급상승 검색어 정리해줘"`라고 입력해 보세요!
"""

    cred_line = (
        "- `credentials/` : Google Cloud에서 받은 서비스 계정 JSON 키 보관 폴더 (Git 자동 차단)\n"
        if spec.get("has_credentials_dir")
        else ""
    )

    return f"""# {spec['title']} — 실습 기본 템플릿

이 폴더는 압축을 풀고 **Qoder에서 바로 열어** 실습할 수 있도록 모든 기본 파일과 폴더 구조를 미리 세팅해 둔 스타터 키트입니다.

## 📁 들어있는 파일
- `.qoder/skills/{spec['skill_name']}/SKILL.md` : 내가 직접 빈칸을 채워 완성할 스타터 스킬 파일 (Qoder 자동 인식 경로!)
- `reference/SKILL.md` & `reference/{spec['script_name']}` : 막힐 때 참고·실행해 볼 수 있는 정답 키트
- `.env.example` : 이 실습에 필요한 API 키 설정 템플릿
- `.gitignore` : `.env`와 인증 키 파일이 Git에 올라가지 않도록 자동 차단하는 안전장치
{cred_line}- `input/` · `output/` : 입력 데이터 및 결과 리포트 저장 폴더

{env_section}
{run_section}
---
- 온라인 가이드북: https://jeongmingz.github.io/ai-agent-guidebook/
- L0 인증·키 발급 가이드: https://jeongmingz.github.io/ai-agent-guidebook/guide/L0-API-인증-및-키-발급-가이드.html
"""


def main() -> None:
    ZIPS_DIR.mkdir(parents=True, exist_ok=True)
    generated = []

    # Track A zips
    for spec in TRACK_A_SPECS:
        gs_src = LABS_DIR / "track-a-sheets-web" / spec["gs_file"]
        files = {
            "README-시작하기.md": build_track_a_readme(spec),
            spec["gs_file"]: gs_src.read_text(encoding="utf-8"),
            "prompt-웹AI-분석용.txt": spec["prompt"],
        }
        out_zip = ZIPS_DIR / spec["zip_name"]
        write_zip(out_zip, spec["folder"], files)
        generated.append(out_zip)

    # Track B zips
    for spec in TRACK_B_SPECS:
        src = LABS_DIR / spec["src_dir"]
        starter_md = (src / "SKILL.starter.md").read_text(encoding="utf-8")
        ref_skill = (src / "reference" / "SKILL.md").read_text(encoding="utf-8")
        ref_script = (src / "reference" / spec["script_name"]).read_text(encoding="utf-8")

        files = {
            "README-시작하기.md": build_track_b_readme(spec),
            ".gitignore": GITIGNORE_TEXT,
            ".env.example": spec["env_example"],
            f".qoder/skills/{spec['skill_name']}/SKILL.md": starter_md,
            "reference/SKILL.md": ref_skill,
            f"reference/{spec['script_name']}": ref_script,
            "input/.gitkeep": "",
            "output/.gitkeep": "",
        }
        if spec.get("has_credentials_dir"):
            files["credentials/README.txt"] = (
                "Google Cloud 콘솔에서 발급받은 서비스 계정 JSON 파일을 이 폴더에\n"
                "'gsc-service-account.json' 이름으로 저장하세요.\n"
                "이 폴더는 .gitignore에 의해 Git 커밋이 자동 차단됩니다.\n"
            )

        out_zip = ZIPS_DIR / spec["zip_name"]
        write_zip(out_zip, spec["folder"], files)
        generated.append(out_zip)

    print(f"[DONE] 실습 기본 템플릿 ZIP {len(generated)}종 생성 완료 -> {ZIPS_DIR}")
    for z in generated:
        size_kb = z.stat().st_size / 1024
        with zipfile.ZipFile(z) as zf:
            count = len(zf.namelist())
        print(f"  - {z.name:42s} ({size_kb:5.1f} KB, {count} files)")


if __name__ == "__main__":
    main()
