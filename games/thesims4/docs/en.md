# Modding The Sims 4

## Turn mods on

The game ignores mods until you allow them:

1. Open **Game Options**, **Other**.
2. Turn on **Enable Custom Content and Mods** and **Script Mods Allowed**.
3. Restart the game.

**Every game update turns both off.** Modwake can keep them on: **Manage game**, **Game settings**, **Enable custom content and script mods**.

## Types of files

| File | What it is | Where it goes |
| --- | --- | --- |
| `.package` | Clothes, objects and changes | `Mods` |
| `.ts4script` | Scripts | `Mods`, one folder deep at most |
| `.trayitem`, `.blueprint`, `.householdbinary`… | Lots, rooms and households | `Tray` |

Modwake puts each one in its place. Lots, rooms and households appear in **My Library**. Turn on **Include Custom Content** in its filters to see the ones that use it.

`Resource.cfg` tells the game which folders to read. If it is missing, Modwake creates it.

## After a game update

Script mods are the first to break. Turn them off, check for updates and turn them on again.

## If something fails

- **Nothing loads:** check the two options above.
- **Broken menus or `LastException.txt` files:** a mod is outdated. Turn off half of your mods to find which one, then half of the rest.
- **Before big changes**, copy the `saves` folder, in Documents, Electronic Arts, The Sims 4.
