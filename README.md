# Breeze for Orca

KDE Plasma Breeze themes for the [Orca](https://github.com/stablyai/orca) agentic coding IDE.

The plugin adds two app themes and two terminal themes:

- **Breeze Dark** - app colors from Plasma `BreezeDark.colors`, code colors from the Kate Breeze Dark syntax theme.
- **Breeze Light** - app colors from Plasma `BreezeLight.colors`, code colors from the Kate Breeze Light syntax theme.
- **Breeze Dark terminal** - the Konsole built-in Breeze color scheme.
- **Breeze Light terminal** - the Konsole Breeze ANSI colors, with darker yellow and white for a light background.

The accent color is purple (`#926ee4`), not the Breeze default blue (`#3daee9`).
The plugin is content only. It runs no code.

## Install

1. Clone this repository.
2. Load the folder into Orca:

   ```
   orca plugin dev load /path/to/orca-breeze-theme
   ```

3. In the Orca settings, select **Breeze Dark** or **Breeze Light** as the app theme and the terminal theme.

## Change the colors

`gen_breeze.py` writes `orca-plugin.json`, `themes/*.json` and `terminal/*.json`.
Edit the colors in the script, then run it from the repository root:

```
python3 gen_breeze.py .
orca plugin validate .
```

To use a different accent, replace `#926ee4` and its tints (`#483d68`, `#4f4373`, `#ded4f7`, `#d9ccf6`).

## License

MIT
