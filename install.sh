#!/usr/bin/env bash
# Install the /research and /report commands for Claude Code and/or OpenAI Codex.
#
# The skills in skills/ are templates. Two placeholders get filled in here:
#
#   __METHOD_DIR__    this repository — where research-method.md and report-writing.md live
#   __STYLE_GUIDE__   the print style guide, which lives OUTSIDE this repo because it is the
#                     one branded layer. report-writing.md refers to it as {{STYLE_GUIDE}}
#                     and never names a brand; this is where that hole gets bound.
#
# The `{{STYLE_GUIDE}}` token inside the templates is left alone on purpose — it is the name of
# the hole, not the value.
#
# Usage:
#   ./install.sh                                  walk me through it
#   ./install.sh --tool claude --style-guide PATH  non-interactive
#   ./install.sh --tool both --yes                 accept the detected defaults
#
# Options:
#   --tool claude|codex|both   which harness to install into
#   --style-guide PATH         path to the print style guide .md
#   --method-dir PATH          override the method folder (default: this repo)
#   --yes                      don't prompt; fail if something can't be resolved
#   --dry-run                  show what would be written, write nothing

set -euo pipefail

REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
METHOD_DIR="$REPO"
STYLE_GUIDE=""
TOOL=""
ASSUME_YES=0
DRY_RUN=0

DEFAULT_STYLE="$HOME/Nutstore Files/Business/_ZORYX/templates/zoryx-report-style-guide.md"

die()  { printf '\nerror: %s\n' "$1" >&2; exit 1; }
info() { printf '  %s\n' "$1"; }

while [[ $# -gt 0 ]]; do
  case "$1" in
    --tool)        TOOL="${2:-}"; shift 2 ;;
    --style-guide) STYLE_GUIDE="${2:-}"; shift 2 ;;
    --method-dir)  METHOD_DIR="${2:-}"; shift 2 ;;
    --yes|-y)      ASSUME_YES=1; shift ;;
    --dry-run)     DRY_RUN=1; shift ;;
    -h|--help)     sed -n '2,25p' "$0"; exit 0 ;;
    *)             die "unknown option: $1" ;;
  esac
done

# ---------------------------------------------------------------- sanity: the method
for f in research-method.md report-writing.md; do
  [[ -f "$METHOD_DIR/$f" ]] || die "$METHOD_DIR/$f not found — is --method-dir right?"
done

echo
echo "Installing the /research and /report commands"
echo "  method folder: $METHOD_DIR"

# ---------------------------------------------------------------- which harness
detected=()
[[ -d "$HOME/.claude" ]] && detected+=("claude")
[[ -d "$HOME/.codex"  ]] && detected+=("codex")

if [[ -z "$TOOL" ]]; then
  if (( ASSUME_YES )); then
    (( ${#detected[@]} )) || die "no ~/.claude or ~/.codex found; pass --tool"
    TOOL="$( (( ${#detected[@]} > 1 )) && echo both || echo "${detected[0]}" )"
  else
    echo
    if (( ${#detected[@]} )); then
      echo "Found on this machine: ${detected[*]}"
    else
      echo "Neither ~/.claude nor ~/.codex exists yet — that's fine, they'll be created."
    fi
    read -rp "Install for [claude / codex / both]: " TOOL
  fi
fi
case "$TOOL" in claude|codex|both) ;; *) die "--tool must be claude, codex or both" ;; esac

# ---------------------------------------------------------------- the style guide
if [[ -z "$STYLE_GUIDE" ]]; then
  if [[ -f "$DEFAULT_STYLE" ]]; then
    STYLE_GUIDE="$DEFAULT_STYLE"
    if (( ! ASSUME_YES )); then
      echo
      echo "Found a print style guide at:"
      echo "  $DEFAULT_STYLE"
      read -rp "Use it? [Y/n or a different path]: " reply
      case "$reply" in
        ""|y|Y|yes) ;;
        n|N|no) read -rp "Path to your style guide (.md): " STYLE_GUIDE ;;
        *) STYLE_GUIDE="$reply" ;;
      esac
    fi
  else
    (( ASSUME_YES )) && die "style guide not found at the default path; pass --style-guide"
    echo
    echo "/report needs a print style guide — the branded layer that says how the PDF should look."
    echo "It is not part of this repo. Give me the path to it (a .md file)."
    read -rp "Path to your style guide (.md): " STYLE_GUIDE
  fi
fi

STYLE_GUIDE="${STYLE_GUIDE/#\~/$HOME}"
[[ -f "$STYLE_GUIDE" ]] || die "no file at: $STYLE_GUIDE"
echo "  style guide:   $STYLE_GUIDE"

# The build pipeline wants the stylesheet that sits with the style guide. Warn, don't fail:
# /research and the drafting half of /report work fine without it.
css="$(dirname "$STYLE_GUIDE")/assets/zoryx-report.css"
if [[ ! -f "$css" ]]; then
  echo
  echo "  note: no assets/zoryx-report.css next to that style guide."
  echo "        PDF builds will need ZORYX_REPORT_CSS set to your stylesheet."
fi

# ---------------------------------------------------------------- install
install_one() {
  local tool="$1" dest src skill rel out
  case "$tool" in
    claude) src="$REPO/skills/claude-code"; dest="$HOME/.claude/skills" ;;
    codex)  src="$REPO/skills/codex";       dest="$HOME/.codex/skills"  ;;
  esac

  echo
  echo "$tool -> $dest"

  for skill in research report; do
    if (( DRY_RUN )); then
      info "would write $dest/$skill/ ($(cd "$src/$skill" && find . -type f | wc -l) files)"
      continue
    fi
    if [[ -d "$dest/$skill" ]] && (( ! ASSUME_YES )); then
      read -rp "  $dest/$skill/ exists. Overwrite? [y/N]: " ow
      case "$ow" in y|Y|yes) ;; *) info "skipped $skill"; continue ;; esac
    fi
    mkdir -p "$dest/$skill"
    # Walk the skill directory so supporting files travel too (Codex keeps its
    # explicit-only policy in agents/openai.yaml, not in SKILL.md).
    while IFS= read -r rel; do
      out="$dest/$skill/$rel"
      mkdir -p "$(dirname "$out")"
      case "$rel" in
        *.md)
          # Only the __TOKEN__ forms are substituted. {{STYLE_GUIDE}} is left intact.
          sed -e "s|__METHOD_DIR__|${METHOD_DIR%/}/|g" \
              -e "s|__STYLE_GUIDE__|$STYLE_GUIDE|g" \
              "$src/$skill/$rel" > "$out"
          grep -q '__METHOD_DIR__\|__STYLE_GUIDE__' "$out" && die "substitution failed in $out"
          ;;
        *) cp "$src/$skill/$rel" "$out" ;;
      esac
      info "wrote $dest/$skill/$rel"
    done < <(cd "$src/$skill" && find . -type f -printf '%P\n' | sort)
  done
}

case "$TOOL" in
  claude) install_one claude ;;
  codex)  install_one codex ;;
  both)   install_one claude; install_one codex ;;
esac

# ---------------------------------------------------------------- what next
echo
if (( DRY_RUN )); then
  echo "Dry run — nothing written."
  exit 0
fi
cat <<EOF
Done. Start a fresh session, then look for:
EOF
[[ "$TOOL" == claude || "$TOOL" == both ]] && echo "  Claude Code:  /research   /report"
[[ "$TOOL" == codex  || "$TOOL" == both ]] && echo "  Codex:        \$research   \$report   (or /skills to list them)"
cat <<EOF

Invoke research with a throwaway topic. It should read research-method.md and stop, showing you a
proposed sub-question split. If it starts searching the web instead, it never read the method — check
the paths at the top of the installed files. Full guide: $REPO/README.md
EOF
