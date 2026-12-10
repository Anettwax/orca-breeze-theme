# Breeze for Orca

KDE Plasma Breeze themes for the [Orca](https://github.com/stablyai/orca) agentic coding IDE.

The plugin adds 20 app themes and two terminal themes:

- **Breeze Dark** - app colors from Plasma `BreezeDark.colors`, code colors from the Kate Breeze Dark syntax theme.
- **Breeze Light** - app colors from Plasma `BreezeLight.colors`, code colors from the Kate Breeze Light syntax theme.
- **Breeze Dark terminal** - the Konsole built-in Breeze color scheme.
- **Breeze Light terminal** - the Konsole Breeze ANSI colors, with darker yellow and white for a light background.

Each app theme comes in the 10 accent colors of Plasma System Settings > Colors:
pink, red, orange, yellow, green, teal, blue, violet, purple and gray.
Blue is the Breeze default and has the plain name, for example **Breeze Dark**.
The other accents have the color in the name, for example **Breeze Dark (Purple)**.

The terminal themes do not use the accent, like Konsole.
The plugin is content only. It runs no code.

## Install

1. Install the plugin:

   ```
   orca plugin install Anettwax/orca-breeze-theme
   ```

   Orca installs the newest version tag.
   To get a later version, run `orca plugin update --all`.

2. In the Orca settings, select the app theme with your Plasma accent, for example **Breeze Dark (Purple)**.
3. Select **Breeze Dark** or **Breeze Light** as the terminal theme.

To work on the themes, clone this repository and load the folder as a development plugin:

```
orca plugin dev load /path/to/orca-breeze-theme
```

## Change the colors

`gen_breeze.py` writes `orca-plugin.json`, `themes/*.json` and `terminal/*.json`.
Edit the colors in the script, then run it from the repository root:

```
python3 gen_breeze.py .
orca plugin validate .
```

To add an accent, add a line to `ACCENTS` in the script.
The script makes the tints and picks white or dark text for each accent.

## License

MIT
