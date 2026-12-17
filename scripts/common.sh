set -euo pipefail
fail() { echo "$*" >&2; exit 1; }
root=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd -P)
data=${XDG_DATA_HOME:-$HOME/.local/share}
[[ $data == /* ]] || fail "Use um caminho XDG absoluto."
base=$data/aurorae
dest=$base/themes/TilingInk
[[ $(realpath -m -- "$dest") == "$(realpath -ms -- "$dest")" ]] || fail "Caminho com link simbólico."
validate() { python3 "$root/tests/validate_theme.py" "$1"; }
