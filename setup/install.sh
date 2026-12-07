#!/usr/bin/env bash
# One command on a Mac (or Linux): sets up everything the kit needs, then runs kit.py install.
#   bash setup/install.sh              # asks before each install
#   bash setup/install.sh --yes        # no questions (kit.py flags pass straight through)
#   bash setup/install.sh --dry-run --yes   # show the plan, change nothing
# Safe to rerun: every step checks first and only does what is missing.
set -euo pipefail
KIT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

brew_env() {
  for b in /opt/homebrew/bin/brew /usr/local/bin/brew; do
    if [ -x "$b" ]; then eval "$("$b" shellenv)"; return 0; fi
  done
  return 1
}

if [ "$(uname -s)" = "Darwin" ]; then
  if ! xcode-select -p >/dev/null 2>&1; then
    echo "The Xcode Command Line Tools are needed (git, compilers). A dialog opens now:"
    echo "finish it, then run this script again."
    xcode-select --install || true
    exit 1
  fi
  if ! command -v brew >/dev/null 2>&1 && ! brew_env; then
    echo "Installing Homebrew (it asks for your Mac login password once)..."
    /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
    brew_env
  fi
  # New terminals must find brew too (kit.py also re-orders PATH in ~/.zprofile).
  if ! grep -qs 'brew shellenv' "$HOME/.zprofile"; then
    printf '\neval "$(%s shellenv)"\n' "$(command -v brew)" >> "$HOME/.zprofile"
  fi
  brew list --versions python@3.13 >/dev/null 2>&1 || brew install python@3.13
  PY="$(brew --prefix python@3.13)/bin/python3.13"
else
  PY="$(command -v python3 || true)"
  [ -n "$PY" ] || { echo "Install Python 3.11+ first (your package manager), then rerun."; exit 1; }
fi

exec "$PY" "$KIT/setup/kit.py" install "$@"
