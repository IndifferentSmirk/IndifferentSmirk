#!/usr/bin/env python3
"""Generate compact dual-theme (dark & light) minimalist terminal SVGs for Sandro.Z."""

from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
ASSETS.mkdir(parents=True, exist_ok=True)

THEMES = {
    "dark": {
        "bg": "#0d1117",
        "surface": "#161b22",
        "border": "#30363d",
        "divider": "#21262d",
        "text": "#e6edf3",
        "muted": "#8b949e",
        "dots": "#484f58",
        "key": "#ffa657",
        "value": "#a5d6ff",
        "accent": "#58a6ff",
        "green": "#3fb950",
        "yellow": "#d29922",
        "red": "#f85149",
        "chip_frame": "#8b949e",
        "chip_core": "#58a6ff",
        "chip_title": "#e6edf3",
        "chip_sub": "#3fb950",
        "wave_clk": "#58a6ff",
        "wave_ack": "#3fb950",
        "swatch": ["#21262d", "#f85149", "#3fb950", "#d29922", "#58a6ff", "#bc8cff", "#39c5cf", "#e6edf3"],
    },
    "light": {
        "bg": "#ffffff",
        "surface": "#f6f8fa",
        "border": "#d0d7de",
        "divider": "#e5e9ef",
        "text": "#1f2328",
        "muted": "#656d76",
        "dots": "#b6bec7",
        "key": "#bc4c00",
        "value": "#0550ae",
        "accent": "#0969da",
        "green": "#1a7f37",
        "yellow": "#9a6700",
        "red": "#cf222e",
        "chip_frame": "#656d76",
        "chip_core": "#0969da",
        "chip_title": "#1f2328",
        "chip_sub": "#1a7f37",
        "wave_clk": "#0969da",
        "wave_ack": "#1a7f37",
        "swatch": ["#1f2328", "#cf222e", "#1a7f37", "#9a6700", "#0969da", "#8250df", "#1b7c83", "#d0d7de"],
    },
}

LINE_WIDTH = 60
RIGHT_X = 356


def kv_tspan(y: int, key: str, value: str, x: int = RIGHT_X) -> str:
    prefix = f". {key}:"
    dots_count = max(2, LINE_WIDTH - len(prefix) - len(value) - 2)
    dots = "." * dots_count
    return (
        f'<tspan x="{x}" y="{y}" class="dots">. </tspan>'
        f'<tspan class="key">{escape(key)}</tspan>'
        f'<tspan class="text">:</tspan>'
        f'<tspan class="dots"> {dots} </tspan>'
        f'<tspan class="val">{escape(value)}</tspan>'
    )


def build_terminal_svg(mode: str) -> str:
    c = THEMES[mode]

    right_lines = [
        (
            f'<tspan x="{RIGHT_X}" y="86" class="accent bold">sandro.z</tspan>'
            f'<tspan class="muted">@</tspan>'
            f'<tspan class="green bold">IndifferentSmirk</tspan>'
        ),
        f'<tspan x="{RIGHT_X}" y="108" class="dots">{"─" * LINE_WIDTH}</tspan>',
        kv_tspan(138, "Handle", "Sandro.Z"),
        kv_tspan(166, "Interests", "Systems, Computer Arch & OS"),
        kv_tspan(194, "Exploring", "C, C++, Verilog, Python"),
        kv_tspan(222, "Tools", "Linux, macOS, Git, Neovim"),
        kv_tspan(250, "Status", "Curious & always learning"),
        kv_tspan(278, "Note", "Keep it simple."),
    ]

    ascii_chip = [
        (78,  "       │   │   │   │   │   │       ", "chip-frame"),
        (96,  "     ┌─┴───┴───┴───┴───┴───┴─┐     ", "chip-frame"),
        (114, "   ──┤ ╔═══════════════════╗ ├──   ", "chip-core"),
        (132, "   ──┤ ║                   ║ ├──   ", "chip-core"),
        (150, "   ──┤ ║     SANDRO.Z      ║ ├──   ", "chip-title"),
        (168, "   ──┤ ║   ─────────────   ║ ├──   ", "chip-frame"),
        (186, "   ──┤ ║   ~ / localhost   ║ ├──   ", "chip-sub"),
        (204, "   ──┤ ║                   ║ ├──   ", "chip-core"),
        (222, "   ──┤ ╚═══════════════════╝ ├──   ", "chip-core"),
        (240, "     └─┬───┬───┬───┬───┬───┬─┘     ", "chip-frame"),
        (258, "       │   │   │   │   │   │       ", "chip-frame"),
    ]

    chip_tspans = []
    for y, line, cls in ascii_chip:
        if "SANDRO.Z" in line:
            chip_tspans.append(
                f'<tspan x="32" y="{y}" class="chip-core">   ──┤ ║     </tspan>'
                f'<tspan class="chip-title bold">SANDRO.Z</tspan>'
                f'<tspan class="chip-core">      ║ ├──   </tspan>'
            )
        elif "~ / localhost" in line:
            chip_tspans.append(
                f'<tspan x="32" y="{y}" class="chip-core">   ──┤ ║   </tspan>'
                f'<tspan class="chip-sub">~ / localhost</tspan>'
                f'<tspan class="chip-core">   ║ ├──   </tspan>'
            )
        elif "─────" in line:
            chip_tspans.append(
                f'<tspan x="32" y="{y}" class="chip-core">   ──┤ ║   </tspan>'
                f'<tspan class="dots">─────────────</tspan>'
                f'<tspan class="chip-core">   ║ ├──   </tspan>'
            )
        else:
            chip_tspans.append(f'<tspan x="32" y="{y}" class="{cls}">{escape(line)}</tspan>')

    clk_path = (
        "M90 288 L102 288 L102 278 L114 278 L114 288 L126 288 L126 278 L138 278 "
        "L138 288 L150 288 L150 278 L162 278 L162 288 L174 288 L174 278 L186 278 "
        "L186 288 L198 288 L198 278 L210 278 L210 288 L222 288 L222 278 L234 278 "
        "L234 288 L246 288 L246 278 L258 278 L258 288 L270 288 L270 278 L282 278 "
        "L282 288 L294 288"
    )

    swatches = []
    for idx, col in enumerate(c["swatch"]):
        sx = 44 + idx * 31
        swatches.append(f'<rect x="{sx}" y="302" width="24" height="11" rx="2.5" fill="{col}"/>')

    return f"""<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="900" height="378" viewBox="0 0 900 378" role="img" aria-label="Sandro.Z minimalist terminal profile">
  <style>
    text {{
      font-family: ui-monospace, 'SFMono-Regular', 'JetBrains Mono', 'Fira Code', Consolas, 'Liberation Mono', Menlo, monospace;
      font-size: 13px;
    }}
    .title {{ font-size: 12px; fill: {c["muted"]}; }}
    .bold {{ font-weight: 700; }}
    .text {{ fill: {c["text"]}; }}
    .muted {{ fill: {c["muted"]}; }}
    .dots {{ fill: {c["dots"]}; }}
    .key {{ fill: {c["key"]}; font-weight: 600; }}
    .val {{ fill: {c["value"]}; }}
    .accent {{ fill: {c["accent"]}; }}
    .green {{ fill: {c["green"]}; }}
    .chip-frame {{ fill: {c["chip_frame"]}; }}
    .chip-core {{ fill: {c["chip_core"]}; }}
    .chip-title {{ fill: {c["chip_title"]}; }}
    .chip-sub {{ fill: {c["chip_sub"]}; }}
    .wave-label {{ font-size: 11px; fill: {c["muted"]}; font-weight: 600; }}
    .prompt {{ font-size: 12.5px; }}
    text, tspan {{ white-space: pre; }}
    @keyframes blink {{
      0%, 49% {{ opacity: 1; }}
      50%, 100% {{ opacity: 0; }}
    }}
    .cursor {{ animation: blink 1.15s steps(1) infinite; }}
  </style>

  <!-- Outer window -->
  <rect x="1" y="1" width="898" height="376" rx="12" fill="{c["bg"]}" stroke="{c["border"]}" stroke-width="1.5"/>

  <!-- Title bar -->
  <path d="M13 1.75 H887 A11.25 11.25 0 0 1 898.25 13 V36 H1.75 V13 A11.25 11.25 0 0 1 13 1.75 Z" fill="{c["surface"]}"/>
  <line x1="1" y1="36" x2="899" y2="36" stroke="{c["border"]}" stroke-width="1"/>
  <circle cx="22" cy="19" r="5.5" fill="{c["red"]}" opacity="0.88"/>
  <circle cx="41" cy="19" r="5.5" fill="{c["yellow"]}" opacity="0.88"/>
  <circle cx="60" cy="19" r="5.5" fill="{c["green"]}" opacity="0.88"/>
  <text x="450" y="23" text-anchor="middle" class="title">sandro.z@localhost: ~</text>

  <!-- Left pane: Minimalist chip ASCII -->
  <text xml:space="preserve">
    {"".join(chip_tspans)}
  </text>

  <!-- Subtle clock signal -->
  <text x="44" y="287" class="wave-label">CLK</text>
  <path d="{clk_path}" fill="none" stroke="{c["wave_clk"]}" stroke-width="1.5" stroke-linecap="square" stroke-linejoin="miter"/>

  <!-- Neofetch color swatches -->
  {"".join(swatches)}

  <!-- Subtle vertical divider -->
  <line x1="332" y1="58" x2="332" y2="316" stroke="{c["divider"]}" stroke-width="1.2" stroke-dasharray="4 4"/>

  <!-- Right pane: Minimalist info -->
  <text xml:space="preserve">
    {"".join(right_lines)}
  </text>

  <!-- Bottom prompt bar -->
  <line x1="1" y1="334" x2="899" y2="334" stroke="{c["border"]}" stroke-width="1"/>
  <path d="M1.75 334.5 H898.25 V365 A11.25 11.25 0 0 1 887 376.25 H13 A11.25 11.25 0 0 1 1.75 365 Z" fill="{c["surface"]}"/>
  <text x="22" y="359" class="prompt" xml:space="preserve"><tspan class="green bold">sandro.z</tspan><tspan class="muted">:</tspan><tspan class="accent bold">~</tspan><tspan class="muted">$ </tspan><tspan class="text">echo &quot;still learning...&quot;</tspan></text>
  <rect x="304" y="347" width="8" height="15" rx="1.5" fill="{c["green"]}" class="cursor"/>
  <text x="876" y="359" text-anchor="end" class="prompt"><tspan class="muted">[ </tspan><tspan class="green bold">0x00</tspan><tspan class="muted"> ]</tspan></text>
</svg>
"""


def main() -> None:
    for mode in ("dark", "light"):
        (ASSETS / f"terminal-{mode}.svg").write_text(build_terminal_svg(mode), encoding="utf-8")
    print("Generated compact dual-theme SVGs in", ASSETS)


if __name__ == "__main__":
    main()
