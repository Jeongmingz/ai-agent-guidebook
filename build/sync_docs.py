#!/usr/bin/env python3
"""
단일 원본(wiki/*.md)에서 VitePress Docs(docs/guide/*.md) 페이지를 자동 동기화하는 스크립트.
- <!-- WIKI_ONLY_START --> ... <!-- WIKI_ONLY_END --> 블록 제거 (VitePress 자체 사이드바·이전/다음 바 사용)
- GitHub Wiki 내부 링크([텍스트](슬러그)) -> VitePress 라우트([텍스트](/guide/슬러그)) 자동 치환
- Home 링크 -> / 치환
- dist/AI-에이전트-실무-가이드북.pdf 를 docs/public/ 로 복사해 사이트 내에서 즉시 다운로드 가능하게 함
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
    ("01-AI-에이전트-개요-및-4대-도구-비교", "01. 에이전트 개요 및 4대 도구 비교"),
    ("02-안전한-AI-활용과-보안-수칙", "02. 안전한 AI 활용과 보안 수칙"),
    ("03-4대-도구-초기-세팅-가이드", "03. 4대 도구 초기 세팅 가이드"),
    ("04-설정-파일-기초-AGENTS-SKILL-DESIGN", "04. 설정 파일 기초 (AGENTS·SKILL·DESIGN)"),
    ("05-실무-활용-문서-메일-엑셀-리서치", "05. 실무 활용 (문서·메일·엑셀·리서치)"),
    ("06-바로-복사해서-쓰는-템플릿-모음", "06. 바로 복사해서 쓰는 템플릿 모음"),
    ("07-심화-스킬-설계와-커스터마이즈", "07. 스킬 설계와 커스터마이즈"),
    ("08-심화-스킬-연결과-병렬-실행", "08. 스킬 연결과 병렬 실행"),
    ("09-심화-스킬-Git-관리와-팀-공유", "09. 스킬 Git 관리와 팀 공유"),
    ("10-심화-사내망-VPN-환경과-PC-켜두기-자동화", "10. 사내망·VPN과 PC 켜두기 자동화"),
    ("11-심화-HTML-대시보드-제작과-사내-배포", "11. HTML 대시보드 제작과 사내 배포"),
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
    link_re = re.compile(r"\[([^\]]+)\]\(([^)\s]+)\)")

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
        out.append(part if idx % 2 == 1 else link_re.sub(repl, part))
    return "".join(out)


def escape_vue_interpolation_outside_code(text: str) -> str:
    """VitePress(Vue) 템플릿 오파싱 방지를 위해 코드블록 밖의 `<태그형 플레이스홀더>`를 안전하게 처리."""
    parts = re.split(r"(^`{3,}.*?^`{3,})", text, flags=re.MULTILINE | re.DOTALL)

    def clean_part(s: str) -> str:
        # 인라인 코드(`...`)는 보존하고, 그 밖의 한글/플레이스홀더 꺾쇠만 이스케이프
        inline_parts = re.split(r"(`[^`\n]+`)", s)
        for i in range(0, len(inline_parts), 2):
            inline_parts[i] = re.sub(r"<([가-힣a-zA-Z0-9_-]+(?:\s[가-힣a-zA-Z0-9_-]+)?)>", lambda m: m.group(0) if m.group(1).lower() in {"br", "hr", "sub", "sup", "b", "i", "strong", "em", "code", "details", "summary", "p", "div", "span", "a", "img", "table", "tr", "td", "th"} else f"&lt;{m.group(1)}&gt;", inline_parts[i])
        return "".join(inline_parts)

    return "".join(part if idx % 2 == 1 else clean_part(part) for idx, part in enumerate(parts))


def main() -> int:
    GUIDE_DIR.mkdir(parents=True, exist_ok=True)
    PUBLIC_DIR.mkdir(parents=True, exist_ok=True)

    valid_slugs = {s for s, _ in CHAPTER_SLUGS}

    for slug, nav_title in CHAPTER_SLUGS:
        src = WIKI_DIR / f"{slug}.md"
        raw = src.read_text(encoding="utf-8")
        cleaned = strip_wiki_only(raw).strip()
        cleaned = rewrite_links_for_vitepress(cleaned, valid_slugs)
        cleaned = escape_vue_interpolation_outside_code(cleaned)

        frontmatter = f"---\ntitle: \"{nav_title}\"\n---\n\n"
        (GUIDE_DIR / f"{slug}.md").write_text(frontmatter + cleaned + "\n", encoding="utf-8")

    # PDF 및 배너를 docs/public/로 동기화
    if PDF_SRC.exists():
        shutil.copy2(PDF_SRC, PUBLIC_DIR / PDF_SRC.name)
    banner_src = WIKI_DIR / "assets" / "banner.svg"
    if banner_src.exists():
        shutil.copy2(banner_src, PUBLIC_DIR / "banner.svg")

    print(f"[DONE] VitePress 문서 동기화 완료: {len(CHAPTER_SLUGS)}개 챕터 -> {GUIDE_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
