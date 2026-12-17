#!/usr/bin/env bash
source "$(dirname -- "$0")/common.sh" || exit 1
update=no
kde=no
for arg in "$@"; do
    case "$arg" in
        --update) update=yes ;;
        --kde) kde=yes ;;
        *) fail "Uso: $0 [--update] [--kde]" ;;
    esac
done
src=$root/themes/TilingInk
validate "$src"
mkdir -p -- "$base/themes"
stage=$(mktemp -d "$base/.install.XXXXXXXX")
trap 'rm -rf -- "$stage"' EXIT
cp -R -- "$src" "$stage/TilingInk"
if [[ $kde == yes ]]; then
    python3 "$root/scripts/kde_colors.py" "$stage/TilingInk"
fi
validate "$stage/TilingInk"
backup=
if [[ -e $dest ]]; then
    [[ $update == yes ]] || fail "Já instalado. Use --update para atualizar com backup."
    validate "$dest"
    backup=$(mktemp -d "$base/backup.XXXXXXXX")
    mv -T -- "$dest" "$backup/TilingInk"
    echo "Backup em $backup/TilingInk"
fi
if ! mv -T -- "$stage/TilingInk" "$dest"; then
    if [[ -n ${backup:-} && ! -e $dest ]]; then mv -T -- "$backup/TilingInk" "$dest"; fi
    fail "Falha ao instalar."
fi
echo "Instalado em $dest. Selecione Tiling Ink nas Configurações do sistema."
