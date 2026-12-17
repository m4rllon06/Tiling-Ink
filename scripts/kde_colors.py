"""Aplica a paleta do KDE à cópia temporária do instalador."""
import re
import subprocess
import sys
from pathlib import Path


def read(group, key):
    return subprocess.check_output(
        ["kreadconfig6", "--file", "kdeglobals", "--group", group, "--key", key],
        text=True,
    ).strip()


def rgb(value):
    parts = value.split(",")
    if len(parts) not in (3, 4) or not all(s.isdigit() and int(s) <= 255 for s in parts):
        sys.exit(f"Cor do KDE ausente ou inválida: {value!r}. Instale sem --kde para usar cinza escuro e azul.")
    return tuple(map(int, parts[:3]))


def mix(a, b, percent):
    return tuple(round(x + (y - x) * percent / 100) for x, y in zip(a, b))


def hexcolor(color):
    return "#%02X%02X%02X" % color


folder = Path(sys.argv[1])
bg = rgb(read("Colors:Window", "BackgroundNormal"))
fg = rgb(read("Colors:Window", "ForegroundNormal"))
accent = read("General", "AccentColor")
if not accent or accent.endswith(",0") and accent.count(",") == 3:
    accent = read("Colors:Selection", "BackgroundNormal")
border = rgb(accent)
svg = folder / "decoration.svg"


def paint(match):
    name = match[1]
    center = name.endswith("-center")
    color = bg if center else border
    if "-inactive-" in name:
        color = tuple(b + max(-4, min(4, f - b)) for b, f in zip(bg, fg)) if center else mix(border, bg, 24)
    return match[0][:-7] + hexcolor(color)


svg.write_text(re.sub(r'id="([^"]+)"[^>]*?fill="#[a-fA-F0-9]{6}', paint, svg.read_text()))
rc = folder / "TilingInkrc"
config = rc.read_text()
for key, color in [("ActiveTextColor", fg), ("InactiveTextColor", mix(fg, bg, 14))]:
    config = re.sub(f"^{key}=.*$", f"{key}=" + ",".join(map(str, color)) + ",255",
                    config, flags=re.MULTILINE)
rc.write_text(config)
print(f"KDE — barra {hexcolor(bg)}, texto {hexcolor(fg)}, borda {hexcolor(border)}")
