import json, os, sys
root = sys.argv[1]
os.makedirs(f"{root}/themes", exist_ok=True); os.makedirs(f"{root}/terminal", exist_ok=True)

def tc(scope, fg=None, style=None):
    s = {}
    if fg: s["foreground"] = fg
    if style is not None: s["fontStyle"] = style
    return {"scope": scope, "settings": s}

# Colors from KDE BreezeDark.colors / BreezeLight.colors and Kate's Breeze syntax themes
dark = {
  "schemaVersion": 1, "base": "dark",
  "tokens": {
    "--background": "#202326", "--foreground": "#fcfcfc","--editor-surface": "#141618", "--card": "#292c30",
    "--card-foreground": "#fcfcfc", "--popover": "#292c30", "--popover-foreground": "#fcfcfc",
    "--primary": "#926ee4", "--primary-foreground": "#fcfcfc",
    "--secondary": "#292c30", "--secondary-foreground": "#fcfcfc",
    "--muted": "#1d1f22", "--muted-foreground": "#a1a9b1",
    "--accent": "#483d68", "--accent-foreground": "#fcfcfc",
    "--border": "#3b4045", "--floating-border": "#4d5257", "--menu-separator": "#3b4045",
    "--input": "#141618", "--ring": "#926ee4",
    "--sidebar": "#202326", "--sidebar-foreground": "#fcfcfc", "--sidebar-border": "#3b4045",
    "--sidebar-accent": "#483d68", "--sidebar-accent-foreground": "#fcfcfc",
    "--sidebar-primary": "#926ee4", "--sidebar-primary-foreground": "#fcfcfc", "--sidebar-ring": "#926ee4",
    "--worktree-sidebar": "#202326", "--worktree-sidebar-foreground": "#fcfcfc",
    "--worktree-sidebar-border": "#3b4045", "--worktree-sidebar-accent": "#483d68",
    "--worktree-sidebar-accent-foreground": "#fcfcfc", "--worktree-sidebar-ring": "#926ee4",
    "--tab-bar": "#202326", "--tab-active": "#141618", "--tab-active-foreground": "#fcfcfc",
    "--tab-active-indicator": "#926ee4", "--tab-inactive": "#202326", "--tab-inactive-foreground": "#a1a9b1",
    "--split-divider": "#3b4045", "--split-divider-hover": "#926ee4",
    "--editor-selection": "#926ee466", "--text-link": "#1d99f3",
    "--diff-added": "#27ae60", "--diff-removed": "#da4453",
    "--git-decoration-added": "#27ae60", "--git-decoration-modified": "#f67400",
    "--git-decoration-deleted": "#da4453", "--git-decoration-untracked": "#2ecc71",
    "--git-decoration-renamed": "#1d99f3", "--git-decoration-ignored": "#7f8c8d"
  },
  "tokenColors": [
    tc("comment", "#7a7c7d", "italic"),
    tc(["comment.block.documentation", "comment.line.documentation"], "#a43340"),
    tc(["string", "string.quoted"], "#f44f4f"),
    tc(["string.regexp", "string.template", "constant.character.escape"], "#da4453"),
    tc(["constant.character", "constant.other.symbol"], "#3daee9"),
    tc(["constant.numeric"], "#f67400"),
    tc(["constant.language", "constant", "support.constant"], "#27aeae"),
    tc(["keyword", "storage", "storage.type", "storage.modifier"], "#fcfcfc", "bold"),
    tc(["keyword.control"], "#fdbc4b", "bold"),
    tc(["keyword.operator", "punctuation.accessor"], "#3f8058"),
    tc(["variable", "meta.embedded"], "#cfcfc2"),
    tc(["variable.other.member", "variable.other.property", "variable.parameter"], "#27aeae"),
    tc(["variable.language"], "#27aeae", "italic"),
    tc(["entity.name.function", "support.function", "meta.function-call"], "#8e44ad"),
    tc(["entity.name.type", "entity.name.class", "support.type", "support.class", "entity.other.inherited-class"], "#2980b9"),
    tc(["keyword.control.import", "entity.name.import", "meta.preprocessor", "keyword.control.directive"], "#27ae60"),
    tc(["entity.name.tag"], "#2980b9"),
    tc(["entity.other.attribute-name", "support.type.property-name"], "#27aeae"),
    tc(["storage.type.annotation", "entity.name.function.decorator", "meta.decorator"], "#3f8058"),
    tc(["invalid", "message.error"], "#da4453"),
    tc("markup.heading", "#3daee9", "bold"),
    tc(["markup.bold", "markup.strong"], None, "bold"),
    tc(["markup.italic", "emphasis"], None, "italic"),
    tc("markup.underline", None, "underline"),
    tc(["markup.underline.link", "string.other.link"], "#1d99f3"),
    tc("markup.quote", "#7a7c7d", "italic"),
    tc(["markup.inline.raw", "markup.fenced_code"], "#27aeae"),
    tc("markup.inserted", "#27ae60"), tc("markup.changed", "#f67400"), tc("markup.deleted", "#da4453"),
    tc("punctuation.definition.markdown", "#7a7c7d"),
  ]
}

light = {
  "schemaVersion": 1, "base": "light",
  "tokens": {
    "--background": "#eff0f1", "--foreground": "#232629","--editor-surface": "#ffffff", "--card": "#fcfcfc",
    "--card-foreground": "#232629", "--popover": "#ffffff", "--popover-foreground": "#232629",
    "--primary": "#926ee4", "--primary-foreground": "#ffffff",
    "--secondary": "#fcfcfc", "--secondary-foreground": "#232629",
    "--muted": "#e3e5e7", "--muted-foreground": "#707d8a",
    "--accent": "#ded4f7", "--accent-foreground": "#232629",
    "--border": "#bcc0c3", "--floating-border": "#a8acb0", "--menu-separator": "#d1d5d9",
    "--input": "#ffffff", "--ring": "#926ee4",
    "--sidebar": "#eff0f1", "--sidebar-foreground": "#232629", "--sidebar-border": "#bcc0c3",
    "--sidebar-accent": "#ded4f7", "--sidebar-accent-foreground": "#232629",
    "--sidebar-primary": "#926ee4", "--sidebar-primary-foreground": "#ffffff", "--sidebar-ring": "#926ee4",
    "--worktree-sidebar": "#eff0f1", "--worktree-sidebar-foreground": "#232629",
    "--worktree-sidebar-border": "#bcc0c3", "--worktree-sidebar-accent": "#ded4f7",
    "--worktree-sidebar-accent-foreground": "#232629", "--worktree-sidebar-ring": "#926ee4",
    "--tab-bar": "#eff0f1", "--tab-active": "#ffffff", "--tab-active-foreground": "#232629",
    "--tab-active-indicator": "#926ee4", "--tab-inactive": "#eff0f1", "--tab-inactive-foreground": "#707d8a",
    "--split-divider": "#bcc0c3", "--split-divider-hover": "#926ee4",
    "--editor-selection": "#926ee455", "--text-link": "#2980b9",
    "--diff-added": "#27ae60", "--diff-removed": "#da4453",
    "--git-decoration-added": "#27ae60", "--git-decoration-modified": "#f67400",
    "--git-decoration-deleted": "#da4453", "--git-decoration-untracked": "#27ae60",
    "--git-decoration-renamed": "#2980b9", "--git-decoration-ignored": "#a0a5a9"
  },
  "tokenColors": [
    tc("comment", "#898887", "italic"),
    tc(["comment.block.documentation", "comment.line.documentation"], "#607880"),
    tc(["string", "string.quoted"], "#bf0303"),
    tc(["string.regexp", "string.template", "constant.character.escape"], "#ff5500"),
    tc(["constant.character", "constant.other.symbol"], "#924c9d"),
    tc(["constant.numeric"], "#b08000"),
    tc(["constant.language", "constant", "support.constant"], "#aa5500"),
    tc(["keyword", "storage", "storage.type", "storage.modifier"], "#1f1c1b", "bold"),
    tc(["keyword.control"], "#1f1c1b", "bold"),
    tc(["keyword.operator", "punctuation.accessor"], "#ca60ca"),
    tc(["variable", "meta.embedded"], "#1f1c1b"),
    tc(["variable.other.member", "variable.other.property", "variable.parameter"], "#0057ae"),
    tc(["variable.language"], "#0057ae", "italic"),
    tc(["entity.name.function", "support.function", "meta.function-call"], "#644a9b"),
    tc(["entity.name.type", "entity.name.class", "support.type", "support.class", "entity.other.inherited-class"], "#0057ae"),
    tc(["keyword.control.import", "entity.name.import", "meta.preprocessor", "keyword.control.directive"], "#006e28"),
    tc(["entity.name.tag"], "#0057ae"),
    tc(["entity.other.attribute-name", "support.type.property-name"], "#644a9b"),
    tc(["storage.type.annotation", "entity.name.function.decorator", "meta.decorator"], "#ca60ca"),
    tc(["invalid", "message.error"], "#bf0303"),
    tc("markup.heading", "#2980b9", "bold"),
    tc(["markup.bold", "markup.strong"], None, "bold"),
    tc(["markup.italic", "emphasis"], None, "italic"),
    tc("markup.underline", None, "underline"),
    tc(["markup.underline.link", "string.other.link"], "#2980b9"),
    tc("markup.quote", "#898887", "italic"),
    tc(["markup.inline.raw", "markup.fenced_code"], "#006e28"),
    tc("markup.inserted", "#27ae60"), tc("markup.changed", "#f67400"), tc("markup.deleted", "#da4453"),
    tc("punctuation.definition.markdown", "#898887"),
  ]
}

# Konsole "Breeze" colorscheme
ansi = {"black": "#232627", "red": "#ed1515", "green": "#11d116", "yellow": "#f67400",
        "blue": "#1d99f3", "magenta": "#9b59b6", "cyan": "#1abc9c", "white": "#fcfcfc",
        "brightBlack": "#7f8c8d", "brightRed": "#c0392b", "brightGreen": "#1cdc9a",
        "brightYellow": "#fdbc4b", "brightBlue": "#3daee9", "brightMagenta": "#8e44ad",
        "brightCyan": "#16a085", "brightWhite": "#ffffff"}
term_dark = {"schemaVersion": 1, "mode": "dark", "terminal": {
    "foreground": "#fcfcfc", "background": "#232627", "cursor": "#fcfcfc",
    "selectionBackground": "#4f4373", **ansi}}
term_light = {"schemaVersion": 1, "mode": "light", "terminal": {
    "foreground": "#232629", "background": "#ffffff", "cursor": "#232629",
    "selectionBackground": "#d9ccf6", **ansi,
    "yellow": "#c45b00", "white": "#bdc3c7", "brightYellow": "#b08000",
    "brightGreen": "#16a085", "brightWhite": "#7f8c8d"}}

manifest = {
  "manifestVersion": 2, "id": "orca-breeze-theme", "publisher": "anettwax",
  "name": "Breeze for Orca", "version": "1.0.0", "execution": "data",
  "description": "KDE Plasma Breeze Dark and Breeze Light app themes with matching code and terminal colors.",
  "license": "MIT", "repository": "https://github.com/Anettwax/orca-breeze-theme",
  "engines": {"orca": ">=1.4.245"},
  "contributes": {
    "themes": [{"id": "breeze-dark", "title": "Breeze Dark", "path": "themes/breeze-dark.json"},
               {"id": "breeze-light", "title": "Breeze Light", "path": "themes/breeze-light.json"}],
    "terminalThemes": [{"id": "breeze-dark", "title": "Breeze Dark", "path": "terminal/breeze-dark.json"},
                       {"id": "breeze-light", "title": "Breeze Light", "path": "terminal/breeze-light.json"}]},
  "capabilities": []}

for path, obj in [("orca-plugin.json", manifest), ("themes/breeze-dark.json", dark),
                  ("themes/breeze-light.json", light), ("terminal/breeze-dark.json", term_dark),
                  ("terminal/breeze-light.json", term_light)]:
    with open(f"{root}/{path}", "w", newline="\n") as f:
        json.dump(obj, f, indent=2); f.write("\n")
