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
    "--primary": "ACCENT", "--primary-foreground": "ACCENT_FG",
    "--secondary": "#292c30", "--secondary-foreground": "#fcfcfc",
    "--muted": "#1d1f22", "--muted-foreground": "#a1a9b1",
    "--accent": "ACCENT_BG", "--accent-foreground": "#fcfcfc",
    "--border": "#3b4045", "--floating-border": "#4d5257", "--menu-separator": "#3b4045",
    "--input": "#141618", "--ring": "ACCENT",
    "--sidebar": "#202326", "--sidebar-foreground": "#fcfcfc", "--sidebar-border": "#3b4045",
    "--sidebar-accent": "ACCENT_BG", "--sidebar-accent-foreground": "#fcfcfc",
    "--sidebar-primary": "ACCENT", "--sidebar-primary-foreground": "ACCENT_FG", "--sidebar-ring": "ACCENT",
    "--worktree-sidebar": "#202326", "--worktree-sidebar-foreground": "#fcfcfc",
    "--worktree-sidebar-border": "#3b4045", "--worktree-sidebar-accent": "ACCENT_BG",
    "--worktree-sidebar-accent-foreground": "#fcfcfc", "--worktree-sidebar-ring": "ACCENT",
    "--tab-bar": "#202326", "--tab-active": "#141618", "--tab-active-foreground": "#fcfcfc",
    "--tab-active-indicator": "ACCENT", "--tab-inactive": "#202326", "--tab-inactive-foreground": "#a1a9b1",
    "--split-divider": "#3b4045", "--split-divider-hover": "ACCENT",
    "--editor-selection": "ACCENT_SEL", "--text-link": "#1d99f3",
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
    "--primary": "ACCENT", "--primary-foreground": "ACCENT_FG",
    "--secondary": "#fcfcfc", "--secondary-foreground": "#232629",
    "--muted": "#e3e5e7", "--muted-foreground": "#707d8a",
    "--accent": "ACCENT_BG", "--accent-foreground": "#232629",
    "--border": "#bcc0c3", "--floating-border": "#a8acb0", "--menu-separator": "#d1d5d9",
    "--input": "#ffffff", "--ring": "ACCENT",
    "--sidebar": "#eff0f1", "--sidebar-foreground": "#232629", "--sidebar-border": "#bcc0c3",
    "--sidebar-accent": "ACCENT_BG", "--sidebar-accent-foreground": "#232629",
    "--sidebar-primary": "ACCENT", "--sidebar-primary-foreground": "ACCENT_FG", "--sidebar-ring": "ACCENT",
    "--worktree-sidebar": "#eff0f1", "--worktree-sidebar-foreground": "#232629",
    "--worktree-sidebar-border": "#bcc0c3", "--worktree-sidebar-accent": "ACCENT_BG",
    "--worktree-sidebar-accent-foreground": "#232629", "--worktree-sidebar-ring": "ACCENT",
    "--tab-bar": "#eff0f1", "--tab-active": "#ffffff", "--tab-active-foreground": "#232629",
    "--tab-active-indicator": "ACCENT", "--tab-inactive": "#eff0f1", "--tab-inactive-foreground": "#707d8a",
    "--split-divider": "#bcc0c3", "--split-divider-hover": "ACCENT",
    "--editor-selection": "ACCENT_SEL", "--text-link": "#2980b9",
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
    "selectionBackground": "#4d5257", **ansi}}
term_light = {"schemaVersion": 1, "mode": "light", "terminal": {
    "foreground": "#232629", "background": "#ffffff", "cursor": "#232629",
    "selectionBackground": "#cfd3d6", **ansi,
    "yellow": "#c45b00", "white": "#bdc3c7", "brightYellow": "#b08000",
    "brightGreen": "#16a085", "brightWhite": "#7f8c8d"}}


# Accent colors offered by Plasma System Settings > Colors (kcm_colors), in the same order.
# Blue is the Breeze default and keeps the plain theme name.
ACCENTS = [("pink", "Pink", "#e93a9a"), ("red", "Red", "#e93d58"), ("orange", "Orange", "#e9643a"),
           ("yellow", "Yellow", "#e8cb2d"), ("green", "Green", "#3dd425"), ("teal", "Teal", "#00d3b8"),
           ("blue", None, "#3daee9"), ("violet", "Violet", "#b875dc"), ("purple", "Purple", "#926ee4"),
           ("gray", "Gray", "#686b6f")]

def rgb(h): return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))
def hexc(c): return "#" + "".join(f"{round(x):02x}" for x in c)
def mix(a, b, t): return hexc(x * t + y * (1 - t) for x, y in zip(rgb(a), rgb(b)))
def lum(h):
    c = [x / 255 for x in rgb(h)]
    c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]
def contrast(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)

def fill(obj, vals):
    if isinstance(obj, dict): return {k: fill(v, vals) for k, v in obj.items()}
    if isinstance(obj, list): return [fill(v, vals) for v in obj]
    return vals.get(obj, obj)

modes = [("dark", "Dark", dark, "#202326", "6a", "#fcfcfc"), ("light", "Light", light, "#ffffff", "55", "#ffffff")]
files = [("terminal/breeze-dark.json", term_dark), ("terminal/breeze-light.json", term_light)]
themes = []
for mode, mode_title, base, bg, sel_alpha, light_fg in modes:
    for slug, name, accent in ACCENTS:
        tid = f"breeze-{mode}" + ("" if name is None else f"-{slug}")
        title = f"Breeze {mode_title}" + ("" if name is None else f" ({name})")
        # Breeze puts white text on the accent. Switch to dark text only for pale accents.
        fg = light_fg if contrast(accent, light_fg) >= 2.3 else "#232629"
        vals = {"ACCENT": accent, "ACCENT_FG": fg, "ACCENT_SEL": accent + sel_alpha,
                "ACCENT_BG": mix(accent, bg, 0.35 if mode == "dark" else 0.3)}
        themes.append({"id": tid, "title": title, "path": f"themes/{tid}.json"})
        files.append((f"themes/{tid}.json", fill(base, vals)))

manifest = {
  "manifestVersion": 2, "id": "orca-breeze-theme", "publisher": "anettwax",
  "name": "Breeze for Orca", "version": "1.1.0", "execution": "data",
  "description": "KDE Plasma Breeze Dark and Breeze Light app themes in every Plasma accent color, with matching code and Konsole terminal colors.",
  "license": "MIT", "repository": "https://github.com/Anettwax/orca-breeze-theme",
  "engines": {"orca": ">=1.4.245"},
  "contributes": {
    "themes": themes,
    "terminalThemes": [{"id": "breeze-dark", "title": "Breeze Dark", "path": "terminal/breeze-dark.json"},
                       {"id": "breeze-light", "title": "Breeze Light", "path": "terminal/breeze-light.json"}]},
  "capabilities": []}
files.insert(0, ("orca-plugin.json", manifest))

for path, obj in files:
    with open(f"{root}/{path}", "w", newline="\n") as f:
        json.dump(obj, f, indent=2); f.write("\n")
