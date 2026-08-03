#!/usr/bin/env bash
# Build the EN and ZH PDFs of README.md / README.zh-CN.md.
#
# Pipeline per zoryx-report-style-guide.md §8: Markdown -> pandoc -> weasyprint.
# The cover comes from YAML frontmatter, which is injected here rather than stored in the
# markdown, so the two README files stay clean to read on disk. The injector drops
# everything above the source file's first horizontal rule (its title + standfirst block),
# because the generated cover already carries that material.
#
# Usage: ./build-pdf.sh          (from any cwd)
#
# PDF baseline at Rev 3 (report-writing.md §7 — record it so later drift is detectable).
# Verified with pymupdf on 2026-08-03 (Rev 3 adds the disclosure skill, the smoke-test
# install flow and the standalone/linked install modes; both README files and
# architecture.svg grew accordingly):
#   EN: 11 pages, A4 595.3x841.9 pt, 2 figures, 15 CJK glyphs (技术交底书 mentions,
#       served by Microsoft YaHei), IBM Plex Serif/Sans/Mono
#   ZH: 11 pages, A4 595.3x841.9 pt, 2 figures, ~5560 CJK glyphs, + Microsoft YaHei and
#       Noto Sans Mono CJK SC (the latter serves CJK inside mono spans)
#   Both: 0 replacement/tofu characters, 1.0 in side margins, page numbers present.
# Figures are vector SVG drawn straight into the page, so a PDF image count reads 0 —
# check figure presence with page.get_drawings(), not page.get_images().

set -euo pipefail
cd "$(dirname "$0")"

# The print stylesheet is the one branded layer and deliberately lives outside this repo,
# next to zoryx-report-style-guide.md. Override with ZORYX_REPORT_CSS if yours is elsewhere.
CSS="${ZORYX_REPORT_CSS:-$HOME/Nutstore Files/Business/_ZORYX/templates/assets/zoryx-report.css}"
REV="Rev 3 · 2026-08-03"

[[ -f "$CSS" ]] || { echo "error: stylesheet not found at $CSS" >&2; exit 1; }
command -v pandoc >/dev/null || { echo "error: pandoc not on PATH" >&2; exit 1; }

HDR="$(mktemp)"
trap 'rm -f "$HDR"' EXIT
{
  echo "<style>"
  cat "$CSS"
  # Build-local additions only. The house stylesheet does not style <figcaption>,
  # because pandoc's implicit-figure caption is not part of the report template it
  # was written for. Kept here rather than patched into zoryx-report.css.
  cat <<'CSS_EXTRA'
figure { margin: 12pt 0; }
figcaption {
  font-family: "IBM Plex Sans", "Microsoft YaHei", "微软雅黑", sans-serif;
  font-size: 8.3pt; color: #5b6b7a; text-align: center; margin-top: 3pt;
}
CSS_EXTRA
  echo "</style>"
} > "$HDR"

build() {
  local src="$1" lang="$2" title="$3" subtitle="$4" author="$5" out="$6"
  local body html
  body="$(mktemp --suffix=.md)"
  html="${out%.pdf}.html"

  {
    printf -- '---\ntitle: "%s"\nsubtitle: "%s"\nauthor: "%s"\ndate: "%s"\n---\n\n' \
      "$title" "$subtitle" "$author" "$REV"
    awk 'seen==0 && /^---$/ {seen=1; next} seen==1 {print}' "$src"
  } > "$body"

  # --no-highlight: pandoc's syntax-highlighting markup wraps each code line in an
  # inline-block <span>, which weasyprint lays out with a stray first-line indent.
  # The house style specifies plain mono on a neutral fill, so highlighting is unwanted.
  pandoc "$body" -s -f markdown -t html5 -M lang="$lang" --no-highlight \
    --include-in-header="$HDR" -o "$html"
  uvx weasyprint "$html" "$out"

  rm -f "$body" "$html"
  echo "built: $out"
}

build "README.md" "en-US" \
  "The research, report and disclosure skills" \
  "Setup, rationale, and use — for Claude Code and OpenAI Codex" \
  "Zoryx Microsystems · Internal" \
  "setup-guide (EN).pdf"

build "README.zh-CN.md" "zh-CN" \
  "research、report 与 disclosure 技能" \
  "安装、设计理由与用法 —— 适用于 Claude Code 与 OpenAI Codex" \
  "Zoryx Microsystems · 内部文件" \
  "setup-guide (ZH).pdf"
