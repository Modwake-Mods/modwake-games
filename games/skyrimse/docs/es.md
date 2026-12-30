# Mods en Skyrim Special Edition

## Antes de empezar

1. Abre el juego una vez desde su propio launcher. Así crea los ajustes y la lista de plugins.
2. Instala **SKSE64**, que piden muchos mods.
3. Instala tus mods, revisa el orden en **Plugins** y pulsa **Jugar**.

## SKSE64

Cada versión del juego necesita su propia versión de SKSE64. Para ver la tuya, haz clic derecho en `SkyrimSE.exe`, Propiedades, Detalles.

- **1.5.97** es la Special Edition antigua.
- **1.6 o posterior** es la actualización Anniversary Edition.
- La versión de GOG tiene la suya aparte.

Los mods con plugins de SKSE (`.dll`) también dependen de la versión del juego. Muchos necesitan **Address Library for SKSE Plugins**, en la edición que corresponda a tu juego.

SKSE64 solo funciona si el juego se abre con él: elige **SKSE64** en la flecha junto a **Jugar**.

## Plugins

Los archivos `.esp`, `.esm` y `.esl` se activan en **Plugins**. Si dos cambian lo mismo, gana el que carga último. **Ordenar** propone un orden con las reglas de LOOT.

Ese orden no es la prioridad de mods, que decide qué texturas y modelos se usan.

## Actualizaciones del juego

Una actualización de Steam puede romper SKSE64 y sus mods. En Steam, configura el juego para que solo se actualice al iniciarlo, y ábrelo desde Modwake.

## Si algo falla

- **Se cierra antes del menú:** a un plugin le falta un master, o un mod de SKSE es para otra versión.
- **Texturas moradas:** faltan las texturas del mod. Reinstálalo.
- **No quites mods de scripts a mitad de partida:** pueden dañar el guardado.
