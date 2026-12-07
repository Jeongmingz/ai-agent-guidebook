#!/usr/bin/env python3
"""
단일 원본(wiki/*.md + wiki/assets/*)에서 VitePress Docs(docs/guide/*.md + docs/public/assets/*)를 자동 동기화.
"""

from __future__ import annotations

import re
import shutil
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
WIKI_DIR = ROOT_DIR / "wiki"
DOCS_DIR = ROOT_DIR / "docs"
GUIDE_DIR = DOCS_DIR / "guide"
PUBLIC_DIR = DOCS_DIR / "public"
PDF_SRC = ROOT_DIR / "dist" / "AI-에이전트-실무-가이드북.pdf"

CHAPTER_SLUGS = [
    ("00-시작-전-PC-초기-세팅-가이드", "00. 시작 전 PC 초기 세팅 (Mac·Win·웹)"),
    ("01-트랙-선택-웹AI-vs-로컬Qoder", "01. 웹 AI vs 로컬 Qoder 트랙 선택"),
    ("02-안전한-AI-활용과-보안-수칙", "02. 안전한 AI 활용과 보안 수칙"),
    ("03-웹AI-초기-세팅과-플랜-보안", "03. 웹 AI 3종 초기 세팅과 플랜·보안"),
    ("04-웹AI-맞춤화-지침-Projects-Gems-GPTs", "04. 웹 AI 맞춤화 (Projects·Gems·GPTs)"),
    ("05-웹AI-4대-실무-문서-메일-엑셀-리서치", "05. 웹 AI 4대 실무 (문서·메일·엑셀·리서치)"),
    ("06-웹AI-심화-연결-병렬-리서치와-HTML-대시보드", "06. 웹 AI 심화 (연결·병렬·HTML 대시보드)"),
    ("07-Qoder-초기-세팅과-로컬-파일-실무", "07. Qoder 초기 세팅과 로컬 파일 실무"),
    ("08-Qoder-설정-파일-최적화-AGENTS-RULES-SKILL", "08. Qoder 설정 파일 (AGENTS·Rules·SKILL)"),
    ("09-Qoder-스킬-설계-보안감사와-파이프라인", "09. 스킬 설계·보안감사·파이프라인"),
    ("10-Qoder-스킬-Git-팀공유와-사내망-PC-자동화", "10. Git 팀 공유 & 사내망 PC 자동화"),
    ("11-Qoder-로컬-CSV-연동-HTML-대시보드-자동-빌드", "11. 로컬 CSV HTML 대시보드 자동 빌드"),
    ("12-트랙별-복붙-템플릿과-프롬프트-모음", "12. 트랙별 복붙 템플릿과 프롬프트 모음"),
    ("13-공식-링크-및-참고-자료-모음", "13. 공식 링크 및 참고 자료 모음"),
    ("L0-API-인증-및-키-발급-가이드", "L0. API 인증 및 키 발급 가이드"),
    ("A1-실습-Sheets웹AI-구글트렌드-RSS", "Lab A1. [기초] 구글 트렌드 RSS (Sheets+웹 AI)"),
    ("A2-실습-Sheets웹AI-네이버-검색-API", "Lab A2. [초중급] 네이버 검색 API (Sheets+웹 AI)"),
    ("A3-실습-Sheets웹AI-네이버-데이터랩", "Lab A3. [초중급] 네이버 데이터랩 (Sheets+웹 AI)"),
    ("A4-실습-Sheets웹AI-구글-서치콘솔", "Lab A4. [심화] 구글 서치콘솔 SEO (Sheets+웹 AI)"),
    ("A5-실습-Sheets웹AI-네이버-검색광고", "Lab A5. [심화] 네이버 검색광고 (Sheets+웹 AI)"),
    ("B1-실습-Qoder-구글트렌드-RSS", "Lab B1. [기초] 구글 트렌드 RSS 스킬 (Qoder)"),
    ("B2-실습-Qoder-네이버-검색-API", "Lab B2. [초중급] 네이버 검색 API 스킬 (Qoder)"),
    ("B3-실습-Qoder-네이버-데이터랩", "Lab B3. [초중급] 네이버 데이터랩 스킬 (Qoder)"),
    ("B4-실습-Qoder-구글-서치콘솔", "Lab B4. [심화] 구글 서치콘솔 SEO 스킬 (Qoder)"),
    ("B5-실습-Qoder-네이버-검색광고", "Lab B5. [심화] 네이버 검색광고 스킬 (Qoder)"),
]


def strip_wiki_only(text: str) -> str:
    return re.sub(
        r"<!--\s*WIKI_ONLY_START\s*-->.*?<!--\s*WIKI_ONLY_END\s*-->\s*",
        "",
        text,
        flags=re.DOTALL,
    )


def rewrite_links_for_vitepress(text: str, valid_slugs: set[str]) -> str:
    parts = re.split(r"(^`{3,}.*?^`{3,})", text, flags=re.MULTILINE | re.DOTALL)
    # 이미지 경로 assets/... -> /assets/... 및 위키 내부 링크 -> /guide/...
    img_re = re.compile(r"!\[([^\]]*)\]\(assets/([^)\s]+)\)")
    link_re = re.compile(r"(?<!!)\[([^\]]+)\]\(([^)\s]+)\)")

    def repl(m: re.Match[str]) -> str:
        label, target = m.group(1), m.group(2)
        if target.startswith(("http://", "https://", "mailto:", "#", "/")):
            return m.group(0)
        base = target.split("#", 1)[0].removesuffix(".md")
        anchor = ("#" + target.split("#", 1)[1]) if "#" in target else ""
        if base == "Home":
            return f"[{label}](/)"
        if base in valid_slugs:
            return f"[{label}](/guide/{base}{anchor})"
        return m.group(0)

    out = []
    for idx, part in enumerate(parts):
        if idx % 2 == 1:
            out.append(part)
        else:
            step1 = img_re.sub(r"![\1](/assets/\2)", part)
            out.append(link_re.sub(repl, step1))
    return "".join(out)


def escape_vue_interpolation_outside_code(text: str) -> str:
    parts = re.split(r"(^`{3,}.*?^`{3,})", text, flags=re.MULTILINE | re.DOTALL)
    allowed = {"br", "hr", "sub", "sup", "b", "i", "strong", "em", "code", "details", "summary", "p", "div", "span", "a", "img", "table", "tr", "td", "th"}

    def clean_part(s: str) -> str:
        inline_parts = re.split(r"(`[^`\n]+`)", s)
        for i in range(0, len(inline_parts), 2):
            inline_parts[i] = re.sub(
                r"<([가-힣a-zA-Z0-9_-]+(?:\s[가-힣a-zA-Z0-9_-]+)?)>",
                lambda m: m.group(0) if m.group(1).lower() in allowed else f"&lt;{m.group(1)}&gt;",
                inline_parts[i],
            )
        return "".join(inline_parts)

    return "".join(part if idx % 2 == 1 else clean_part(part) for idx, part in enumerate(parts))


def main() -> int:
    if GUIDE_DIR.exists():
        shutil.rmtree(GUIDE_DIR)
    GUIDE_DIR.mkdir(parents=True, exist_ok=True)
    PUBLIC_DIR.mkdir(parents=True, exist_ok=True)

    valid_slugs = {s for s, _ in CHAPTER_SLUGS}

    for slug, nav_title in CHAPTER_SLUGS:
        src = WIKI_DIR / f"{slug}.md"
        raw = src.read_text(encoding="utf-8")
        cleaned = strip_wiki_only(raw).strip()
        cleaned = rewrite_links_for_vitepress(cleaned, valid_slugs)
        cleaned = escape_vue_interpolation_outside_code(cleaned)

        frontmatter = f'---\ntitle: "{nav_title}"\n---\n\n'
        (GUIDE_DIR / f"{slug}.md").write_text(frontmatter + cleaned + "\n", encoding="utf-8")

    # wiki/assets 전체를 docs/public/assets 로 복사
    assets_src = WIKI_DIR / "assets"
    assets_dst = PUBLIC_DIR / "assets"
    if assets_dst.exists():
        shutil.rmtree(assets_dst)
    if assets_src.exists():
        shutil.copytree(assets_src, assets_dst)

    if PDF_SRC.exists():
        shutil.copy2(PDF_SRC, PUBLIC_DIR / PDF_SRC.name)

    print(f"[DONE] VitePress 문서 동기화 완료: {len(CHAPTER_SLUGS)}개 페이지 + assets -> {GUIDE_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
