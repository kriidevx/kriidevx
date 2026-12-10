"""Generate neat LED-matrix profile banner + compact cards for kriidevx README."""
from __future__ import annotations

import math
import urllib.request
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent
CARDS = ROOT / "cards"
CARDS.mkdir(exist_ok=True)

AVATAR_URL = "https://avatars.githubusercontent.com/u/199760059?v=4&s=460"
AVATAR_PATH = ROOT / "avatar.jpg"

# Banner layout
W, H = 980, 520
MATRIX_X, MATRIX_Y = 36, 36
COLS, ROWS = 52, 58
CELL = 5.4
DOT_R = 1.85
MATRIX_W = round(COLS * CELL, 1)
MATRIX_H = round(ROWS * CELL, 1)
PANEL_X = 360

# Chip catalog (label, color family)
CHIPS = [
    # row colors cycle by family
    ("Multimodal RAG", "blue"),
    ("pgvector HNSW", "blue"),
    ("RRF + Δ_fam", "blue"),
    ("On-Device GGUF", "violet"),
    ("llama.cpp", "violet"),
    ("Ebbinghaus DAG", "violet"),
    ("ESP32 FreeRTOS", "cyan"),
    ("FastDTW O(N)", "cyan"),
    ("LP Branch&Bound", "cyan"),
    ("Multi-Krum L₂²", "cyan"),
    ("StereoSGBM", "amber"),
    ("RANSAC+SVD", "amber"),
    ("wav2vec×DINOv2", "amber"),
    ("Energy OOD", "amber"),
    ("Eval-First", "green"),
    ("Kernels > Prompts", "green"),
    ("Determinism > Vibes", "green"),
    ("Latency-Bounded", "green"),
]

SYSTEMS = [
    ("stepsense-pro", "Dual-core ESP32 FreeRTOS gait telemetry", "Samsung #2", "https://github.com/kriidevx/stepsense-pro"),
    ("gaitguard", "O(N) FastDTW + LP Branch-and-Bound", ">95% pruned", "https://github.com/kriidevx/gaitguard"),
    ("mnemo", "99-layer mobile GGUF + Ebbinghaus DAG", "<5 ms offline", "https://github.com/kriidevx/mnemo"),
    ("fem-net", "Multi-Krum Byzantine FL + PubMed RAG", "DeepMind #10", "https://github.com/kriidevx/fem-net"),
    ("VoiceGuard-AI", "3-ch Mel-Δ² CNN deepfake detector", "Vision #10", "https://github.com/kriidevx/VoiceGuard-AI"),
    ("bharosa-pay", "UPI bipartite mule-ring graph engine", "42 vectors", "https://github.com/kriidevx/bharosa-pay"),
    ("algovibe", "5-key Round-Robin LLM contest judge", "10k builders", "https://github.com/kriidevx/algovibe"),
    ("AccessAI", "StereoSGBM + RANSAC/SVD floor plane", "edge CV", "https://github.com/kriidevx/AccessAI"),
]

LANGS = [
    ("TypeScript", 44.2, "#3178c6"),
    ("Python", 28.6, "#3572A5"),
    ("PL/pgSQL", 11.4, "#336791"),
    ("C++ / FreeRTOS", 8.3, "#f34b7d"),
    ("Dart", 7.5, "#00B4AB"),
]


def download_avatar() -> Image.Image:
    if not AVATAR_PATH.exists():
        urllib.request.urlretrieve(AVATAR_URL, AVATAR_PATH)
    img = Image.open(AVATAR_PATH).convert("RGB")
    # center-crop square
    side = min(img.size)
    left = (img.width - side) // 2
    top = (img.height - side) // 2
    img = img.crop((left, top, left + side, top + side))
    return img.resize((COLS, ROWS), Image.Resampling.LANCZOS)


def rgb_hex(r: int, g: int, b: int) -> str:
    return f"#{r:02x}{g:02x}{b:02x}"


def luminance(r: int, g: int, b: int) -> float:
    return (0.2126 * r + 0.7152 * g + 0.0722 * b) / 255.0


THEME = {
    "dark": {
        "bg": "#0d1117",
        "panel": "#161b22",
        "hair": "#30363d",
        "ink": "#e6edf3",
        "muted": "#8b949e",
        "accent": "#ffa657",
        "blue": "#58a6ff",
        "violet": "#d2a8ff",
        "cyan": "#79c0ff",
        "amber": "#ffa657",
        "green": "#3fb950",
        "chip_bg": "#0d1117",
        "frame": "#21262d",
        "dot_floor": 0.12,
        "matrix_bg": "#010409",
        "badge_bg": "#12261e",
        "badge2_bg": "#122033",
        "footer": "#8b949e",
        "proof": "#3fb950",
    },
    "light": {
        "bg": "#fbfaf7",
        "panel": "#ffffff",
        "hair": "#e5e2da",
        "ink": "#1c1b19",
        "muted": "#5f5b53",
        "accent": "#9a4906",
        "blue": "#2456dc",
        "violet": "#6b35c4",
        "cyan": "#0b93ab",
        "amber": "#d96a06",
        "green": "#146a32",
        "chip_bg": "#f3f1eb",
        "frame": "#e5e2da",
        "dot_floor": 0.08,
        "matrix_bg": "#1c1b19",
        "badge_bg": "#dff5e6",
        "badge2_bg": "#e4ecff",
        "footer": "#5f5b53",
        "proof": "#146a32",
    },
}


def chip_width(label: str) -> int:
    # monospace ~6.6px per char at 11px + padding
    return max(72, int(len(label) * 6.7 + 22))


def render_chips(t: dict, y0: int) -> str:
    """Flow chips into a neat left-aligned grid with fixed row height."""
    max_x = W - 36
    x = PANEL_X
    y = y0
    row_h = 30
    gap = 8
    parts = []
    for label, fam in CHIPS:
        color = t[fam]
        cw = chip_width(label)
        if x + cw > max_x:
            x = PANEL_X
            y += row_h
        parts.append(
            f'<g transform="translate({x},{y})">'
            f'<rect x="0" y="0" width="{cw}" height="24" rx="7" fill="{t["chip_bg"]}" '
            f'stroke="{color}" stroke-width="1.15"/>'
            f'<text x="11" y="16" fill="{color}" font-family="Consolas,\'JetBrains Mono\',monospace" '
            f'font-size="11" font-weight="700">{esc(label)}</text>'
            f"</g>"
        )
        x += cw + gap
    return "\n".join(parts), y + 24


def esc(s: str) -> str:
    return (
        s.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
    )


def matrix_dots(img: Image.Image, t: dict) -> str:
    """Neat column-wave LED grid. Skip near-black for clean silhouette."""
    px = img.load()
    out = []
    out.append(
        f'<rect x="{MATRIX_X - 10}" y="{MATRIX_Y - 10}" width="{MATRIX_W + 20}" '
        f'height="{MATRIX_H + 20}" rx="18" fill="{t["matrix_bg"]}" stroke="{t["frame"]}" stroke-width="1.2"/>'
    )
    out.append('<g id="led-matrix">')
    for r in range(ROWS):
        for c in range(COLS):
            R, G, B = px[c, r]
            lum = luminance(R, G, B)
            if lum < t["dot_floor"]:
                continue
            # slight lift so face reads on dark pad
            if t is THEME["dark"]:
                R = min(255, int(R * 1.08 + 8))
                G = min(255, int(G * 1.08 + 8))
                B = min(255, int(B * 1.08 + 8))
            cx = round(MATRIX_X + c * CELL + CELL / 2, 2)
            cy = round(MATRIX_Y + r * CELL + CELL / 2, 2)
            delay = round(c * 0.055, 3)
            base = round(0.45 + 0.55 * lum, 3)
            # column class for CSS wave (24 phases)
            wclass = f"w{(c % 24) + 1}"
            out.append(
                f'<circle class="{wclass}" style="animation-delay:{delay}s;--base:{base}" '
                f'cx="{cx}" cy="{cy}" r="{DOT_R}" fill="{rgb_hex(R,G,B)}" opacity="{base}"/>'
            )
    out.append("</g>")
    return "\n".join(out)


def banner_svg(mode: str, img: Image.Image) -> str:
    t = THEME[mode]
    chips_svg, chips_bottom = render_chips(t, 228)
    status_y = MATRIX_Y + MATRIX_H + 18

    css = """
@font-face { src: local('Consolas'), local('Consolas Bold'); font-family: 'ConsolasFallback'; font-display: swap; }
text, tspan { white-space: pre; }
"""
    for i in range(1, 25):
        css += f".w{i} {{ animation: wave 3.2s ease-in-out infinite; }}\n"
    css += """
@keyframes wave {
  0%, 100% { opacity: calc(var(--base, 0.75) * 0.52); }
  40% { opacity: calc(var(--base, 0.75) * 1.05); }
  70% { opacity: calc(var(--base, 0.75) * 0.78); }
}
.blink { animation: blink 1.7s ease-in-out infinite; }
@keyframes blink { 0%, 100% { opacity: 1; } 50% { opacity: 0.3; } }
@media (prefers-reduced-motion: reduce) {
  [class^="w"] { animation: none !important; opacity: var(--base, 0.85) !important; }
  .blink { animation: none !important; }
}
"""

    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="{W}px" height="{H}px" viewBox="0 0 {W} {H}"
  font-family="ConsolasFallback,Consolas,'JetBrains Mono',monospace" font-size="14px"
  role="img" aria-label="Kruthi Krishna — Systems &amp; Applied AI Engineer">
<style>{css}</style>
<rect width="{W}" height="{H}" fill="{t["bg"]}" rx="16"/>
<rect x="12" y="12" width="{W - 24}" height="{H - 24}" fill="{t["panel"]}" rx="14"
  stroke="{t["hair"]}" stroke-width="1"/>

{matrix_dots(img, t)}

<!-- status pills under matrix -->
<g transform="translate({MATRIX_X},{status_y})">
  <rect x="0" y="0" width="118" height="24" rx="7" fill="{t["badge_bg"]}" stroke="{t["green"]}" stroke-width="1.1"/>
  <circle class="blink" cx="13" cy="12" r="3.5" fill="{t["green"]}"/>
  <text x="24" y="16" fill="{t["green"]}" font-size="10.5" font-weight="700">SYS.ONLINE</text>
  <rect x="128" y="0" width="132" height="24" rx="7" fill="{t["badge2_bg"]}" stroke="{t["blue"]}" stroke-width="1.1"/>
  <circle cx="141" cy="12" r="3.5" fill="{t["blue"]}"/>
  <text x="152" y="16" fill="{t["blue"]}" font-size="10.5" font-weight="700">LED.SCANNING</text>
</g>

<!-- identity -->
<text x="{PANEL_X}" y="56" fill="{t["ink"]}" font-size="23" font-weight="800"
  font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif">Hi, I'm Kruthi Krishna.</text>
<text x="{PANEL_X}" y="84" fill="{t["accent"]}" font-size="13" font-weight="700">systems / applied-ai engineer · 20 · RVCE ISE</text>
<text x="{PANEL_X}" y="116" fill="{t["muted"]}" font-size="13.2"
  font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif">I make retrieval deterministic, SQL kernels race-safe,</text>
<text x="{PANEL_X}" y="136" fill="{t["muted"]}" font-size="13.2"
  font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif">GGUF stay on-device, and forensics survive WhatsApp.</text>
<text x="{PANEL_X}" y="166" fill="{t["ink"]}" font-size="13.2" font-weight="600"
  font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif">Cracked on multimodal RAG · edge FreeRTOS · Byzantine FL · 3D vision.</text>
<text x="{PANEL_X}" y="190" fill="{t["muted"]}" font-size="12.5"
  font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif">Eval first. Kernels over prompts. I just love technology.</text>
<text x="{PANEL_X}" y="216" fill="{t["blue"]}" font-size="10.5" font-weight="700" letter-spacing="1.4">STACK · BUZZWORDS · OPERATING RULES</text>

{chips_svg}

<text x="{PANEL_X}" y="{H - 52}" fill="{t["footer"]}" font-size="11.5">kruthikrishna-repo.vercel.app  ·  github.com/kriidevx</text>
<text x="{PANEL_X}" y="{H - 30}" fill="{t["proof"]}" font-size="12" font-weight="700">Samsung Solve #2 · DeepMind Top 10 · Vision 2047 Top 10 · Dual Patent Inventor</text>
</svg>
'''


def card_systems(mode: str) -> str:
    t = THEME[mode]
    rows = []
    y = 52
    for name, desc, tag, _ in SYSTEMS:
        rows.append(f'''
  <g transform="translate(18,{y})">
    <rect x="0" y="-14" width="374" height="28" rx="8" fill="{t["chip_bg"]}" stroke="{t["hair"]}" stroke-width="1"/>
    <text x="12" y="4" fill="{t["blue"]}" font-size="11" font-weight="700">{esc(name)}</text>
    <text x="128" y="4" fill="{t["muted"]}" font-size="10.5">{esc(desc)}</text>
    <text x="362" y="4" fill="{t["green"]}" font-size="10" font-weight="700" text-anchor="end">{esc(tag)}</text>
  </g>''')
        y += 34
    h = y + 18
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="410" height="{h}" viewBox="0 0 410 {h}"
  font-family="Consolas,'JetBrains Mono',monospace">
<rect width="410" height="{h}" rx="14" fill="{t["panel"]}" stroke="{t["hair"]}" stroke-width="1"/>
<text x="18" y="28" fill="{t["ink"]}" font-size="13" font-weight="800"
  font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif">Flagship Systems</text>
{''.join(rows)}
</svg>
'''


def card_langs(mode: str) -> str:
    t = THEME[mode]
    rows = []
    y = 52
    for name, pct, color in LANGS:
        bar_w = int(220 * pct / 44.2)
        rows.append(f'''
  <g transform="translate(18,{y})">
    <text x="0" y="0" fill="{t["ink"]}" font-size="11.5" font-weight="600">{esc(name)}</text>
    <text x="374" y="0" fill="{t["muted"]}" font-size="11" text-anchor="end">{pct}%</text>
    <rect x="0" y="8" width="374" height="6" rx="3" fill="{t["chip_bg"]}"/>
    <rect x="0" y="8" width="{bar_w}" height="6" rx="3" fill="{color}"/>
  </g>''')
        y += 36
    h = y + 28
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="410" height="{h}" viewBox="0 0 410 {h}"
  font-family="Consolas,'JetBrains Mono',monospace">
<rect width="410" height="{h}" rx="14" fill="{t["panel"]}" stroke="{t["hair"]}" stroke-width="1"/>
<text x="18" y="28" fill="{t["ink"]}" font-size="13" font-weight="800"
  font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif">Languages · commit-weighted</text>
{''.join(rows)}
<text x="18" y="{h - 14}" fill="{t["muted"]}" font-size="10">Next.js · pgvector · PyTorch · llama.cpp · FreeRTOS · StereoSGBM</text>
</svg>
'''


def card_proof(mode: str) -> str:
    t = THEME[mode]
    proofs = [
        ("Samsung Solve #2", "of 39,000+ nationwide"),
        ("DeepMind Top 10", "FEM-NET Multi-Krum FL"),
        ("Vision 2047 Top 10", "VoiceGuard Mel-Δ² CNN"),
        ("Dual Patents", "ENCOREGY + StepSense"),
        ("10,000+ builders", "Tech4Bharat in 11 days"),
        ("ICMR FIW co-author", "20-page clinical grant"),
    ]
    rows = []
    for i, (title, sub) in enumerate(proofs):
        col = i % 2
        row = i // 2
        x = 18 + col * 190
        y = 52 + row * 58
        rows.append(f'''
  <g transform="translate({x},{y})">
    <rect x="0" y="0" width="178" height="48" rx="10" fill="{t["chip_bg"]}" stroke="{t["hair"]}" stroke-width="1"/>
    <text x="12" y="20" fill="{t["ink"]}" font-size="12" font-weight="700">{esc(title)}</text>
    <text x="12" y="36" fill="{t["muted"]}" font-size="10.5">{esc(sub)}</text>
  </g>''')
    h = 52 + 3 * 58 + 12
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="410" height="{h}" viewBox="0 0 410 {h}"
  font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif">
<rect width="410" height="{h}" rx="14" fill="{t["panel"]}" stroke="{t["hair"]}" stroke-width="1"/>
<text x="18" y="28" fill="{t["ink"]}" font-size="13" font-weight="800">National proof · telemetry</text>
{''.join(rows)}
</svg>
'''


def card_benchmarks(mode: str) -> str:
    t = THEME[mode]
    metrics = [
        ("Recall harness", "30-query R@5 pinned"),
        ("GGUF offload", "n_gpu_layers: 99"),
        ("Gait align", "FastDTW O(N) <80ms"),
        ("FL resilience", "0.83+ ROC AUC"),
        ("Deepfake CNN", "94% · <100ms"),
        ("Contest judge", "5-key 429 failover"),
    ]
    rows = []
    for i, (k, v) in enumerate(metrics):
        y = 48 + i * 28
        rows.append(f'''
  <text x="24" y="{y}" fill="{t["blue"]}" font-family="Consolas,'JetBrains Mono',monospace" font-size="11" font-weight="700">{esc(k)}</text>
  <text x="386" y="{y}" fill="{t["ink"]}" font-family="Consolas,'JetBrains Mono',monospace" font-size="11" text-anchor="end">{esc(v)}</text>
  <line x1="24" y1="{y + 8}" x2="386" y2="{y + 8}" stroke="{t["hair"]}" stroke-width="1" stroke-dasharray="2 3"/>''')
    h = 48 + len(metrics) * 28 + 16
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="410" height="{h}" viewBox="0 0 410 {h}">
<rect width="410" height="{h}" rx="14" fill="{t["panel"]}" stroke="{t["hair"]}" stroke-width="1"/>
<text x="18" y="28" fill="{t["ink"]}" font-size="13" font-weight="800"
  font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif">Benchmarks · mechanisms</text>
{''.join(rows)}
</svg>
'''


def main() -> None:
    print("Downloading avatar…")
    img = download_avatar()
    print(f"Matrix {COLS}×{ROWS}")

    for mode in ("dark", "light"):
        path = ROOT / f"{mode}_mode.svg"
        path.write_text(banner_svg(mode, img), encoding="utf-8")
        print("wrote", path.name, path.stat().st_size)

    (CARDS / "systems-dark.svg").write_text(card_systems("dark"), encoding="utf-8")
    (CARDS / "systems-light.svg").write_text(card_systems("light"), encoding="utf-8")
    (CARDS / "languages-dark.svg").write_text(card_langs("dark"), encoding="utf-8")
    (CARDS / "languages-light.svg").write_text(card_langs("light"), encoding="utf-8")
    (CARDS / "dotmatrix-telemetry.svg").write_text(card_proof("dark"), encoding="utf-8")
    (CARDS / "oled-benchmarks.svg").write_text(card_benchmarks("dark"), encoding="utf-8")
    # light variants for proof/bench (same structure)
    (CARDS / "proof-light.svg").write_text(card_proof("light"), encoding="utf-8")
    (CARDS / "bench-light.svg").write_text(card_benchmarks("light"), encoding="utf-8")
    print("cards done")


if __name__ == "__main__":
    main()
