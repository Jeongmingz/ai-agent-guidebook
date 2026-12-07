#!/usr/bin/env python3
"""
가이드북 전수 자동 검증 스크립트 (verify.py)

검증 항목:
1. 위키 내부 링크 무결성 (_Sidebar.md, Home.md, 01~11장 모든 내부 링크가 실제 파일과 일치)
2. 표준 템플릿 파일명 및 SKILL.md YAML frontmatter(name, description) 유효성 검증
3. templates/ 원본 파일과 wiki/06-바로-복사해서-쓰는-템플릿-모음.md 코드블록 100% 동기화 검증
4. 도구별 섹션 '마지막 확인일: YYYY-MM-DD' 표기 누락 여부 점검
5. 빌드된 PDF 존재·크기·페이지 수 확인 및 텍스트 추출 기반 미변환 구문([!NOTE], flowchart TD 등) 0건 검증
"""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
WIKI_DIR = ROOT_DIR / "wiki"
TEMPLATES_DIR = ROOT_DIR / "templates"
SAMPLES_DIR = ROOT_DIR / "samples"
PDF_PATH = ROOT_DIR / "dist" / "AI-에이전트-실무-가이드북.pdf"

errors: list[str] = []
passed: list[str] = []


def check_wiki_links() -> None:
    wiki_files = {p.stem for p in WIKI_DIR.glob("*.md")}
    img_re = re.compile(r"!\[([^\]]*)\]\(([^)\s]+)\)")
    link_re = re.compile(r"(?<!!)\[([^\]]+)\]\(([^)\s]+)\)")
    broken: list[str] = []
    total_links = 0
    total_images = 0

    for md_file in sorted(WIKI_DIR.glob("*.md")):
        text = md_file.read_text(encoding="utf-8")
        parts = re.split(r"(^`{3,}.*?^`{3,})", text, flags=re.MULTILINE | re.DOTALL)
        for idx, part in enumerate(parts):
            if idx % 2 == 1:
                continue
            for m in img_re.finditer(part):
                src = m.group(2)
                if src.startswith(("http://", "https://")):
                    continue
                total_images += 1
                if not (WIKI_DIR / src).exists():
                    broken.append(f"{md_file.name}: 이미지 파일 없음 -> ({src})")
            for m in link_re.finditer(part):
                target = m.group(2)
                if target.startswith(("http://", "https://", "mailto:", "#")):
                    continue
                total_links += 1
                if target.endswith(".md"):
                    broken.append(f"{md_file.name}: 확장자(.md) 제거 필요 -> ({target})")
                    continue
                slug = target.split("#", 1)[0]
                if slug not in wiki_files:
                    broken.append(f"{md_file.name}: 대상 파일 없음 -> ({target})")

    if broken:
        errors.append("위키 내부 링크/이미지 오류:\n  - " + "\n  - ".join(broken))
    else:
        passed.append(f"위키 내부 링크·이미지 무결성 통과 (링크 {total_links}개, 로컬 이미지 {total_images}개 일치)")


def check_template_standards() -> None:
    required = [
        TEMPLATES_DIR / "AGENTS.md",
        TEMPLATES_DIR / "DESIGN.md",
        TEMPLATES_DIR / "sample-skill" / "SKILL.md",
        TEMPLATES_DIR / "sample-skill" / "references" / "tone-and-glossary.md",
        TEMPLATES_DIR / "sample-skill" / "assets" / "report-format.md",
        TEMPLATES_DIR / "prompts-cheatsheet.md",
    ]
    missing = [str(p.relative_to(ROOT_DIR)) for p in required if not p.exists()]
    if missing:
        errors.append(f"필수 표준 템플릿 누락: {', '.join(missing)}")
        return

    skill_text = (TEMPLATES_DIR / "sample-skill" / "SKILL.md").read_text(encoding="utf-8")
    fm = re.match(r"^---\n(.*?)\n---\n", skill_text, re.DOTALL)
    if not fm:
        errors.append("templates/sample-skill/SKILL.md: YAML frontmatter 누락")
        return
    fm_body = fm.group(1)
    name_m = re.search(r"^name:\s*([a-z0-9-]+)\s*$", fm_body, re.MULTILINE)
    desc_m = re.search(r"^description:\s*(.+)$", fm_body, re.MULTILINE)
    if not name_m or not desc_m:
        errors.append("templates/sample-skill/SKILL.md: name(kebab-case) 또는 description 누락")
    else:
        passed.append(f"표준 템플릿 규격 및 SKILL.md YAML frontmatter 통과 (name={name_m.group(1)})")


def check_template_sync() -> None:
    ch12 = WIKI_DIR / "12-트랙별-복붙-템플릿과-프롬프트-모음.md"
    text = ch12.read_text(encoding="utf-8")
    sync_re = re.compile(
        r"<!-- TEMPLATE_SYNC_START: ([^\s]+) -->\s*\n````markdown\n(.*?)\n````\s*\n<!-- TEMPLATE_SYNC_END: \1 -->",
        re.DOTALL,
    )
    matches = sync_re.findall(text)
    if len(matches) < 6:
        errors.append(f"12장 템플릿 동기화 블록 수 부족 (발견: {len(matches)}개, 기대: 6개)")
        return

    mismatches: list[str] = []
    for rel_path, embedded in matches:
        src = ROOT_DIR / rel_path
        if not src.exists():
            mismatches.append(f"{rel_path}: 원본 파일 없음")
            continue
        expected = src.read_text(encoding="utf-8").strip()
        if embedded.strip() != expected:
            mismatches.append(f"{rel_path}: 12장 코드블록과 원본 불일치")

    if mismatches:
        errors.append("템플릿 동기화 실패:\n  - " + "\n  - ".join(mismatches))
    else:
        passed.append(f"templates/ ↔ 12장 코드블록 100% 동기화 통과 ({len(matches)}개 파일)")


def check_samples() -> None:
    expected = [
        "sample-meeting-notes.txt",
        "sample-sales-settlement.csv",
        "sample-mail-recipients.csv",
    ]
    missing = [f for f in expected if not (SAMPLES_DIR / f).exists()]
    if missing:
        errors.append(f"실습 가상 샘플 누락: {', '.join(missing)}")
    else:
        passed.append(f"실습 가상 샘플 존재 확인 ({len(expected)}개)")

    banner = WIKI_DIR / "assets" / "banner.svg"
    if not banner.exists():
        errors.append("GitHub Wiki 히어로 배너 누락: wiki/assets/banner.svg")
    else:
        passed.append("GitHub Wiki SVG 히어로 배너 존재 확인 (wiki/assets/banner.svg)")


def check_last_verified_dates() -> None:
    date_re = re.compile(r"마지막 확인일:\s*\d{4}-\d{2}-\d{2}")
    chapters_requiring_date = [
        "00-시작-전-PC-초기-세팅-가이드.md",
        "01-트랙-선택-웹AI-vs-로컬Qoder.md",
        "03-웹AI-초기-세팅과-플랜-보안.md",
        "04-웹AI-맞춤화-지침-Projects-Gems-GPTs.md",
        "05-웹AI-4대-실무-문서-메일-엑셀-리서치.md",
        "06-웹AI-심화-연결-병렬-리서치와-HTML-대시보드.md",
        "07-Qoder-초기-세팅과-로컬-파일-실무.md",
        "08-Qoder-설정-파일-최적화-AGENTS-RULES-SKILL.md",
        "09-Qoder-스킬-설계-보안감사와-파이프라인.md",
        "10-Qoder-스킬-Git-팀공유와-사내망-PC-자동화.md",
        "11-Qoder-로컬-CSV-연동-HTML-대시보드-자동-빌드.md",
        "L0-API-인증-및-키-발급-가이드.md",
        "A1-실습-Sheets웹AI-구글트렌드-RSS.md",
        "A2-실습-Sheets웹AI-네이버-검색-API.md",
        "A3-실습-Sheets웹AI-네이버-데이터랩.md",
        "A4-실습-Sheets웹AI-구글-서치콘솔.md",
        "A5-실습-Sheets웹AI-네이버-검색광고.md",
        "B1-실습-Qoder-구글트렌드-RSS.md",
        "B2-실습-Qoder-네이버-검색-API.md",
        "B3-실습-Qoder-네이버-데이터랩.md",
        "B4-실습-Qoder-구글-서치콘솔.md",
        "B5-실습-Qoder-네이버-검색광고.md",
    ]
    missing_chapters: list[str] = []
    total_badges = 0
    for ch in chapters_requiring_date:
        text = (WIKI_DIR / ch).read_text(encoding="utf-8")
        cnt = len(date_re.findall(text))
        if cnt == 0:
            missing_chapters.append(ch)
        total_badges += cnt

    if missing_chapters:
        errors.append(f"'마지막 확인일' 표기 누락 챕터: {', '.join(missing_chapters)}")
    else:
        passed.append(f"도구별 '마지막 확인일' 표기 확인 통과 (총 {total_badges}곳)")


def check_pdf_output() -> None:
    if not PDF_PATH.exists():
        errors.append(f"PDF 파일 미존재: {PDF_PATH}")
        return
    size_kb = PDF_PATH.stat().st_size / 1024
    if size_kb < 50:
        errors.append(f"PDF 파일 크기가 비정상적으로 작음 ({size_kb:.1f} KB)")
        return

    # 페이지 수 & 텍스트 추출 검증 (pypdf / pdftotext / mdls / regex fallback)
    extracted_text = ""
    page_count = 0

    try:
        from pypdf import PdfReader  # type: ignore

        reader = PdfReader(str(PDF_PATH))
        page_count = len(reader.pages)
        extracted_text = "\n".join((p.extract_text() or "") for p in reader.pages)
    except Exception:
        # pdftotext가 있으면 사용
        if subprocess.run(["which", "pdftotext"], capture_output=True).returncode == 0:
            res = subprocess.run(["pdftotext", str(PDF_PATH), "-"], capture_output=True, text=True)
            extracted_text = res.stdout
        # PDF 바이트에서 페이지 수 대략 추출
        raw_bytes = PDF_PATH.read_bytes()
        page_count = len(re.findall(rb"/Type\s*/Page\b", raw_bytes))

    if page_count < 10:
        errors.append(f"PDF 페이지 수가 너무 적음 ({page_count}p)")
        return

    # HTML 단계에서도 미변환 구문 검증
    html_file = ROOT_DIR / "build" / ".guidebook.html"
    if html_file.exists():
        html_text = html_file.read_text(encoding="utf-8")
        for forbidden in ["[!NOTE]", "[!TIP]", "[!IMPORTANT]", "[!WARNING]", "[!CAUTION]"]:
            if forbidden in html_text:
                errors.append(f"HTML에 미변환 GitHub Alert 잔존: {forbidden}")
        if '<div class="mermaid">' not in html_text:
            errors.append("HTML에 Mermaid 다이어그램 블록 누락")
        # 코드블록(<pre>)과 인라인 코드(<code>)를 제외한 본문 HTML에 미변환 ** 잔존 여부 확인
        body_no_code = re.sub(r"<pre[^>]*>.*?</pre>", "", html_text, flags=re.DOTALL)
        body_no_code = re.sub(r"<code[^>]*>.*?</code>", "", body_no_code, flags=re.DOTALL)
        if "**" in body_no_code:
            errors.append("HTML 본문에 미변환 마크다운 강조(**) 잔존")

    if extracted_text:
        for forbidden in ["[!NOTE]", "[!WARNING]", "[!CAUTION]", "flowchart TD", "flowchart LR"]:
            if forbidden in extracted_text:
                errors.append(f"PDF 텍스트에 미변환 원문 노출: {forbidden}")

    if not any("PDF" in e or "HTML" in e for e in errors):
        passed.append(f"PDF 생성 및 텍스트 무결성 통과 ({size_kb:.1f} KB, 약 {page_count}페이지)")


def check_lab_zips() -> None:
    import zipfile

    zips_dir = ROOT_DIR / "templates" / "labs" / "zips"
    expected_zips = [
        "lab-a1-google-trends-rss.zip",
        "lab-a2-naver-search-api.zip",
        "lab-a3-naver-datalab.zip",
        "lab-a4-google-search-console.zip",
        "lab-a5-naver-searchad.zip",
        "lab-b1-google-trends-rss.zip",
        "lab-b2-naver-search-rank.zip",
        "lab-b3-naver-datalab-trend.zip",
        "lab-b4-google-search-console.zip",
        "lab-b5-naver-searchad-keyword.zip",
    ]
    bad: list[str] = []
    for name in expected_zips:
        p = zips_dir / name
        if not p.exists():
            bad.append(f"{name}: 파일 없음")
            continue
        try:
            with zipfile.ZipFile(p) as zf:
                corrupt = zf.testzip()
                if corrupt:
                    bad.append(f"{name}: 손상된 항목 ({corrupt})")
                members = zf.namelist()
                if not any(m.endswith("/README-시작하기.md") for m in members):
                    bad.append(f"{name}: README-시작하기.md 누락")
                if name.startswith("lab-b"):
                    if not any(m.endswith("/.gitignore") for m in members):
                        bad.append(f"{name}: .gitignore 누락")
                    if not any(m.endswith("/.env.example") for m in members):
                        bad.append(f"{name}: .env.example 누락")
        except Exception as exc:
            bad.append(f"{name}: zip 열기 실패 ({exc})")

    if bad:
        errors.append("실습 템플릿 ZIP 검증 실패:\n  - " + "\n  - ".join(bad))
    else:
        passed.append(f"실습 기본 템플릿 ZIP 무결성 통과 ({len(expected_zips)}종)")


def main() -> int:
    check_wiki_links()
    check_template_standards()
    check_template_sync()
    check_samples()
    check_lab_zips()
    check_last_verified_dates()
    check_pdf_output()

    print("=== AI 에이전트 실무 가이드북 자동 검증 결과 ===")
    for item in passed:
        print(f"  [PASS] {item}")
    for err in errors:
        print(f"  [FAIL] {err}")

    if errors:
        print(f"\n총 {len(errors)}건의 오류가 발견되었습니다.", file=sys.stderr)
        return 1
    print("\n모든 검증 항목을 통과했습니다!")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
