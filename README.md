# Modwake games

Game plugins for [Modwake](https://github.com/martin-amaro/modwake). Modwake's **Add game** page lists the games of this repository, and Modwake can find them on the user's computer and add them by itself.

## Layout

```
index.json                  generated: the list Modwake reads
games/<id>/plugin.toml      the plugin (docs/plugins.md in the Modwake repo)
games/<id>/main.rhai        optional script
games/<id>/media/           icon, library, header, banner, logo
scripts/build_index.py      rebuilds index.json
```

- The folder name is the plugin's `game.id`.
- Tools that can be downloaded go in `[tools.download]` of the plugin, not in this repository. Modwake downloads them when the game is added.

## Adding or changing a game

1. Edit or add `games/<id>/`.
2. Run `python scripts/build_index.py`.
3. Commit `index.json` together with the change.

`index.json` lists every file with its SHA-256 and size. Modwake refuses a file that does not match, so a game whose index was not rebuilt cannot be installed.

## License

GPL-3.0-or-later, like Modwake.
