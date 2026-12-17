#!/usr/bin/env bash
set -euo pipefail
root=$(cd "$(dirname "$0")/.." && pwd)
tmp=$(mktemp -d)
trap 'rm -rf -- "$tmp"' EXIT
export HOME="$tmp" XDG_DATA_HOME="$tmp/meus dados" XDG_CONFIG_HOME="$tmp/config" XDG_CONFIG_DIRS="$tmp/config"
mkdir "$XDG_CONFIG_HOME"
cd "$tmp"
install=$root/scripts/install.sh
remove=$root/scripts/uninstall.sh
base=$XDG_DATA_HOME/aurorae
dest=$base/themes/TilingInk
reject() { if "$@"; then echo "Sucesso inesperado: $*" >&2; exit 1; fi; }
"$install"
grep -q 'id="decoration-center".*fill="#161616"' "$dest/decoration.svg"
grep -q 'id="decoration-maximized-inactive-center".*fill="#1A1A1A"' "$dest/decoration.svg"
reject "$install"
"$install" --update
diff -r "$dest" "$base"/backup.*/TilingInk
printf '[org.kde.kdecoration2]\ntheme=__aurorae__svg__TilingInk\n' > "$XDG_CONFIG_HOME/kwinrc"
reject "$remove" <<< REMOVER
echo '[org.kde.kdecoration2]' > "$XDG_CONFIG_HOME/kwinrc"
reject "$remove" <<< cancelar
"$remove" <<< REMOVER
[[ ! -e $dest ]]
ln -s "$base"/backup.*/TilingInk "$dest"
reject "$remove" <<< REMOVER
reject "$install" --update
test -f "$dest/decoration.svg"
unlink "$dest"
cat > "$XDG_CONFIG_HOME/kdeglobals" <<'COLORS'
[Colors:Window]
BackgroundNormal=22,22,22
ForegroundNormal=252,252,252
[General]
AccentColor=132,182,245
COLORS
"$install" --kde
grep -q 'id="decoration-top".*fill="#84B6F5"' "$dest/decoration.svg"
grep -q 'id="decoration-maximized-center".*fill="#161616"' "$dest/decoration.svg"
grep -q 'id="decoration-inactive-center".*fill="#1A1A1A"' "$dest/decoration.svg"
grep -q '^ActiveTextColor=252,252,252,255$' "$dest/TilingInkrc"
for key in ButtonWidthMenu ButtonWidthAppMenu ExplicitButtonSpacer ButtonSpacing; do
    grep -qx "$key=0" "$dest/TilingInkrc"
done
echo "Ciclo de instalação aprovado."
