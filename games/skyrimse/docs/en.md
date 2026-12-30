# Modding Skyrim Special Edition

## Before you start

1. Start the game once from its own launcher. It creates the settings and the plugin list.
2. Install **SKSE64**, which many mods need.
3. Install your mods, check the order in **Plugins** and press **Play**.

## SKSE64

Each game version needs its own SKSE64 build. To see yours, right-click `SkyrimSE.exe`, then Properties, Details.

- **1.5.97** is the old Special Edition.
- **1.6 or newer** is the Anniversary Edition update.
- The GOG version has a separate build.

Mods with SKSE plugins (`.dll`) also depend on the game version. Many need **Address Library for SKSE Plugins**, in the edition that matches your game.

SKSE64 only works if the game starts through it: choose **SKSE64** in the arrow next to **Play**.

## Plugins

`.esp`, `.esm` and `.esl` files must be turned on in **Plugins**. If two of them change the same thing, the one loaded last wins. **Sort** proposes an order with LOOT's rules.

This order is separate from mod priority, which decides whose textures and meshes are used.

## Game updates

A Steam update can break SKSE64 and its mods. In Steam, set the game to update only when you launch it, and start it from Modwake.

## If something fails

- **Closes before the menu:** a plugin is missing a master, or an SKSE mod is for another version.
- **Purple textures:** the mod's textures are missing. Reinstall it.
- **Do not remove script mods in the middle of a game:** they can damage the save.
