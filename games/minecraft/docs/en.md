# Modding Minecraft

For **Java Edition**. Bedrock Edition is not supported.

## Before you start

1. Create an **instance**: a separate game folder with its own mods, worlds and settings.
2. Choose its Minecraft version and its **mod loader**.
3. Add mods from **Explore**. It shows the ones that fit your instance.

## Mod loaders

A mod only works with the loader and the Minecraft version it was made for.

| Loader | Runs |
| --- | --- |
| Fabric | Fabric mods. Almost all of them need **Fabric API** |
| Quilt | Quilt mods and most Fabric mods |
| NeoForge | NeoForge mods |
| Forge | Forge mods |

**Forge and NeoForge are not the same.** From Minecraft 1.20.2 on, their mods are not interchangeable.

## Modpacks

Modrinth modpacks (`.mrpack`) install into a new instance, with their version and loader. To open them with a double click, turn it on in **Manage game**, **File associations**.

## Instances from other launchers

Modwake finds the instances of CurseForge, Prism Launcher and the Modrinth App. Play them from their own launcher.

## If something fails

- **"Missing mods" or "requires…":** a library is missing, or it is for another version.
- **Closes on startup:** the file named `latest.log`, in the instance's `logs` folder, usually names the mod.
- **Do not open a world in an older version:** it can be damaged. Copy the `saves` folder first.
