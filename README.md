# 사내 비개발 직군을 위한 AI 에이전트 실무 가이드북

기획·영업·CS·운영 등 비개발 실무자를 위한 **ChatGPT · Gemini · Claude · Qoder** 통합 레퍼런스 가이드북 저장소입니다.  
`wiki/`를 단일 원본으로 관리하며, `main` 푸시 한 번으로 **GitHub Docs 스타일 웹 사이트(GitHub Pages)**, **GitHub Wiki**, **통합 PDF(49p)** 3가지가 동시에 자동 빌드·배포됩니다.

- **🌐 웹 문서 사이트 (GitHub Docs 스타일)**: https://jeongmingz.github.io/ai-agent-guidebook/
- **📥 최신 통합 PDF**: [AI-에이전트-실무-가이드북.pdf](dist/AI-에이전트-실무-가이드북.pdf)
- **📖 GitHub Wiki**: https://github.com/Jeongmingz/ai-agent-guidebook/wiki

---

## 디렉터리 구조

- `wiki/`: GitHub Wiki에 그대로 배포 가능한 2부 구성(입문편 1~6장, 심화편 7~11장) 마크다운 페이지
- `templates/`: 실제 도구 표준(`AGENTS.md`, `DESIGN.md`, `sample-skill/SKILL.md`, 직무별 프롬프트) 원본 파일
- `samples/`: 개인정보·사내 실데이터 유출 없이 바로 실습할 수 있는 가상 샘플 3종
- `build/`: 통합 PDF 빌드 스크립트(`build_pdf.py`), 인쇄 스타일(`pdf-style.css`), 전수 자동 검증기(`verify.py`)
- `dist/`: 최종 빌드된 배포용 PDF (`AI-에이전트-실무-가이드북.pdf`)
- `.github/workflows/build-pdf.yml`: 위키 수정 시 PDF 자동 재빌드(+ 선택적 Wiki 자동 동기화) GitHub Actions

---

## 로컬에서 PDF 빌드 및 검증하기 (macOS 기준)

필수 도구: `python3`, `pandoc`, `Google Chrome` (또는 Chromium)

```bash
# 1. 통합 PDF 빌드 (dist/AI-에이전트-실무-가이드북.pdf 생성)
python3 build/build_pdf.py

# 2. 링크·템플릿 동기화·YAML frontmatter·확인일·PDF 무결성 전수 검증
python3 build/verify.py
```

---

## GitHub Wiki에 배포하기

1. GitHub 저장소 상단 **Wiki** 탭에서 첫 페이지를 1회 생성해 Wiki 저장소(`*.wiki.git`)를 초기화합니다.
2. 아래 명령으로 `wiki/` 폴더의 모든 마크다운을 Wiki 저장소에 푸시합니다:
   ```bash
   git clone https://github.com/<ORG>/<REPO>.wiki.git /tmp/guidebook-wiki
   cp -f wiki/*.md /tmp/guidebook-wiki/
   cd /tmp/guidebook-wiki
   git add .
   git commit -m "docs: publish AI agent guidebook wiki"
   git push
   ```
3. (선택) 메인 저장소의 `wiki/`를 수정할 때마다 GitHub Wiki까지 자동 동기화하려면 저장소 **Settings → Secrets and variables → Actions → Variables**에 `SYNC_TO_GITHUB_WIKI = true`를 추가하세요.

---

## 수시 업데이트 운영 규칙

- AI 도구 메뉴나 기능이 바뀌면 해당 섹션만 수정하고 상단의 **`마지막 확인일: YYYY-MM-DD`**를 함께 갱신합니다.
- `main` 브랜치의 `wiki/`를 수정하거나 GitHub Wiki 웹에서 직접 편집(`gollum`)하면 `.github/workflows/build-pdf.yml`이 자동으로 최신 PDF를 다시 빌드합니다.
