"""Andrew6rant-style profile banner: LED matrix + neofetch panel. Pedro-style cards."""
from __future__ import annotations

import urllib.request
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent
CARDS = ROOT / "cards"
CARDS.mkdir(exist_ok=True)

AVATAR_URL = "https://avatars.githubusercontent.com/u/199760059?v=4&s=460"
AVATAR_PATH = ROOT / "avatar.jpg"

# Banner
W, H = 985, 530
COLS, ROWS = 48, 56
CELL = 5.35
DOT_R = 1.75
MX, MY = 28, 28
MW = round(COLS * CELL, 1)
MH = round(ROWS * CELL, 1)
PX = 360  # panel text x (matches Andrew)

SITE = "https://kriidevx.vercel.app"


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


def pad_dots(key: str, value: str, total: int = 52) -> str:
    """Andrew-style dotted leaders between key and value."""
    used = len(key) + len(value)
    n = max(2, total - used)
    return f"{key}{'.' * n}{value}"


THEME = {
    "dark": {
        "bg": "#161b22",
        "ink": "#c9d1d9",
        "key": "#ffa657",
        "value": "#a5d6ff",
        "cc": "#616e7f",
        "add": "#3fb950",
        "del": "#f85149",
        "matrix_bg": "#0d1117",
        "frame": "#30363d",
        "floor": 0.11,
        "card_bg": "#0d1117",
        "card_panel": "#161b22",
        "hair": "#30363d",
        "muted": "#8b949e",
        "title": "#e6edf3",
        "blue": "#58a6ff",
        "green": "#3fb950",
    },
    "light": {
        "bg": "#f6f8fa",
        "ink": "#1f2328",
        "key": "#953800",
        "value": "#0550ae",
        "cc": "#656d76",
        "add": "#1a7f37",
        "del": "#cf222e",
        "matrix_bg": "#1f2328",
        "frame": "#d0d7de",
        "floor": 0.08,
        "card_bg": "#ffffff",
        "card_panel": "#ffffff",
        "hair": "#d0d7de",
        "muted": "#656d76",
        "title": "#1f2328",
        "blue": "#0969da",
        "green": "#1a7f37",
    },
}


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


def kv(t: dict, y: int, key: str, value: str, width: int = 54) -> str:
    """One neofetch row as tspans."""
    dots_n = max(2, width - len(key) - len(value))
    return (
        f'<tspan x="{PX}" y="{y}" class="cc">. </tspan>'
        f'<tspan class="key">{esc(key)}</tspan>'
        f'<tspan class="cc">: {"." * dots_n} </tspan>'
        f'<tspan class="value">{esc(value)}</tspan>'
    )


def esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def banner(mode: str, img: Image.Image) -> str:
    t = THEME[mode]
    css = """
@font-face {
  src: local('Consolas'), local('Consolas Bold');
  font-family: 'ConsolasFallback';
  font-display: swap;
  size-adjust: 109%;
}
.key { fill: KEY; }
.value { fill: VALUE; }
.cc { fill: CC; }
.add { fill: ADD; }
text, tspan { white-space: pre; }
""".replace("KEY", t["key"]).replace("VALUE", t["value"]).replace("CC", t["cc"]).replace("ADD", t["add"])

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

    # Right panel — Andrew neofetch layout
    rows = []
    y = 30
    rows.append(
        f'<tspan x="{PX}" y="{y}" fill="{t["ink"]}">kruthi@krishna</tspan>'
        f'<tspan fill="{t["cc"]}"> ————————————————————————</tspan>'
    )
    y = 54
    for key, val, w in [
        ("Role", "systems / applied-AI engineer", 52),
        ("Host", "RVCE Bengaluru · ISE · 20", 52),
        ("Focus", "retrieval · FreeRTOS · GGUF · forensics", 52),
        ("Kernel", "eval-first · race-safe SQL · on-device", 52),
    ]:
        rows.append(kv(t, y, key, val, w))
        y += 22

    y += 8
    rows.append(
        f'<tspan x="{PX}" y="{y}" fill="{t["ink"]}">- Stack </tspan>'
        f'<tspan fill="{t["cc"]}">—————————————————————————————</tspan>'
    )
    y += 24
    for key, val, w in [
        ("Languages", "TypeScript, Python, C++, Dart, SQL", 52),
        ("Systems", "Next.js, pgvector, PyTorch, llama.cpp", 52),
        ("Embedded", "ESP32 FreeRTOS, StereoSGBM, RANSAC", 52),
        ("AI", "RRF · Multi-Krum · Mel-Δ² · wav2vec", 52),
    ]:
        rows.append(kv(t, y, key, val, w))
        y += 22

    y += 8
    rows.append(
        f'<tspan x="{PX}" y="{y}" fill="{t["ink"]}">- Proof </tspan>'
        f'<tspan fill="{t["cc"]}">—————————————————————————————</tspan>'
    )
    y += 24
    for key, val, w in [
        ("Samsung", "Solve for Tomorrow #2 / 39,000+", 52),
        ("DeepMind", "Hackathon Top 10 · FEM-NET", 52),
        ("Vision2047", "Top 10 · VoiceGuard-AI", 52),
        ("Patents", "2 (ENCOREGY filed · StepSense pending)", 52),
    ]:
        rows.append(kv(t, y, key, val, w))
        y += 22

    y += 8
    rows.append(
        f'<tspan x="{PX}" y="{y}" fill="{t["ink"]}">- Contact </tspan>'
        f'<tspan fill="{t["cc"]}">———————————————————————————</tspan>'
    )
    y += 24
    for key, val, w in [
        ("Portfolio", "kriidevx.vercel.app", 52),
        ("GitHub", "github.com/kriidevx", 52),
        ("LinkedIn", "kruthi-krishna", 52),
        ("Email", "avkruthikrishna.is24@rvce.edu.in", 52),
    ]:
        rows.append(kv(t, y, key, val, w))
        y += 22

    body = "\n".join(rows)

    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="{W}px" height="{H}px" viewBox="0 0 {W} {H}"
  font-family="ConsolasFallback,Consolas,monospace" font-size="14.5px"
  role="img" aria-label="Kruthi Krishna">
<style>{css}</style>
<rect width="{W}" height="{H}" fill="{t["bg"]}" rx="15"/>
{matrix(img, t)}
<text x="{PX}" y="30" fill="{t["ink"]}">
{body}
</text>
</svg>
'''


def card_systems(mode: str) -> str:
    t = THEME[mode]
    items = [
        ("stepsense-pro", "ESP32 FreeRTOS gait · Samsung #2"),
        ("gaitguard", "FastDTW O(N) · LP B&B >95%"),
        ("mnemo", "99-layer GGUF · Ebbinghaus DAG"),
        ("fem-net", "Multi-Krum FL · DeepMind #10"),
        ("VoiceGuard-AI", "Mel-Δ² CNN · Vision #10"),
        ("algovibe", "5-key judge · 10k builders / 11d"),
    ]
    rows = []
    for i, (name, desc) in enumerate(items):
        y = 48 + i * 28
        rows.append(
            f'<text x="20" y="{y}" fill="{t["blue"]}" font-size="12" font-weight="700">{esc(name)}</text>'
            f'<text x="390" y="{y}" fill="{t["muted"]}" font-size="11.5" text-anchor="end">{esc(desc)}</text>'
        )
    h = 48 + len(items) * 28 + 16
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="410" height="{h}" viewBox="0 0 410 {h}"
  font-family="Consolas,'JetBrains Mono',monospace">
<rect width="410" height="{h}" rx="12" fill="{t["card_panel"]}" stroke="{t["hair"]}"/>
<text x="20" y="28" fill="{t["title"]}" font-size="13" font-weight="700"
  font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif">Flagship systems</text>
{''.join(rows)}
</svg>
'''


def card_langs(mode: str) -> str:
    t = THEME[mode]
    langs = [
        ("TypeScript", 44, "#3178c6"),
        ("Python", 29, "#3572A5"),
        ("SQL / PL/pgSQL", 11, "#336791"),
        ("C++ / FreeRTOS", 9, "#f34b7d"),
        ("Dart", 7, "#00B4AB"),
    ]
    rows = []
    for i, (name, pct, color) in enumerate(langs):
        y = 48 + i * 32
        bw = int(370 * pct / 44)
        rows.append(f'''
  <text x="20" y="{y}" fill="{t["title"]}" font-size="12" font-weight="600">{esc(name)}</text>
  <text x="390" y="{y}" fill="{t["muted"]}" font-size="11" text-anchor="end">{pct}%</text>
  <rect x="20" y="{y + 6}" width="370" height="5" rx="2.5" fill="{t["card_bg"] if mode=="light" else "#21262d"}"/>
  <rect x="20" y="{y + 6}" width="{bw}" height="5" rx="2.5" fill="{color}"/>''')
    h = 48 + len(langs) * 32 + 20
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="410" height="{h}" viewBox="0 0 410 {h}"
  font-family="Consolas,'JetBrains Mono',monospace">
<rect width="410" height="{h}" rx="12" fill="{t["card_panel"]}" stroke="{t["hair"]}"/>
<text x="20" y="28" fill="{t["title"]}" font-size="13" font-weight="700"
  font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif">Languages</text>
{''.join(rows)}
</svg>
'''


def main() -> None:
    img = download_avatar()
    for mode in ("dark", "light"):
        (ROOT / f"{mode}_mode.svg").write_text(banner(mode, img), encoding="utf-8")
        print("banner", mode)
    (CARDS / "systems-dark.svg").write_text(card_systems("dark"), encoding="utf-8")
    (CARDS / "systems-light.svg").write_text(card_systems("light"), encoding="utf-8")
    (CARDS / "languages-dark.svg").write_text(card_langs("dark"), encoding="utf-8")
    (CARDS / "languages-light.svg").write_text(card_langs("light"), encoding="utf-8")
    # remove old noisy cards from being featured
    print("done")


if __name__ == "__main__":
    main()
