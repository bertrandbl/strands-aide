"""Ajoute la grille Strands du jour à grids.json.

Seuls le thème (clue) et les lettres (startingBoard) sont gardés :
les solutions du fichier du NYT ne sont jamais lues ni enregistrées.
"""
import json
import re
import sys
import urllib.request
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

GRIDS = Path(__file__).resolve().parent.parent / "grids.json"


def save(grids):
    lines = [json.dumps(g, ensure_ascii=False) for g in grids]
    GRIDS.write_text("[\n" + ",\n".join(lines) + "\n]\n", encoding="utf-8")


def main():
    date = sys.argv[1] if len(sys.argv) > 1 else datetime.now(ZoneInfo("America/Toronto")).strftime("%Y-%m-%d")
    grids = json.loads(GRIDS.read_text(encoding="utf-8"))
    if any(g["date"] == date for g in grids):
        print(f"{date} : déjà présente")
        save(grids)
        return

    url = f"https://www.nytimes.com/svc/strands/v2/{date}.json"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        data = json.load(r)

    rows = data["startingBoard"]
    clue = data["clue"]
    if len(rows) != 8 or not all(re.fullmatch("[A-Z]{6}", row) for row in rows):
        sys.exit(f"{date} : grille inattendue")
    theme = clue.strip().replace("...", "…")

    grids.append({"date": date, "theme": theme, "rows": rows})
    grids.sort(key=lambda g: g["date"])
    save(grids)
    print(f"{date} : ajoutée ({theme})")


if __name__ == "__main__":
    main()
