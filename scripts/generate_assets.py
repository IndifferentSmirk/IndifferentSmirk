#!/usr/bin/env python3
"""Generate dual-theme (dark & light) geek terminal SVGs for Sandro.Z's GitHub profile."""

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
        "purple": "#bc8cff",
        "cyan": "#39c5cf",
        "chip_frame": "#8b949e",
        "chip_core": "#58a6ff",
        "chip_title": "#e6edf3",
        "chip_sub": "#3fb950",
        "wave_clk": "#58a6ff",
        "wave_rst": "#ffa657",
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
        "purple": "#8250df",
        "cyan": "#1b7c83",
        "chip_frame": "#656d76",
        "chip_core": "#0969da",
        "chip_title": "#1f2328",
        "chip_sub": "#1a7f37",
        "wave_clk": "#0969da",
        "wave_rst": "#bc4c00",
        "wave_ack": "#1a7f37",
        "swatch": ["#1f2328", "#cf222e", "#1a7f37", "#9a6700", "#0969da", "#8250df", "#1b7c83", "#d0d7de"],
    },
}

LINE_WIDTH = 62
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


def section_tspan(y: int, title: str, x: int = RIGHT_X) -> str:
    prefix = f"- {title} "
    rule = "─" * max(2, LINE_WIDTH - len(prefix))
    return (
        f'<tspan x="{x}" y="{y}" class="accent">- {escape(title)}</tspan>'
        f'<tspan class="dots"> {rule}</tspan>'
    )


def build_terminal_svg(mode: str) -> str:
    c = THEMES[mode]

    right_lines = [
        (
            f'<tspan x="{RIGHT_X}" y="76" class="accent bold">sandro.z</tspan>'
            f'<tspan class="muted">@</tspan>'
            f'<tspan class="green bold">IndifferentSmirk</tspan>'
        ),
        f'<tspan x="{RIGHT_X}" y="96" class="dots">{"─" * LINE_WIDTH}</tspan>',
        kv_tspan(120, "Handle", "Sandro.Z"),
        kv_tspan(142, "Focus", "Systems, Computer Arch & Low-Level"),
        kv_tspan(164, "Silicon", "Verilog, RISC-V, Pipelined CPU"),
        kv_tspan(186, "Systems", "C, C++, Assembly, RTOS, Kernel"),
        kv_tspan(208, "Script", "Python, TypeScript, Shell"),
        kv_tspan(230, "Tools", "Linux, macOS, Git, Make, Neovim"),
        kv_tspan(252, "Ethos", "Read the spec. Build from metal."),
        section_tspan(288, "Lab & Craft"),
        kv_tspan(312, "Hardware", "Digital Logic & RTL Simulation"),
        kv_tspan(334, "Runtime", "Kernel Context & Bare-Metal OS"),
        kv_tspan(356, "Workflow", "CLI Tooling & Digital Gardens"),
        kv_tspan(378, "Status", "Chasing cycles, shipping code"),
        kv_tspan(400, "Uptime", "GitHub since 2024"),
    ]

    ascii_chip = [
        (78,  "       │   │   │   │   │   │       ", "chip-frame"),
        (96,  "     ┌─┴───┴───┴───┴───┴───┴─┐     ", "chip-frame"),
        (114, "   ──┤ ╔═══════════════════╗ ├──   ", "chip-core"),
        (132, "   ──┤ ║                   ║ ├──   ", "chip-core"),
        (150, "   ──┤ ║     SANDRO.Z      ║ ├──   ", "chip-title"),
        (168, "   ──┤ ║   ─────────────   ║ ├──   ", "chip-frame"),
        (186, "   ──┤ ║   RV32 · KERNEL   ║ ├──   ", "chip-sub"),
        (204, "   ──┤ ║    0x8000_0000    ║ ├──   ", "chip-sub"),
        (222, "   ──┤ ║                   ║ ├──   ", "chip-core"),
        (240, "   ──┤ ╚═══════════════════╝ ├──   ", "chip-core"),
        (258, "     └─┬───┬───┴───┴───┬───┬─┘     ", "chip-frame"),
        (276, "       │   │   │   │   │   │       ", "chip-frame"),
    ]
    # Keep bottom pins symmetric
    ascii_chip[10] = (258, "     └─┬───┬───┬───┬───┬───┬─┘     ", "chip-frame")

    chip_tspans = []
    for y, line, cls in ascii_chip:
        if "SANDRO.Z" in line:
            chip_tspans.append(
                f'<tspan x="32" y="{y}" class="chip-core">   ──┤ ║     </tspan>'
                f'<tspan class="chip-title bold">SANDRO.Z</tspan>'
                f'<tspan class="chip-core">      ║ ├──   </tspan>'
            )
        elif "RV32 · KERNEL" in line:
            chip_tspans.append(
                f'<tspan x="32" y="{y}" class="chip-core">   ──┤ ║   </tspan>'
                f'<tspan class="chip-sub">RV32 · KERNEL</tspan>'
                f'<tspan class="chip-core">   ║ ├──   </tspan>'
            )
        elif "0x8000_0000" in line:
            chip_tspans.append(
                f'<tspan x="32" y="{y}" class="chip-core">   ──┤ ║    </tspan>'
                f'<tspan class="muted">0x8000_0000</tspan>'
                f'<tspan class="chip-core">    ║ ├──   </tspan>'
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
        "M90 318 L102 318 L102 306 L114 306 L114 318 L126 318 L126 306 L138 306 "
        "L138 318 L150 318 L150 306 L162 306 L162 318 L174 318 L174 306 L186 306 "
        "L186 318 L198 318 L198 306 L210 306 L210 318 L222 318 L222 306 L234 306 "
        "L234 318 L246 318 L246 306 L258 306 L258 318 L270 318 L270 306 L282 306 "
        "L282 318 L294 318"
    )
    rst_path = "M90 330 L126 330 L126 342 L294 342"
    ack_path = "M90 366 L150 366 L150 354 L198 354 L198 366 L246 366 L246 354 L282 354 L282 366 L294 366"

    swatches = []
    for idx, col in enumerate(c["swatch"]):
        sx = 44 + idx * 31
        swatches.append(f'<rect x="{sx}" y="388" width="24" height="12" rx="2.5" fill="{col}"/>')

    return f"""<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="900" height="466" viewBox="0 0 900 466" role="img" aria-label="Sandro.Z terminal profile card">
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
  <rect x="1" y="1" width="898" height="464" rx="12" fill="{c["bg"]}" stroke="{c["border"]}" stroke-width="1.5"/>

  <!-- Title bar -->
  <path d="M13 1.75 H887 A11.25 11.25 0 0 1 898.25 13 V36 H1.75 V13 A11.25 11.25 0 0 1 13 1.75 Z" fill="{c["surface"]}"/>
  <line x1="1" y1="36" x2="899" y2="36" stroke="{c["border"]}" stroke-width="1"/>
  <circle cx="22" cy="19" r="5.5" fill="{c["red"]}" opacity="0.88"/>
  <circle cx="41" cy="19" r="5.5" fill="{c["yellow"]}" opacity="0.88"/>
  <circle cx="60" cy="19" r="5.5" fill="{c["green"]}" opacity="0.88"/>
  <text x="450" y="23" text-anchor="middle" class="title">sandro.z@silicon: ~ — fastfetch</text>

  <!-- Left pane: Silicon die ASCII -->
  <text xml:space="preserve">
    {"".join(chip_tspans)}
  </text>

  <!-- Digital logic timing trace -->
  <text x="44" y="317" class="wave-label">CLK</text>
  <path d="{clk_path}" fill="none" stroke="{c["wave_clk"]}" stroke-width="1.6" stroke-linecap="square" stroke-linejoin="miter"/>

  <text x="44" y="341" class="wave-label">RST</text>
  <path d="{rst_path}" fill="none" stroke="{c["wave_rst"]}" stroke-width="1.6" stroke-linecap="square" stroke-linejoin="miter"/>

  <text x="44" y="365" class="wave-label">ACK</text>
  <path d="{ack_path}" fill="none" stroke="{c["wave_ack"]}" stroke-width="1.6" stroke-linecap="square" stroke-linejoin="miter"/>

  <!-- Neofetch color swatches -->
  {"".join(swatches)}

  <!-- Subtle vertical divider -->
  <line x1="332" y1="56" x2="332" y2="404" stroke="{c["divider"]}" stroke-width="1.2" stroke-dasharray="4 4"/>

  <!-- Right pane: Neofetch info -->
  <text xml:space="preserve">
    {"".join(right_lines)}
  </text>

  <!-- Bottom prompt bar -->
  <line x1="1" y1="422" x2="899" y2="422" stroke="{c["border"]}" stroke-width="1"/>
  <path d="M1.75 422.5 H898.25 V453 A11.25 11.25 0 0 1 887 464.25 H13 A11.25 11.25 0 0 1 1.75 453 Z" fill="{c["surface"]}"/>
  <text x="22" y="447" class="prompt" xml:space="preserve"><tspan class="green bold">sandro.z</tspan><tspan class="muted">:</tspan><tspan class="accent bold">~</tspan><tspan class="muted">$ </tspan><tspan class="text">./boot --arch=rv32 --mode=bare-metal</tspan></text>
  <rect x="396" y="435" width="8" height="15" rx="1.5" fill="{c["green"]}" class="cursor"/>
  <text x="876" y="447" text-anchor="end" class="prompt"><tspan class="muted">[ </tspan><tspan class="green bold">ONLINE</tspan><tspan class="muted"> · 0x00 ]</tspan></text>
</svg>
"""


def build_stack_svg(mode: str) -> str:
    c = THEMES[mode]
    layers = [
        ("00 // SILICON", "Hardware & RTL", ["Verilog · Digital Logic", "RISC-V · CPU Pipelines", "RTL Simulation"], c["key"]),
        ("01 // KERNEL", "Bare-Metal & OS", ["C · Assembly · Linker", "RTOS · Context Switch", "Memory & Interrupts"], c["green"]),
        ("02 // SYSTEMS", "Native & Runtime", ["C++ · POSIX · Linux", "Makefiles · Toolchains", "Performance Profiling"], c["accent"]),
        ("03 // CRAFT", "Scripts & Tooling", ["Python · TypeScript", "Shell · CLI Automation", "Digital Gardens"], c["purple"]),
    ]

    cards = []
    card_w = 213
    gap = 16
    start_x = 1
    for i, (code, title, bullets, accent_col) in enumerate(layers):
        x = start_x + i * (card_w + gap)
        b_svg = "\n".join(
            f'    <text x="{x + 15}" y="{98 + j * 21}" class="item"><tspan class="bullet">› </tspan>{escape(b)}</text>'
            for j, b in enumerate(bullets)
        )
        cards.append(f"""  <g>
    <rect x="{x}" y="28" width="{card_w}" height="136" rx="10" fill="{c["surface"]}" stroke="{c["border"]}" stroke-width="1.2"/>
    <rect x="{x + 15}" y="42" width="38" height="3" rx="1.5" fill="{accent_col}"/>
    <text x="{x + 15}" y="61" class="code" fill="{accent_col}">{escape(code)}</text>
    <text x="{x + 15}" y="79" class="head">{escape(title)}</text>
{b_svg}
  </g>""")

    return f"""<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="900" height="172" viewBox="0 0 900 172" role="img" aria-label="Sandro.Z vertical computing stack">
  <style>
    text {{
      font-family: ui-monospace, 'SFMono-Regular', 'JetBrains Mono', 'Fira Code', Consolas, 'Liberation Mono', Menlo, monospace;
    }}
    .caption {{ font-size: 11px; fill: {c["muted"]}; letter-spacing: 1.4px; font-weight: 600; }}
    .code {{ font-size: 11px; font-weight: 700; letter-spacing: 0.6px; }}
    .head {{ font-size: 13.5px; font-weight: 700; fill: {c["text"]}; }}
    .item {{ font-size: 11.5px; fill: {c["muted"]}; }}
    .bullet {{ fill: {c["dots"]}; }}
  </style>
  <text x="4" y="16" class="caption">ARCHITECTURE STACK  //  FROM GATES TO USERSPACE</text>
{"".join(cards)}
</svg>
"""


def main() -> None:
    for mode in ("dark", "light"):
        (ASSETS / f"terminal-{mode}.svg").write_text(build_terminal_svg(mode), encoding="utf-8")
        (ASSETS / f"stack-{mode}.svg").write_text(build_stack_svg(mode), encoding="utf-8")
    print("Generated dual-theme SVG assets in", ASSETS)


if __name__ == "__main__":
    main()
