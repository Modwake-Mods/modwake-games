# Modding Cyberpunk 2077

## Before you start

1. Start the game once without mods and reach the main menu.
2. Open **Tools** and install the frameworks. Most mods need at least one.
3. Install your mods and press **Play**.

## Frameworks

| Tool | What it is for |
| --- | --- |
| Cyber Engine Tweaks | Lua mods and the in-game console |
| RED4ext | Native plugins. ArchiveXL, TweakXL and Codeware need it |
| redscript | Script mods (`.reds`) |
| ArchiveXL | New clothes, items and assets |
| TweakXL | Changes to the game's data |
| Codeware | A library used by many script mods |

Cyber Engine Tweaks asks for a key the first time the game starts. That key opens its overlay.

## REDmods

Mods with an `info.json` are REDmods. They need the free **REDmod** DLC, from Steam, GOG or Epic.

1. After adding or removing one, run **REDmod** in **Tools**.
2. In the arrow next to **Play**, choose **With REDmods**.

## After a game update

Frameworks are made for one game version. If the game closes on startup after a patch, turn them off and wait for their updates.

## If something fails

- **The game does not start:** turn off the frameworks, then turn them on one by one.
- **A mod does nothing:** check on its page which frameworks it needs.
- **RED4ext or Cyber Engine Tweaks do not load:** install the latest Microsoft Visual C++ Redistributable (x64).
