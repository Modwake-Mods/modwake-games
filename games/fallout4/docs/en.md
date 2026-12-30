# Modding Fallout 4

## Before you start

1. Start the game once from its own launcher. It creates the settings and the plugin list.
2. Install **F4SE** if your mods need it.
3. Install your mods, check the order in **Plugins** and press **Play**.

## Loose files

Textures and meshes outside a `.ba2` file only load if the game allows it. Turn on **Load loose files** in **Manage game**, **Game settings**. If the game starts crashing, turn it off again.

## F4SE

Each game version needs its own F4SE build. The game has two main ones:

- **1.10.163**, before the Next Gen update.
- **1.10.980 or newer**, after it.

Many F4SE mods exist only for one of them. Check it on the mod's page.

F4SE only works if the game starts through it: choose **F4SE** in the arrow next to **Play**.

## Plugins

`.esp`, `.esm` and `.esl` files must be turned on in **Plugins**. If two of them change the same thing, the one loaded last wins. **Sort** proposes an order with LOOT's rules.

## If something fails

- **Closes before the menu:** a plugin is missing a master, or an F4SE mod is for another version.
- **Invisible or purple objects:** loose files are off, or the mod's files are missing.
- **Do not remove script mods in the middle of a game:** they can damage the save.
