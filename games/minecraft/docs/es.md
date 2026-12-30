# Mods en Minecraft

Para **Java Edition**. Bedrock Edition no es compatible.

## Antes de empezar

1. Crea una **instancia**: una carpeta de juego aparte, con sus mods, mundos y ajustes.
2. Elige su versión de Minecraft y su **cargador de mods**.
3. Añade mods desde **Explorar**. Muestra los que sirven para tu instancia.

## Cargadores

Un mod solo funciona con el cargador y la versión de Minecraft para los que se hizo.

| Cargador | Qué ejecuta |
| --- | --- |
| Fabric | Mods de Fabric. Casi todos necesitan **Fabric API** |
| Quilt | Mods de Quilt y la mayoría de los de Fabric |
| NeoForge | Mods de NeoForge |
| Forge | Mods de Forge |

**Forge y NeoForge no son lo mismo.** Desde Minecraft 1.20.2, sus mods no son intercambiables.

## Modpacks

Los modpacks de Modrinth (`.mrpack`) se instalan en una instancia nueva, con su versión y su cargador. Para abrirlos con doble clic, actívalo en **Administrar juego**, **Asociaciones de archivos**.

## Instancias de otros launchers

Modwake encuentra las instancias de CurseForge, Prism Launcher y Modrinth App. Juégalas desde su propio launcher.

## Si algo falla

- **"Missing mods" o "requires…":** falta una biblioteca, o es para otra versión.
- **Se cierra al abrir:** el archivo `latest.log`, en la carpeta `logs` de la instancia, suele nombrar el mod.
- **No abras un mundo en una versión anterior:** puede dañarse. Copia antes la carpeta `saves`.
