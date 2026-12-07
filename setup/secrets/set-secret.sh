#!/usr/bin/env bash
# Store one secret in the macOS login Keychain, typed by YOU (hidden input), then validate it.
#   setup/secrets/set-secret.sh ELEVENLABS_API_KEY
#   setup/secrets/set-secret.sh --remove PEXELS_API_KEY
# Names: the "secrets" list in setup/manifest.json. The value never appears on a command line, in a file
# or in a log: `security ... -w` with no value prompts for it. New terminals (and the Claude app after a
# Cmd+Q restart) get it as an env var from the kit block in ~/.zprofile.
# HF_TOKEN set with the Roblox kit (item roblox-gamekit.HF_TOKEN) is read too: no need to set it twice.
set -euo pipefail
KIT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
PREFIX="shorts-kit."

remove=0
if [ "${1:-}" = "--remove" ]; then remove=1; shift; fi
NAME="${1:-}"
NAMES="$(python3 -c 'import json,sys; print(" ".join(json.load(open(sys.argv[1]))["secrets"]))' "$KIT/setup/manifest.json")"
case " $NAMES " in
  *" $NAME "*) ;;
  *) echo "usage: $0 [--remove] NAME   (NAME one of: $NAMES)"; exit 2 ;;
esac

if [ $remove = 1 ]; then
  /usr/bin/security delete-generic-password -a "$USER" -s "$PREFIX$NAME" >/dev/null 2>&1 \
    && echo "$NAME removed from the Keychain." || echo "$NAME was not in the Keychain."
  exit 0
fi

echo "Paste the value for $NAME, press Return, then paste it again (nothing is shown)."
# -U updates an existing item; -w LAST with no value makes security prompt for it (hidden).
/usr/bin/security add-generic-password -U -a "$USER" -s "$PREFIX$NAME" -l "$PREFIX$NAME" -w
echo "Saved. Checking it..."
python3 "$KIT/setup/kit.py" secrets check "$NAME"
echo "Open a new terminal (and quit + reopen the Claude app with Cmd+Q) so programs see it."
