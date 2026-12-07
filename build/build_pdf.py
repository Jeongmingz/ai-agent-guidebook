#!/usr/bin/env python3
"""
사내 비개발 직군을 위한 AI 에이전트 실무 가이드북 — 통합 PDF 자동 빌드 스크립트

파이프라인:
1. wiki/Home.md + Part 1(01~06) + Part 2(07~11) 순서대로 병합
2. GitHub Wiki 내부 링크([텍스트](슬러그)) -> PDF 내부 앵커(#page-슬러그) 변환
3. GitHub Alert(> [!NOTE|TIP|IMPORTANT|WARNING|CAUTION]) -> Pandoc fenced div 콜아웃 변환
4. Mermaid 코드블록(```mermaid) -> <div class="mermaid"> 변환 (Mermaid.js SVG 렌더링)
5. Pandoc -> 독립 HTML 생성 (--toc --toc-depth=2)
6. Headless Chrome / Chromium -> dist/AI-에이전트-실무-가이드북.pdf 인쇄
"""

from __future__ import annotations

import datetime
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
WIKI_DIR = ROOT_DIR / "wiki"
BUILD_DIR = ROOT_DIR / "build"
DIST_DIR = ROOT_DIR / "dist"
OUTPUT_PDF = DIST_DIR / "AI-에이전트-실무-가이드북.pdf"
MERGED_MD = BUILD_DIR / ".merged_guidebook.md"
RENDERED_HTML = BUILD_DIR / ".guidebook.html"
CSS_FILE = BUILD_DIR / "pdf-style.css"
LOCAL_MERMAID_JS = BUILD_DIR / "vendor" / "mermaid.min.js"

CHAPTER_GROUPS = [
    ("intro", ["Home.md"]),
    (
        "common",
        [
            "00-시작-전-PC-초기-세팅-가이드.md",
            "01-트랙-선택-웹AI-vs-로컬Qoder.md",
            "02-안전한-AI-활용과-보안-수칙.md",
        ],
    ),
    (
        "trackA",
        [
            "03-웹AI-초기-세팅과-플랜-보안.md",
            "04-웹AI-맞춤화-지침-Projects-Gems-GPTs.md",
            "05-웹AI-4대-실무-문서-메일-엑셀-리서치.md",
            "06-웹AI-심화-연결-병렬-리서치와-HTML-대시보드.md",
        ],
    ),
    (
        "trackB",
        [
            "07-Qoder-초기-세팅과-로컬-파일-실무.md",
            "08-Qoder-설정-파일-최적화-AGENTS-RULES-SKILL.md",
            "09-Qoder-스킬-설계-보안감사와-파이프라인.md",
            "10-Qoder-스킬-Git-팀공유와-사내망-PC-자동화.md",
            "11-Qoder-로컬-CSV-연동-HTML-대시보드-자동-빌드.md",
        ],
    ),
    (
        "labsCommon",
        [
            "L0-API-인증-및-키-발급-가이드.md",
        ],
    ),
    (
        "labsA",
        [
            "A1-실습-Sheets웹AI-구글트렌드-RSS.md",
            "A2-실습-Sheets웹AI-네이버-검색-API.md",
            "A3-실습-Sheets웹AI-네이버-데이터랩.md",
            "A4-실습-Sheets웹AI-구글-서치콘솔.md",
            "A5-실습-Sheets웹AI-네이버-검색광고.md",
        ],
    ),
    (
        "labsB",
        [
            "B1-실습-Qoder-구글트렌드-RSS.md",
            "B2-실습-Qoder-네이버-검색-API.md",
            "B3-실습-Qoder-네이버-데이터랩.md",
            "B4-실습-Qoder-구글-서치콘솔.md",
            "B5-실습-Qoder-네이버-검색광고.md",
        ],
    ),
    (
        "appendix",
        [
            "12-트랙별-복붙-템플릿과-프롬프트-모음.md",
            "13-공식-링크-및-참고-자료-모음.md",
        ],
    ),
]

ALERT_META = {
    "NOTE": ("callout-note", "참고 (NOTE)"),
    "TIP": ("callout-tip", "실무 팁 (TIP)"),
    "IMPORTANT": ("callout-important", "중요 (IMPORTANT)"),
    "WARNING": ("callout-warning", "주의 (WARNING)"),
    "CAUTION": ("callout-caution", "경고 (CAUTION)"),
}


def slug_to_anchor(slug: str) -> str:
    clean = slug.removesuffix(".md")
    return f"page-{clean}"


def strip_wiki_only(text: str) -> str:
    """GitHub Wiki 웹 전용 UI 블록(<!-- WIKI_ONLY_START --> ... <!-- WIKI_ONLY_END -->) 제거."""
    return re.sub(
        r"<!--\s*WIKI_ONLY_START\s*-->.*?<!--\s*WIKI_ONLY_END\s*-->\s*",
        "",
        text,
        flags=re.DOTALL,
    )


def convert_github_alerts(text: str) -> str:
    """GitHub Alert 인용구(> [!TYPE])를 Pandoc fenced div 콜아웃으로 변환."""
    lines = text.splitlines()
    out: list[str] = []
    i = 0
    alert_start_re = re.compile(r"^>\s*\[!(NOTE|TIP|IMPORTANT|WARNING|CAUTION)\]\s*$")

    while i < len(lines):
        m = alert_start_re.match(lines[i])
        if m:
            kind = m.group(1)
            css_cls, label = ALERT_META[kind]
            body_lines: list[str] = []
            i += 1
            while i < len(lines) and lines[i].startswith(">"):
                content = re.sub(r"^>\s?", "", lines[i])
                body_lines.append(content)
                i += 1
            out.append(f"::: {{.callout .{css_cls}}}")
            out.append(f'<span class="callout-title">{label}</span>')
            out.append("")
            out.extend(body_lines)
            out.append(":::")
            out.append("")
        else:
            out.append(lines[i])
            i += 1
    return "\n".join(out)


def convert_mermaid_blocks(text: str) -> str:
    """```mermaid 코드블록을 raw HTML <div class="mermaid">로 변환."""
    pattern = re.compile(r"```mermaid\s*\n(.*?)```", re.DOTALL)

    def repl(m: re.Match[str]) -> str:
        diagram_src = m.group(1).strip()
        return f'\n```{{=html}}\n<div class="mermaid">\n{diagram_src}\n</div>\n```\n'

    return pattern.sub(repl, text)


def rewrite_asset_paths_for_pdf(text: str) -> str:
    """wiki/assets/... 상대 이미지 경로를 Headless Chrome이 읽을 file:// 절대 URI로 변환하고 details를 펼침."""
    assets_uri = (WIKI_DIR / "assets").as_uri()
    text = re.sub(r"!\[([^\]]*)\]\(assets/([^)\s]+)\)", rf"![\1]({assets_uri}/\2)", text)
    text = text.replace("<details>", "<details open>")
    return text


def rewrite_wiki_links(text: str, valid_slugs: set[str]) -> str:
    """GitHub Wiki 내부 링크([라벨](슬러그))를 PDF 내부 앵커([라벨](#page-슬러그))로 변환."""
    # 코드블록 내부 링크는 건드리지 않기 위해 fence 기준으로 분리 처리
    parts = re.split(r"(^`{3,}.*?^`{3,})", text, flags=re.MULTILINE | re.DOTALL)
    link_re = re.compile(r"\[([^\]]+)\]\(([^)\s]+)\)")

    def repl_link(m: re.Match[str]) -> str:
        label, target = m.group(1), m.group(2)
        if target.startswith(("http://", "https://", "mailto:", "#")):
            return m.group(0)
        base = target.split("#", 1)[0].removesuffix(".md")
        if base in valid_slugs:
            return f"[{label}](#{slug_to_anchor(base)})"
        return m.group(0)

    rebuilt: list[str] = []
    for idx, part in enumerate(parts):
        if idx % 2 == 1:
            rebuilt.append(part)
        else:
            rebuilt.append(link_re.sub(repl_link, part))
    return "".join(rebuilt)


def build_cover_html(build_date: str) -> str:
    return f"""
```{{=html}}
<div class="cover-page">
  <div>
    <div class="cover-badge">INTERNAL REFERENCE GUIDEBOOK · v3.0 (2-TRACK)</div>
    <h1 class="cover-title">사내 비개발 직군을 위한<br/>AI 에이전트 실무 가이드북</h1>
    <p class="cover-subtitle">
      공통 필수(1~2장) · Track A 웹 AI(3~6장) · Track B 로컬 Qoder(7~11장) · 부록(12~13장)<br/>
      문서·메일·엑셀·리서치·스킬 설계·Git 팀 공유·사내망 자동화·HTML 대시보드
    </p>
    <div class="cover-tools">
      <span class="cover-tool-pill">ChatGPT</span>
      <span class="cover-tool-pill">Gemini</span>
      <span class="cover-tool-pill">Claude</span>
      <span class="cover-tool-pill">Qoder</span>
    </div>
  </div>
  <div class="cover-footer">
    <span>대상: 기획 · 영업 · CS · 운영 등 사내 비개발 실무자</span>
    <span>PDF 빌드일: {build_date}</span>
  </div>
</div>
<!-- END_COVER_PAGE -->
```
"""


def build_part_divider(label: str, title: str, desc: str) -> str:
    return f"""
```{{=html}}
<div class="part-divider">
  <div class="part-label">{label}</div>
  <div class="part-title">{title}</div>
  <p class="part-desc">{desc}</p>
</div>
```
"""


def find_chrome() -> str:
    candidates = [
        os.environ.get("CHROME_BIN", ""),
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        "/Applications/Chromium.app/Contents/MacOS/Chromium",
        shutil.which("google-chrome") or "",
        shutil.which("chromium") or "",
        shutil.which("chromium-browser") or "",
    ]
    for c in candidates:
        if c and Path(c).exists():
            return c
    raise FileNotFoundError("Google Chrome 또는 Chromium 실행 파일을 찾을 수 없습니다.")


def mermaid_head_snippet() -> str:
    if LOCAL_MERMAID_JS.exists():
        js_uri = LOCAL_MERMAID_JS.as_uri()
        script_tag = f'<script src="{js_uri}"></script>'
    else:
        script_tag = '<script src="https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.min.js"></script>'

    return f"""{script_tag}
<script>
  document.addEventListener("DOMContentLoaded", function() {{
    if (window.mermaid) {{
      mermaid.initialize({{
        startOnLoad: true,
        theme: "neutral",
        securityLevel: "loose",
        flowchart: {{ htmlLabels: true, curve: "basis" }}
      }});
    }}
  }});
</script>
"""


def main() -> int:
    DIST_DIR.mkdir(parents=True, exist_ok=True)
    BUILD_DIR.mkdir(parents=True, exist_ok=True)

    all_files = [f for _, group in CHAPTER_GROUPS for f in group]
    valid_slugs = {Path(f).stem for f in all_files}
    build_date = datetime.date.today().isoformat()

    sections: list[str] = [build_cover_html(build_date)]

    for group_key, files in CHAPTER_GROUPS:
        if group_key == "common":
            sections.append(
                build_part_divider(
                    "COMMON · 공통 필수 (01장 ~ 02장)",
                    "트랙 선택과 안전한 AI 활용 수칙",
                    "웹 AI(ChatGPT·Gemini·Claude)와 로컬 에이전트(Qoder)의 7가지 결정적 차이를 이해하고, "
                    "웹 보안·로컬 실행 보안·3단계 팩트체크 원칙을 익힙니다.",
                )
            )
        elif group_key == "trackA":
            sections.append(
                build_part_divider(
                    "TRACK A · 웹 AI 에이전트 실무 (03장 ~ 06장)",
                    "ChatGPT · Gemini · Claude 브라우저 실무 완전 정복",
                    "별도 설치 없이 초기 세팅, Projects·Gems·GPTs 맞춤화, 4대 실무(문서·메일·엑셀·리서치), "
                    "병렬 리서치 및 Artifacts/Canvas HTML 대시보드까지 익힙니다.",
                )
            )
        elif group_key == "trackB":
            sections.append(
                build_part_divider(
                    "TRACK B · 로컬 에이전트 실무 (07장 ~ 11장)",
                    "Qoder 로컬 파일 자동화 · 팀 스킬 · 사내망 운영",
                    "전용 작업 폴더 세팅, AGENTS.md·Rules(DESIGN.md)·SKILL.md 최적화, 외부 스킬 보안 감사, "
                    "파이프라인·Git 팀 공유·사내망 PC 자동화 및 CSV 연동 대시보드 자동 빌드를 다룹니다.",
                )
            )
        elif group_key == "labsCommon":
            sections.append(
                build_part_divider(
                    "HANDS-ON LABS · 실전 API 인증 공통 (L0)",
                    "5대 검색어·순위 API 인증 및 키 발급 가이드",
                    "구글 트렌드 공개 RSS, NCP NAVER API HUB, Google Search Console, 네이버 검색광고 API의 "
                    "인증 위치·키 보안·호출 한도·약관 주의사항을 한곳에 정리했습니다.",
                )
            )
        elif group_key == "labsA":
            sections.append(
                build_part_divider(
                    "LABS TRACK A · Google Sheets(Apps Script) + 웹 AI (A1 ~ A5)",
                    "설치 없이 시트와 웹 AI로 만드는 5대 API 실습",
                    "기초(A1 구글 트렌드)부터 초중급(A2~A3 네이버 검색·데이터랩), "
                    "심화(A4 서치콘솔·A5 검색광고)까지 직접 빈칸을 채워 완성합니다.",
                )
            )
        elif group_key == "labsB":
            sections.append(
                build_part_divider(
                    "LABS TRACK B · 로컬 Qoder 스킬 (B1 ~ B5)",
                    "Qoder Agent + Python으로 만드는 5대 API 자동화 스킬",
                    "SKILL.starter.md 빈칸을 직접 채우고 Qoder에게 스크립트를 생성·검증시키며 "
                    "로컬 자동화 스킬을 완성합니다.",
                )
            )
        elif group_key == "appendix":
            sections.append(
                build_part_divider(
                    "APPENDIX · 부록 (12장 ~ 13장)",
                    "트랙별 복붙 템플릿과 공식 링크 디렉터리",
                    "Track A(웹 AI)와 Track B(로컬 Qoder)에 바로 복사해서 쓰는 표준 설정 파일 6종, "
                    "직무별 프롬프트, 비식별 가상 샘플, 그리고 본문 전체 공식 링크 모음을 수록합니다.",
                )
            )

        for idx, filename in enumerate(files):
            path = WIKI_DIR / filename
            if not path.exists():
                print(f"[ERROR] 누락된 위키 파일: {path}", file=sys.stderr)
                return 1

            raw = path.read_text(encoding="utf-8")
            processed = strip_wiki_only(raw)
            processed = convert_github_alerts(processed)
            processed = convert_mermaid_blocks(processed)
            processed = rewrite_asset_paths_for_pdf(processed)
            processed = rewrite_wiki_links(processed, valid_slugs)

            anchor_id = slug_to_anchor(path.stem)
            break_class = "chapter-break" if not (group_key == "intro" and idx == 0) else ""
            anchor_html = f'\n```{{=html}}\n<div id="{anchor_id}" class="{break_class}"></div>\n```\n'
            sections.append(anchor_html + "\n" + processed + "\n")

    MERGED_MD.write_text("\n".join(sections), encoding="utf-8")

    head_include = BUILD_DIR / ".mermaid_head.html"
    head_include.write_text(mermaid_head_snippet(), encoding="utf-8")

    # Pandoc: Markdown -> Standalone HTML with TOC
    pandoc_cmd = [
        "pandoc",
        str(MERGED_MD),
        "-f",
        "gfm+fenced_divs+raw_html+raw_attribute",
        "-t",
        "html5",
        "--standalone",
        "--toc",
        "--toc-depth=2",
        f"--css={CSS_FILE.as_uri()}",
        f"--include-in-header={head_include}",
        "--metadata",
        "title=사내 비개발 직군을 위한 AI 에이전트 실무 가이드북",
        "-o",
        str(RENDERED_HTML),
    ]
    print("[1/2] Pandoc HTML 생성 중...")
    subprocess.run(pandoc_cmd, check=True)

    # 표지 직후(<!-- END_COVER_PAGE -->)에 목차(#TOC)가 오도록 HTML 순서 조정
    html_text = RENDERED_HTML.read_text(encoding="utf-8")
    toc_match = re.search(r"(<nav id=\"TOC\"[^>]*>.*?</nav>)", html_text, re.DOTALL)
    header_match = re.search(r"(<header id=\"title-block-header\">.*?</header>)", html_text, re.DOTALL)
    if header_match:
        html_text = html_text.replace(header_match.group(1), "")
    cover_marker = "<!-- END_COVER_PAGE -->"
    if toc_match and cover_marker in html_text:
        toc_block = toc_match.group(1)
        html_text = html_text.replace(toc_block, "", 1)
        html_text = html_text.replace(
            cover_marker,
            cover_marker + "\n" + toc_block,
            1,
        )
        RENDERED_HTML.write_text(html_text, encoding="utf-8")

    chrome_bin = find_chrome()
    chrome_cmd = [
        chrome_bin,
        "--headless=new",
        "--disable-gpu",
        "--no-sandbox",
        "--allow-file-access-from-files",
        "--virtual-time-budget=10000",
        "--no-pdf-header-footer",
        f"--print-to-pdf={OUTPUT_PDF}",
        RENDERED_HTML.as_uri(),
    ]
    print(f"[2/2] Headless Chrome PDF 인쇄 중... ({chrome_bin})")
    subprocess.run(chrome_cmd, check=True)

    size_kb = OUTPUT_PDF.stat().st_size / 1024
    print(f"[DONE] PDF 생성 완료: {OUTPUT_PDF} ({size_kb:.1f} KB)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
