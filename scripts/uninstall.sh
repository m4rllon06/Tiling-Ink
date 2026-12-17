#!/usr/bin/env bash
source "$(dirname -- "$0")/common.sh" || exit 1
validate "$dest"
current=$(kreadconfig6 --file kwinrc --group org.kde.kdecoration2 --key theme)
[[ $current != *TilingInk* ]] || fail "Selecione e aplique outra decoração, como Breeze, antes de remover."
echo "Confirme que já aplicou outra decoração e deseja remover $dest."
read -r -p 'Digite REMOVER para continuar: ' answer || fail "Cancelado."
[[ $answer == REMOVER ]] || fail "Cancelado."
validate "$dest"
rm -- "$dest"/{metadata.desktop,TilingInkrc,decoration.svg}
rmdir -- "$dest"
echo "Tiling Ink removido. Backups preservados."
