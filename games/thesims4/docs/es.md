# Mods en Los Sims 4

## Activa los mods

El juego ignora los mods hasta que los permites:

1. Abre **Opciones de juego**, **Otros**.
2. Activa el contenido personalizado y los mods, y también los mods con scripts.
3. Reinicia el juego.

**Cada actualización del juego desactiva las dos opciones.** Modwake puede mantenerlas activas: **Administrar juego**, **Ajustes del juego**, **Activar contenido personalizado y mods con scripts**.

## Tipos de archivo

| Archivo | Qué es | Dónde va |
| --- | --- | --- |
| `.package` | Ropa, objetos y cambios | `Mods` |
| `.ts4script` | Scripts | `Mods`, como máximo dentro de una carpeta |
| `.trayitem`, `.blueprint`, `.householdbinary`… | Solares, habitaciones y hogares | `Tray` |

Modwake pone cada uno en su sitio. Los solares, habitaciones y hogares aparecen en **Mi biblioteca**. Para ver los que usan contenido personalizado, actívalo en sus filtros.

`Resource.cfg` indica al juego qué carpetas leer. Si falta, Modwake lo crea.

## Tras una actualización del juego

Los mods con scripts son los primeros en fallar. Desactívalos, busca actualizaciones y vuelve a activarlos.

## Si algo falla

- **No carga nada:** revisa las dos opciones de arriba.
- **Menús rotos o archivos `LastException.txt`:** hay un mod desactualizado. Desactiva la mitad de tus mods para encontrarlo, y luego la mitad del resto.
- **Antes de un cambio grande**, copia la carpeta `saves`, en Documentos, Electronic Arts, Los Sims 4.
