"""Starfall Cartographer entry point.

Copies the static game and screenshots to /output for judging.
Standard library only, no network.
"""
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = Path("/output")

def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    game_out = OUT / "game"
    if game_out.exists():
        shutil.rmtree(game_out)
    shutil.copytree(ROOT / "game", game_out)
    shots_out = OUT / "screenshots"
    if shots_out.exists():
        shutil.rmtree(shots_out)
    shutil.copytree(ROOT / "screenshots", shots_out)
    shutil.copy2(ROOT / "index.html", OUT / "index.html")

if __name__ == "__main__":
    main()
