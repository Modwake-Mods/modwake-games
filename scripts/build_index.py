"""Builds index.json from games/<id>/plugin.toml.

Run from the repository root:  python scripts/build_index.py
Modwake reads index.json, downloads the files listed for a game and refuses
any file whose SHA-256 does not match, so run this after every change.
"""

import hashlib
import json
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GAMES = ROOT / "games"
# Files that never go to users.
SKIP = {".DS_Store", "Thumbs.db", "desktop.ini"}


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as file:
        for block in iter(lambda: file.read(1 << 16), b""):
            digest.update(block)
    return digest.hexdigest()


def entry(folder: Path) -> dict:
    manifest = tomllib.loads((folder / "plugin.toml").read_text(encoding="utf-8"))
    game = manifest["game"]
    if game["id"] != folder.name:
        sys.exit(f"{folder}: game.id {game['id']!r} must match the folder name")
    stores = manifest.get("stores", {})
    media = manifest.get("media", {})
    files = []
    for path in sorted(p for p in folder.rglob("*") if p.is_file() and p.name not in SKIP):
        files.append({
            "path": path.relative_to(folder).as_posix(),
            "sha256": sha256(path),
            "size": path.stat().st_size,
        })
    return {
        "id": game["id"],
        "name": game["name"],
        "version": game.get("version", "0.0.0"),
        "publisher": game.get("publisher"),
        "category": game.get("category"),
        "icon": media.get("icon"),
        "cover": media.get("library") or media.get("header"),
        "stores": {
            "steam": stores.get("steam") or game.get("steam_app_id"),
            "epic": stores.get("epic"),
            "gog": stores.get("gog"),
            "ubisoft": stores.get("ubisoft"),
            "paths": stores.get("paths", []),
        },
        "required_files": manifest.get("launch", {}).get("required_files", []),
        # Empty: every operating system.
        "platforms": game.get("platforms", []),
        "files": files,
    }


def main() -> None:
    games = [entry(folder) for folder in sorted(GAMES.iterdir()) if (folder / "plugin.toml").is_file()]
    games.sort(key=lambda game: game["name"].lower())
    index = {"schema": 1, "games": games}
    (ROOT / "index.json").write_text(json.dumps(index, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"index.json: {len(games)} games")


if __name__ == "__main__":
    main()
