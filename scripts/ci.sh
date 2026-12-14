#!/usr/bin/env bash
# The checks of math3-handbook. CI runs this script, and each pull request runs it on a server or a
# developer host first, with the host and the commit in the pull request body.
#
# Usage: scripts/ci.sh [--build] [--no-install]
#   --build        also build a draft of every volume with `mhb build --all --draft` (or MHB_BUILD=1)
#   --no-install   use the `mhb` on PATH as it is, and do not install the pinned release
#
# Environment:
#   MHB_SRC        a local checkout of math3-agent; mhb is installed from it in place of the tag in EDITION
#   MHB_BUILD=1    the same as --build
#
# Steps: read the pins in EDITION, install mhb at the pinned tag with uv, check that roadmap.yaml is
# current, check the text for em and en dashes, run `mhb check`, and on request `mhb build --all --draft`.
set -euo pipefail
cd "$(dirname "$0")/.."

build="${MHB_BUILD:-0}"
install=1
for arg in "$@"; do
  case "$arg" in
    --build) build=1 ;;
    --no-install) install=0 ;;
    -h | --help)
      awk 'NR > 1 && /^#/ { sub(/^# ?/, ""); print; next } NR > 1 { exit }' "$0"
      exit 0
      ;;
    *)
      echo "ci: unknown argument: $arg (see scripts/ci.sh --help)" >&2
      exit 2
      ;;
  esac
done

step() { printf '\n== %s\n' "$*"; }

# The value of a top-level key of EDITION, without quotes and comments.
edition() {
  sed -n "s/^$1:[[:space:]]*//p" EDITION | sed 's/[[:space:]]*#.*$//; s/^"\(.*\)"$/\1/' | head -n 1
}

step "pins"
agent_repo="$(edition agent_repo)"
agent_version="$(edition agent_version)"
python_version="$(edition python)"
if [ -z "$agent_repo" ] || [ -z "$agent_version" ] || [ -z "$python_version" ]; then
  echo "ci: EDITION needs agent_repo, agent_version and python" >&2
  exit 1
fi
echo "math3-agent ${agent_version} from ${agent_repo}, Python ${python_version}"
echo "math3-lean $(edition lean_commit) ($(edition lean_tag)), Lean $(edition lean_toolchain), Mathlib $(edition mathlib_tag)"

if [ "$install" = 1 ]; then
  step "install mhb"
  command -v uv >/dev/null || { echo "ci: uv is not installed; see https://docs.astral.sh/uv/" >&2; exit 1; }
  if [ -n "${MHB_SRC:-}" ]; then
    if [ ! -f "${MHB_SRC}/pyproject.toml" ]; then
      echo "ci: MHB_SRC=${MHB_SRC} is not a checkout of math3-agent (no pyproject.toml)" >&2
      exit 1
    fi
    echo "from the local checkout ${MHB_SRC}"
    uv tool install --force --python "$python_version" "$MHB_SRC"
  else
    url="https://github.com/${agent_repo}"
    if ! git ls-remote --exit-code --tags "$url" "refs/tags/${agent_version}" >/dev/null 2>&1; then
      echo "ci: ${agent_repo} has no tag ${agent_version} yet." >&2
      echo "ci: wait for that release, or set MHB_SRC to a checkout of math3-agent." >&2
      exit 1
    fi
    echo "from ${url} at ${agent_version}"
    uv tool install --force --python "$python_version" "git+${url}@${agent_version}"
  fi
  PATH="$(uv tool dir --bin):${PATH}"
  export PATH
fi

command -v mhb >/dev/null || { echo "ci: mhb is not on PATH" >&2; exit 1; }
mhb --version 2>/dev/null || echo "mhb on PATH: $(command -v mhb)"

step "roadmap.yaml is current"
uv run --no-project --python "$python_version" --with pyyaml python tools/roadmap_export.py check

step "no em dash and no en dash"
en_dash="$(printf '\342\200\223')"
em_dash="$(printf '\342\200\224')"
if git grep -nI -e "$en_dash" -e "$em_dash" -- . ':!LICENSE' ':!LICENSE-CODE'; then
  echo "ci: the lines above have an em dash or an en dash" >&2
  exit 1
fi
echo "none"

step "mhb check"
mhb check

if [ "$build" = 1 ]; then
  step "mhb build --all --draft"
  mhb build --all --draft
fi

printf '\nci: all checks passed\n'
