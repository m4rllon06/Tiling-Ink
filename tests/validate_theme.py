#!/usr/bin/env python3
import configparser
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

def check(ok, message):
    if not ok:
        raise ValueError(message)

def config(path):
    cfg = configparser.ConfigParser(interpolation=None)
    cfg.optionxform = str
    with path.open(encoding="utf-8") as f:
        cfg.read_file(f)
    return cfg

def validate(folder):
    check(folder.name == "TilingInk" and not folder.is_symlink(), "Diretório inválido")
    files = {"metadata.desktop", folder.name + "rc", "decoration.svg"}
    check({p.name for p in folder.iterdir()} == files, "Arquivos ausentes ou extras")
    for name in files:
        p = folder / name
        check(p.is_file() and not p.is_symlink(), f"Arquivo inseguro: {p}")
    meta = config(folder / "metadata.desktop")["Desktop Entry"]
    check(meta["Name"] == "Tiling Ink" and meta["X-KDE-PluginInfo-Name"] == folder.name,
          "Identidade inconsistente")
    check(meta["Comment"] and meta["X-KDE-PluginInfo-Version"], "Metadados incompletos")
    rc = config(folder / (folder.name + "rc"))
    for key in ("ActiveTextColor", "InactiveTextColor"):
        rgba = list(map(int, rc["General"][key].split(",")))
        check(len(rgba) == 4 and rgba[-1] == 255 and all(0 <= v <= 255 for v in rgba), key)
    layout = rc["Layout"]
    check(layout.getint("TitleHeight", 0) > 0, "Altura inválida")
    xml = (folder / "decoration.svg").read_text(encoding="utf-8")
    check("<!" not in xml and "<?" not in xml, "Declaração XML não permitida")
    root = ET.fromstring(xml)
    ns = "{http://www.w3.org/2000/svg}"
    check(root.tag == ns+"svg" and set(root.attrib) == {"width","height","viewBox"}, "Raiz SVG inválida")
    rects = {}
    for r in root:
        check(r.tag == ns+"rect" and not len(r) and set(r.attrib) == {"id","x","y","width","height","fill"},
              "Somente retângulos simples são permitidos")
        name = r.attrib["id"]
        check(name not in rects and re.fullmatch("#[0-9a-fA-F]{6}", r.attrib["fill"]), name)
        w,h = (int(r.attrib[k]) for k in ("width","height"))
        check(w > 0 and h > 0, name)
        rects[name] = w,h
    expected = set()
    for state in ("", "-inactive"):
        for row in ("top","","bottom"):
            for col in ("left","","right"):
                name = "decoration"+state+"-"+(row+col or "center")
                expected.add(name)
                w,h = rects[name]
                if col:
                    check(w == int(layout["Border"+col.title()]), name)
                if row:
                    check(h == int(layout["TitleEdgeTop" if row=="top" else "BorderBottom"]), name)
        expected.add("decoration-maximized"+state+"-center")
    check(expected == rects.keys(), "Regiões SVG incorretas")

if __name__ == "__main__":
    try:
        validate(Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/"themes/TilingInk")
    except (OSError, ValueError, KeyError, configparser.Error, ET.ParseError) as error:
        sys.exit(f"Tema inválido: {error}")
    print("Estrutura de Tiling Ink válida.")
