"""Generates the animated glass project cards in assets/cards/.

Run:  python scripts/make_cards.py
Add a project by appending to CARDS, then reference assets/cards/<slug>.svg in README.md.
"""
import io
import os
from xml.sax.saxutils import escape

U = "https://github.com/nahidzaman1996271-sketch/"
P = "https://nahidzaman1996271-sketch.github.io/"

# slug, label, title, description lines, tags, (colour a, colour b), call to action, demo url, code url
CARDS = [
    ("floodlens", "CLOUDCAMP BANGLADESH HACKATHON", "FloodLens",
     ["Street-level flood impact forecasts turned into", "plain-language survival plans for Bangladesh."],
     ["Forecasting", "Maps", "Web"], ("#00d9ff", "#3b82f6"), "Open live demo",
     P + "floodlens/", U + "floodlens"),
    ("cluster-heartbeat", "FINALIST · DIU AI INNOVATION HACKATHON 2026", "Cluster Heartbeat",
     ["Predicts GPU cluster failures from telemetry and", "explains why with SHAP, not just an alert."],
     ["PyTorch", "SHAP", "FastAPI", "Grafana"], ("#ff4ecd", "#8b5cf6"), "Open live demo",
     P + "cluster-heartbeat/", U + "cluster-heartbeat"),
    ("mati", "TEAM LEAD · LANDTECH INNOVATION HACKATHON 2026", "Mati",
     ["Check a land plot before you buy: SHA-256 sealed", "deeds, word-level tamper diff, plot risk analysis."],
     ["Vanilla JS", "Leaflet", "SHA-256"], ("#3fe08a", "#00d9ff"), "Open live demo",
     P + "mati-landtech-2026/", U + "mati-landtech-2026"),
    ("gridwise", "BUP CSE FEST 2026", "GridWise",
     ["Reads an operator's notes with an LLM, then solves", "the cheapest 24-hour solar + battery + grid plan."],
     ["FastAPI", "PuLP", "Docker"], ("#ffd166", "#ff4ecd"), "Open live API",
     "https://bup-cse-fest-2026-grid.onrender.com/docs", U + "bup-cse-fest-2026-grid"),
    ("study-mission", "NATIVE ANDROID APP", "Study Mission",
     ["Exam-prep planner with a Pomodoro timer, progress", "charts, and Gemini-powered coaching."],
     ["Kotlin", "Jetpack Compose", "Room"], ("#8b5cf6", "#00d9ff"), "Get the APK",
     U + "mobile-app-prep-for-final/releases/tag/v1.0.0", U + "mobile-app-prep-for-final"),
    ("shape-studio", "COMPUTER VISION IN THE BROWSER", "Shape Studio",
     ["Draw and move shapes in the air with hand tracking", "through your webcam. Nothing to install."],
     ["MediaPipe", "JavaScript", "Canvas"], ("#ff8a4c", "#ffd166"), "Open live demo",
     P + "shapes-using-hand-sign/", U + "shapes-using-hand-sign"),
]

TEMPLATE = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 580 270" width="100%" role="img" aria-label="{aria}">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#0a0b1e"/><stop offset="1" stop-color="#110d27"/>
    </linearGradient>
    <linearGradient id="edge" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#ffffff" stop-opacity="0.65"/>
      <stop offset="0.4" stop-color="#ffffff" stop-opacity="0.08"/>
      <stop offset="1" stop-color="{a}" stop-opacity="0.55"/>
    </linearGradient>
    <linearGradient id="sheen" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#ffffff" stop-opacity="0.16"/>
      <stop offset="0.5" stop-color="#ffffff" stop-opacity="0.03"/>
      <stop offset="1" stop-color="#ffffff" stop-opacity="0.06"/>
    </linearGradient>
    <linearGradient id="shine" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#ffffff" stop-opacity="0"/>
      <stop offset="0.5" stop-color="#ffffff" stop-opacity="0.3"/>
      <stop offset="1" stop-color="#ffffff" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="title" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="400" y2="0" spreadMethod="repeat">
      <stop offset="0" stop-color="#ffffff"/><stop offset="0.5" stop-color="{a}"/><stop offset="1" stop-color="#ffffff"/>
      <animateTransform attributeName="gradientTransform" type="translate" from="0 0" to="400 0" dur="5s" repeatCount="indefinite"/>
    </linearGradient>
    <filter id="blur" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="38"/></filter>
    <clipPath id="outer"><rect width="580" height="270" rx="22"/></clipPath>
    <clipPath id="glass"><rect x="14" y="14" width="552" height="242" rx="16"/></clipPath>
  </defs>
  <style>
    .sans {{ font-family: 'Segoe UI', -apple-system, BlinkMacSystemFont, Helvetica, Arial, sans-serif; }}
    .mono {{ font-family: ui-monospace, SFMono-Regular, 'Cascadia Code', Consolas, Menlo, monospace; }}
    .o1 {{ animation: d1 9s ease-in-out infinite alternate; }}
    .o2 {{ animation: d2 11s ease-in-out infinite alternate; }}
    @keyframes d1 {{ from {{ transform: translate(-40px,-10px); }} to {{ transform: translate(150px,70px); }} }}
    @keyframes d2 {{ from {{ transform: translate(30px,20px); }} to {{ transform: translate(-190px,-80px); }} }}
    .shine {{ animation: sweep 6s ease-in-out infinite; animation-delay: {delay}s; }}
    @keyframes sweep {{ 0%, 55% {{ transform: translateX(-260px) skewX(-20deg); }} 100% {{ transform: translateX(760px) skewX(-20deg); }} }}
    .go {{ animation: nudge 1.6s ease-in-out infinite; }}
    @keyframes nudge {{ 0%,100% {{ transform: translateX(0); }} 50% {{ transform: translateX(7px); }} }}
    .ring {{ animation: glow 3s ease-in-out infinite; }}
    @keyframes glow {{ 0%,100% {{ stroke-opacity: .35; }} 50% {{ stroke-opacity: 1; }} }}
    @media (prefers-reduced-motion: reduce) {{ .o1, .o2, .shine, .go, .ring {{ animation: none; }} .shine {{ opacity: 0; }} }}
  </style>

  <g clip-path="url(#outer)">
    <rect width="580" height="270" fill="url(#bg)"/>
    <g filter="url(#blur)">
      <circle class="o1" cx="110" cy="70" r="95" fill="{a}" fill-opacity="0.75"/>
      <circle class="o2" cx="480" cy="215" r="105" fill="{b}" fill-opacity="0.7"/>
    </g>
  </g>

  <!-- frosted glass panel -->
  <rect x="14" y="14" width="552" height="242" rx="16" fill="#0a0b1e" fill-opacity="0.38"/>
  <rect x="14" y="14" width="552" height="242" rx="16" fill="url(#sheen)"/>
  <g clip-path="url(#glass)"><rect class="shine" x="0" y="0" width="110" height="270" fill="url(#shine)"/></g>
  <rect class="ring" x="14.75" y="14.75" width="550.5" height="240.5" rx="15.5" fill="none" stroke="url(#edge)" stroke-width="1.5"/>

  <text x="40" y="58" class="mono" font-size="11.5" letter-spacing="1.4" fill="{a}">{label}</text>
  <text x="38" y="106" class="sans" font-size="38" font-weight="700" letter-spacing="-0.8" fill="url(#title)">{title}</text>
{desc}
{pills}
  <g class="sans" font-size="15" font-weight="600" fill="#ffffff">
    <text x="518" y="228" text-anchor="end">{cta}</text>
    <text class="go" x="528" y="228">→</text>
  </g>
</svg>
"""


def build(card, index):
    slug, label, title, desc, tags, (a, b), cta, _demo, _code = card
    desc_svg = "\n".join(
        '  <text x="40" y="%d" class="sans" font-size="16.5" fill="#dfe5f5">%s</text>' % (140 + i * 24, escape(line))
        for i, line in enumerate(desc)
    )
    x, pills = 40, []
    for tag in tags:
        w = round(len(tag) * 7.3 + 22)
        pills.append(
            '  <rect x="%d" y="208" width="%d" height="28" rx="14" fill="#ffffff" fill-opacity="0.1" stroke="#ffffff" stroke-opacity="0.28"/>'
            '<text x="%.1f" y="226.5" class="mono" font-size="12" text-anchor="middle" fill="#ffffff">%s</text>'
            % (x, w, x + w / 2, escape(tag))
        )
        x += w + 8
    return TEMPLATE.format(
        aria=escape(title + ": " + " ".join(desc), {'"': "&quot;"}),
        a=a, b=b, delay=round(index * 0.9, 1),
        label=escape(label), title=escape(title), desc=desc_svg, pills="\n".join(pills), cta=escape(cta),
    )


def main():
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "cards")
    os.makedirs(out, exist_ok=True)
    for i, card in enumerate(CARDS):
        with io.open(os.path.join(out, card[0] + ".svg"), "w", encoding="utf-8", newline="\n") as f:
            f.write(build(card, i))
    print("wrote %d cards" % len(CARDS))


if __name__ == "__main__":
    main()
