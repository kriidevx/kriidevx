"""Cracked profile banner: LED matrix + measurable wins."""
from __future__ import annotations

import urllib.request
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent
CARDS = ROOT / "cards"
CARDS.mkdir(exist_ok=True)

AVATAR_URL = "https://avatars.githubusercontent.com/u/199760059?v=4&s=460"
AVATAR_PATH = ROOT / "avatar.jpg"

W, H = 985, 530
COLS, ROWS = 48, 56
CELL = 5.35
DOT_R = 1.75
MX, MY = 28, 28
MW = round(COLS * CELL, 1)
MH = round(ROWS * CELL, 1)
PX = 355


def download_avatar() -> Image.Image:
    if not AVATAR_PATH.exists():
        urllib.request.urlretrieve(AVATAR_URL, AVATAR_PATH)
    img = Image.open(AVATAR_PATH).convert("RGB")
    side = min(img.size)
    left = (img.width - side) // 2
    top = (img.height - side) // 2
    img = img.crop((left, top, left + side, top + side))
    return img.resize((COLS, ROWS), Image.Resampling.LANCZOS)


def rgb_hex(r: int, g: int, b: int) -> str:
    return f"#{r:02x}{g:02x}{b:02x}"


def lum(r: int, g: int, b: int) -> float:
    return (0.2126 * r + 0.7152 * g + 0.0722 * b) / 255.0


THEME = {
    "dark": {
        "bg": "#161b22",
        "ink": "#e6edf3",
        "key": "#ffa657",
        "value": "#a5d6ff",
        "cc": "#6e7681",
        "add": "#3fb950",
        "muted": "#8b949e",
        "matrix_bg": "#0d1117",
        "frame": "#30363d",
        "floor": 0.11,
        "card_panel": "#0d1117",
        "hair": "#30363d",
        "title": "#e6edf3",
        "blue": "#58a6ff",
        "metric": "#3fb950",
    },
    "light": {
        "bg": "#ffffff",
        "ink": "#1f2328",
        "key": "#953800",
        "value": "#0550ae",
        "cc": "#656d76",
        "add": "#1a7f37",
        "muted": "#656d76",
        "matrix_bg": "#1f2328",
        "frame": "#d0d7de",
        "floor": 0.08,
        "card_panel": "#f6f8fa",
        "hair": "#d0d7de",
        "title": "#1f2328",
        "blue": "#0969da",
        "metric": "#1a7f37",
    },
}


def esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def matrix(img: Image.Image, t: dict) -> str:
    px = img.load()
    lines = [
        f'<rect x="{MX - 8}" y="{MY - 8}" width="{MW + 16}" height="{MH + 16}" '
        f'rx="14" fill="{t["matrix_bg"]}" stroke="{t["frame"]}" stroke-width="1"/>',
        '<g id="led">',
    ]
    for r in range(ROWS):
        for c in range(COLS):
            R, G, B = px[c, r]
            L = lum(R, G, B)
            if L < t["floor"]:
                continue
            if t is THEME["dark"]:
                R = min(255, int(R * 1.06 + 6))
                G = min(255, int(G * 1.06 + 6))
                B = min(255, int(B * 1.06 + 6))
            cx = round(MX + c * CELL + CELL / 2, 2)
            cy = round(MY + r * CELL + CELL / 2, 2)
            delay = round(c * 0.05, 3)
            base = round(0.42 + 0.58 * L, 3)
            w = (c % 24) + 1
            lines.append(
                f'<circle class="w{w}" style="animation-delay:{delay}s;--base:{base}" '
                f'cx="{cx}" cy="{cy}" r="{DOT_R}" fill="{rgb_hex(R,G,B)}" opacity="{base}"/>'
            )
    lines.append("</g>")
    return "\n".join(lines)


def banner(mode: str, img: Image.Image) -> str:
    t = THEME[mode]
    css = f"""
@font-face {{
  src: local('Consolas'), local('Consolas Bold');
  font-family: 'ConsolasFallback';
  font-display: swap;
  size-adjust: 105%;
}}
.metric {{ fill: {t["metric"]}; font-weight: 700; }}
.note {{ fill: {t["muted"]}; }}
text, tspan {{ white-space: pre; }}
"""
    for i in range(1, 25):
        css += f".w{i}{{animation:wave 3.1s ease-in-out infinite}}\n"
    css += """
@keyframes wave{
  0%,100%{opacity:calc(var(--base,.75)*.5)}
  40%{opacity:calc(var(--base,.75)*1.05)}
  70%{opacity:calc(var(--base,.75)*.78)}
}
@media (prefers-reduced-motion:reduce){
  [class^=w]{animation:none!important;opacity:var(--base,.85)!important}
}
"""

    wins = [
        ("#2 / 39,000+", "Samsung Solve for Tomorrow nationwide"),
        ("DeepMind Top 10", "FEM-NET Multi-Krum clinical FL"),
        ("Vision 2047 #10", "VoiceGuard Mel-\u03942 CNN \u00b7 94% <100ms"),
        ("10,000+ / 11 days", "Tech4Bharat builders \u00b7 AlgoVibe judge"),
        ("99-layer GGUF", "on-device Qwen \u00b7 Ebbinghaus DAG <5ms"),
        (">95% pruned", "LP Branch-and-Bound \u00b7 FastDTW O(N)"),
        ("2 patents", "ENCOREGY filed \u00b7 StepSense pending"),
        ("0.83+ ROC AUC", "Byzantine-resilient federated ML"),
    ]

    lines = []
    lines.append(
        f'<tspan x="{PX}" y="42" fill="{t["ink"]}" font-size="22" font-weight="800" '
        f"font-family=\"-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif\">"
        f"Hi, I'm Kruthi Krishna.</tspan>"
    )
    lines.append(
        f'<tspan x="{PX}" y="72" fill="{t["key"]}" font-size="13" font-weight="700">'
        f"systems / applied-AI \u00b7 20 \u00b7 RVCE</tspan>"
    )
    lines.append(
        f'<tspan x="{PX}" y="102" fill="{t["muted"]}" font-size="13.5" '
        f"font-family=\"-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif\">"
        f"I make retrieval deterministic, FreeRTOS race-free,</tspan>"
    )
    lines.append(
        f'<tspan x="{PX}" y="122" fill="{t["muted"]}" font-size="13.5" '
        f"font-family=\"-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif\">"
        f"GGUF stay on-device, and forensics survive WhatsApp.</tspan>"
    )
    lines.append(
        f'<tspan x="{PX}" y="152" fill="{t["ink"]}" font-size="13" font-weight="600" '
        f"font-family=\"-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif\">"
        f"Eval first. Kernels over prompts. I just love technology.</tspan>"
    )
    lines.append(
        f'<tspan x="{PX}" y="186" fill="{t["cc"]}" font-size="11" font-weight="700" '
        f'letter-spacing="1.5">MEASURABLE WINS</tspan>'
    )

    y = 214
    for metric, note in wins:
        lines.append(
            f'<tspan x="{PX}" y="{y}" class="metric" font-size="13.5">{esc(metric)}</tspan>'
            f'<tspan dx="16" class="note" font-size="12.5">{esc(note)}</tspan>'
        )
        y += 26

    lines.append(
        f'<tspan x="{PX}" y="448" fill="{t["value"]}" font-size="12">'
        f"kriidevx.vercel.app  \u00b7  github.com/kriidevx</tspan>"
    )
    lines.append(
        f'<tspan x="{PX}" y="478" fill="{t["add"]}" font-size="12" font-weight="700">'
        f"Dual patent inventor \u00b7 YC SUS \u00b7 ICMR FIW co-author</tspan>"
    )

    body = "\n".join(lines)
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="{W}px" height="{H}px" viewBox="0 0 {W} {H}"
  font-family="ConsolasFallback,Consolas,monospace" font-size="14px"
  role="img" aria-label="Kruthi Krishna">
<style>{css}</style>
<rect width="{W}" height="{H}" fill="{t["bg"]}" rx="15"/>
{matrix(img, t)}
<text x="{PX}" y="42">
{body}
</text>
</svg>
'''


def card_wins(mode: str) -> str:
    t = THEME[mode]
    wins = [
        ("#2 / 39k", "Samsung Solve"),
        ("Top 10", "DeepMind"),
        ("Top 10", "Vision 2047"),
        ("10k / 11d", "Tech4Bharat"),
        ("99L", "on-device GGUF"),
        (">95%", "LP B&B pruned"),
    ]
    cells = []
    for i, (m, n) in enumerate(wins):
        col, rowi = i % 3, i // 3
        x, y = 16 + col * 126, 44 + rowi * 70
        cells.append(f'''
  <g transform="translate({x},{y})">
    <rect width="118" height="60" rx="10" fill="{t["card_panel"]}" stroke="{t["hair"]}"/>
    <text x="10" y="26" fill="{t["metric"]}" font-size="15" font-weight="800">{esc(m)}</text>
    <text x="10" y="46" fill="{t["muted"]}" font-size="11">{esc(n)}</text>
  </g>''')
    bg = "#ffffff" if mode == "light" else "#161b22"
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="410" height="198" viewBox="0 0 410 198"
  font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif">
<rect width="410" height="198" rx="12" fill="{bg}" stroke="{t["hair"]}"/>
<text x="16" y="28" fill="{t["title"]}" font-size="13" font-weight="700">Proof</text>
{''.join(cells)}
</svg>
'''


def card_systems(mode: str) -> str:
    t = THEME[mode]
    items = [
        ("stepsense-pro", "ESP32 FreeRTOS \u00b7 Samsung #2"),
        ("mnemo", "99-layer GGUF \u00b7 <5ms DAG"),
        ("fem-net", "Multi-Krum FL \u00b7 DeepMind #10"),
        ("VoiceGuard-AI", "Mel-\u03942 \u00b7 Vision #10"),
        ("gaitguard", "FastDTW O(N) \u00b7 >95% prune"),
        ("algovibe", "5-key judge \u00b7 10k builders"),
    ]
    rows = []
    for i, (name, desc) in enumerate(items):
        y = 48 + i * 26
        rows.append(
            f'<text x="18" y="{y}" fill="{t["blue"]}" font-size="12" font-weight="700" '
            f'font-family="Consolas,monospace">{esc(name)}</text>'
            f'<text x="392" y="{y}" fill="{t["muted"]}" font-size="11.5" text-anchor="end">{esc(desc)}</text>'
        )
    h = 48 + len(items) * 26 + 14
    bg = "#ffffff" if mode == "light" else "#161b22"
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="410" height="{h}" viewBox="0 0 410 {h}">
<rect width="410" height="{h}" rx="12" fill="{bg}" stroke="{t["hair"]}"/>
<text x="18" y="28" fill="{t["title"]}" font-size="13" font-weight="700"
  font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif">Systems</text>
{''.join(rows)}
</svg>
'''


def main() -> None:
    img = download_avatar()
    for mode in ("dark", "light"):
        (ROOT / f"{mode}_mode.svg").write_text(banner(mode, img), encoding="utf-8")
        (CARDS / f"proof-{mode}.svg").write_text(card_wins(mode), encoding="utf-8")
        (CARDS / f"systems-{mode}.svg").write_text(card_systems(mode), encoding="utf-8")
        print("ok", mode)


if __name__ == "__main__":
    main()
