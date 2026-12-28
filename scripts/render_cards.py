#!/usr/bin/env python3
"""Render AgentCake-inspired warm editorial static SVGs for Hithesh279's GitHub profile.

Zero animations. Zero external fonts or third-party image dependencies.
Consistent warm cream (#FFF8EE), crisp ink borders (#1A1714), hard offset shadows,
and restrained pastel semantic accents.
"""

from __future__ import annotations

import html
import pathlib

# Design tokens directly inspired by the warm neo-brutalist editorial reference
CREAM = "#FFF8EE"
CARD = "#FFFCF7"
WHITE = "#FFFFFF"
PEACH = "#FCEAE3"
SKY = "#E6F1FD"
YELLOW = "#FDE68A"
MINT = "#DCF2E6"
LAVENDER = "#EFEAFA"
STONE = "#F3EDE4"
INK = "#1A1714"
MUTED = "#655E56"
SUBTLE = "#8A8177"
CORAL = "#DE6236"
BLUE = "#2F75C4"
GREEN = "#2E7D5B"
AMBER = "#D99326"
PURPLE = "#6F52B8"

SANS = "ui-sans-serif, -apple-system, BlinkMacSystemFont, 'Segoe UI', Inter, Roboto, sans-serif"
MONO = "ui-monospace, 'Cascadia Code', 'Fira Code', Menlo, Consolas, monospace"

esc = html.escape


def pill(x: float, y: float, text: str, bg: str, fg: str = INK, w: float | None = None, h: float = 24,
         border: str = INK, dot: str | None = None, font_size: float = 11.2, shadow: bool = False) -> str:
    est_w = w if w is not None else max(54, len(text) * (font_size * 0.62) + (28 if dot else 20))
    parts = []
    if shadow:
        parts.append(f'<rect x="{x + 2:.1f}" y="{y + 2:.1f}" width="{est_w:.1f}" height="{h:.1f}" rx="{h / 2:.1f}" fill="{INK}"/>')
    parts.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{est_w:.1f}" height="{h:.1f}" rx="{h / 2:.1f}" fill="{bg}" stroke="{border}" stroke-width="1.35"/>')
    tx = x + est_w / 2
    anchor = "middle"
    if dot:
        parts.append(f'<circle cx="{x + 12:.1f}" cy="{y + h / 2:.1f}" r="4" fill="{dot}" stroke="{INK}" stroke-width="0.9"/>')
        tx = x + 21
        anchor = "start"
    parts.append(
        f'<text x="{tx:.1f}" y="{y + h / 2 + font_size * 0.35:.1f}" text-anchor="{anchor}" '
        f'font-family="{SANS}" font-size="{font_size}" font-weight="700" fill="{fg}">{esc(text)}</text>'
    )
    return "".join(parts)


def card_shell(x: float, y: float, w: float, h: float, rx: float = 16, fill: str = CARD,
               shadow: float = 4, stroke_w: float = 2.0) -> str:
    out = ""
    if shadow > 0:
        out += f'<rect x="{x + shadow:.1f}" y="{y + shadow:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{INK}"/>'
    out += f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}" stroke="{INK}" stroke-width="{stroke_w}"/>'
    return out


def mini_bar(x: float, y: float, w: float, h: float, segments: list[tuple[float, str]]) -> str:
    """Crisp rounded segmented bar matching the reference horizontal timeline bars."""
    clip_id = f"clip_{int(x)}_{int(y)}_{int(w)}"
    out = [
        f'<defs><clipPath id="{clip_id}"><rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{h / 2:.1f}"/></clipPath></defs>',
        f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{h / 2:.1f}" fill="{WHITE}" stroke="{INK}" stroke-width="1.35"/>',
        f'<g clip-path="url(#{clip_id})">',
    ]
    cx = x
    total = sum(s[0] for s in segments) or 1.0
    for idx, (val, color) in enumerate(segments):
        sw = (val / total) * w
        if idx == len(segments) - 1:
            sw = (x + w) - cx
        out.append(f'<rect x="{cx:.1f}" y="{y:.1f}" width="{max(sw, 1):.1f}" height="{h:.1f}" fill="{color}"/>')
        if idx < len(segments) - 1:
            out.append(f'<line x1="{cx + sw:.1f}" y1="{y:.1f}" x2="{cx + sw:.1f}" y2="{y + h:.1f}" stroke="{INK}" stroke-width="1"/>')
        cx += sw
    out.append("</g>")
    out.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{h / 2:.1f}" fill="none" stroke="{INK}" stroke-width="1.35"/>')
    return "".join(out)


def build_hero_card() -> str:
    # Mimics Screenshot 2 top nav bar + page heading + signature peach summary card with right inset Latest panel
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1120 436" width="1120" height="436" role="img" aria-label="Hithesh Medasani — AI/ML Engineer Overview">
  <!-- Outer warm cream canvas with crisp ink frame -->
  <rect x="0.5" y="0.5" width="1119" height="435" rx="18" fill="{CREAM}" stroke="{INK}" stroke-width="2"/>

  <!-- Top window/nav bar -->
  <line x1="0" y1="60" x2="1120" y2="60" stroke="{INK}" stroke-width="1.6"/>
  <!-- Cute geometric brand mark (ink + coral dot, echoes crisp editorial logo) -->
  <g transform="translate(28, 16)">
    <rect x="2" y="2" width="28" height="28" rx="8" fill="{INK}"/>
    <rect x="0" y="0" width="28" height="28" rx="8" fill="{PEACH}" stroke="{INK}" stroke-width="1.8"/>
    <path d="M8.5 8.5 V19.5 M19.5 8.5 V19.5 M8.5 14 H19.5" fill="none" stroke="{INK}" stroke-width="2.6" stroke-linecap="round"/>
    <circle cx="23.5" cy="5.5" r="3.6" fill="{CORAL}" stroke="{INK}" stroke-width="1.2"/>
  </g>
  <text x="68" y="36" font-family="{SANS}" font-size="18.5" font-weight="800" fill="{INK}">Hithesh279</text>
  <circle cx="186" cy="30" r="6" fill="none" stroke="{MUTED}" stroke-width="1.3"/>
  <ellipse cx="186" cy="30" rx="2.7" ry="6" fill="none" stroke="{MUTED}" stroke-width="1.2"/>
  <line x1="180" y1="30" x2="192" y2="30" stroke="{MUTED}" stroke-width="1.2"/>
  <text x="200" y="35" font-family="{MONO}" font-size="12.5" fill="{MUTED}">github.com/Hithesh279</text>

  <!-- Right nav pills (static, tactile) -->
  {pill(756, 17, "Overview", WHITE, INK, w=102, h=28, dot=CORAL, font_size=12, shadow=True)}
  <text x="900" y="35" font-family="{SANS}" font-size="12.5" font-weight="600" fill="{MUTED}">Systems</text>
  <line x1="974" y1="22" x2="974" y2="40" stroke="#D8CEC0" stroke-width="1.2"/>
  <text x="996" y="35" font-family="{SANS}" font-size="12.5" font-weight="600" fill="{MUTED}">Architecture</text>

  <!-- Eyebrow semantic pills -->
  {pill(28, 78, "AI / ML Engineer", PEACH, INK, w=142, h=25, dot=CORAL, font_size=11.3)}
  {pill(179, 78, "VIT University · B.Tech CS", SKY, INK, w=194, h=25, dot=BLUE, font_size=11.3)}
  {pill(382, 78, "Open to roles", MINT, INK, w=120, h=25, dot=GREEN, font_size=11.3)}

  <!-- Big warm editorial heading -->
  <text x="28" y="142" font-family="{SANS}" font-size="38" font-weight="800" letter-spacing="-0.6" fill="{INK}">Hithesh Medasani</text>
  <text x="28" y="167" font-family="{MONO}" font-size="12.5" fill="{MUTED}">AI/ML · Data Science · Software Engineering  |  Python · LLMs · Computer Vision · Edge AI</text>

  <!-- Top right graduation pill -->
  {pill(952, 108, "Class of 2027", CARD, MUTED, w=140, h=28, border=INK, font_size=11.5)}

  <!-- Signature Soft Peach Featured Card (matches Screenshot 2 highlight box) -->
  {card_shell(28, 188, 1064, 218, rx=16, fill=PEACH, shadow=4, stroke_w=2.0)}

  <!-- Left half of Peach card -->
  <g transform="translate(54, 212)">
    <!-- Small line icon + label -->
    <rect x="0" y="2" width="14" height="12" rx="3" fill="none" stroke="{CORAL}" stroke-width="1.6"/>
    <line x1="4" y1="6" x2="10" y2="6" stroke="{CORAL}" stroke-width="1.5" stroke-linecap="round"/>
    <text x="22" y="12.5" font-family="{SANS}" font-size="12.5" font-weight="700" fill="{CORAL}">Shipped repositories</text>

    <text x="0" y="64" font-family="{SANS}" font-size="52" font-weight="800" fill="{INK}">14</text>
    {pill(76, 38, "+32 commits in Dec", WHITE, GREEN, w=142, h=24, border="#C8B6AC", font_size=11)}

    <text x="0" y="92" font-family="{SANS}" font-size="14" font-weight="700" fill="{INK}">Practical AI systems built to run outside notebooks</text>

    <!-- Focus tag dot rows (mirrors the compact tool breakdown in Screenshot 2) -->
    <g font-family="{SANS}" font-size="11.8" font-weight="600" fill="{INK}">
      <circle cx="5" cy="116" r="4" fill="{CORAL}"/>
      <text x="15" y="120">PyTorch &amp; RL</text>
      <circle cx="116" cy="116" r="4" fill="{BLUE}"/>
      <text x="126" y="120">OpenCV &amp; YOLOv8</text>
      <circle cx="252" cy="116" r="4" fill="{PURPLE}"/>
      <text x="262" y="120">Ollama &amp; WebLLM</text>

      <circle cx="5" cy="139" r="4" fill="{GREEN}"/>
      <text x="15" y="143">FastAPI &amp; React</text>
      <circle cx="128" cy="139" r="4" fill="{AMBER}"/>
      <text x="138" y="143">Streamlit &amp; BI</text>
      <circle cx="246" cy="139" r="4" fill="{CORAL}"/>
      <text x="256" y="143">Cloudflare &amp; Vercel</text>
    </g>

    <!-- CTA badge style button + caption -->
    {pill(0, 155, "▸  6 Flagships · 2 Live Apps", "#F4B6C2", INK, w=186, h=29, border=INK, font_size=11.5, shadow=True)}
    <text x="202" y="174" font-family="{SANS}" font-size="11.8" font-weight="600" fill="{MUTED}">+ standalone Windows .exe</text>
  </g>

  <!-- Right half of Peach card: White Inset "Latest" panel (exact Screenshot 2 homage) -->
  {card_shell(500, 206, 570, 182, rx=13, fill=WHITE, shadow=3, stroke_w=1.8)}
  <text x="520" y="229" font-family="{SANS}" font-size="12.5" font-weight="800" fill="{INK}">Latest builds</text>
  <!-- Mini legend -->
  <circle cx="844" cy="225" r="4" fill="{BLUE}"/><text x="853" y="229" font-family="{SANS}" font-size="10.8" font-weight="600" fill="{INK}">Python</text>
  <circle cx="904" cy="225" r="4" fill="{CORAL}"/><text x="913" y="229" font-family="{SANS}" font-size="10.8" font-weight="600" fill="{INK}">AI / Edge</text>
  <circle cx="974" cy="225" r="4" fill="{AMBER}"/><text x="983" y="229" font-family="{SANS}" font-size="10.8" font-weight="600" fill="{INK}">UI / Web</text>

  <!-- Inset row 1: NeuralSQL -->
  <rect x="518" y="241" width="534" height="42" rx="10" fill="{CREAM}" stroke="{INK}" stroke-width="1.35"/>
  {pill(526, 248, "NeuralSQL", PEACH, INK, w=96, h=20, dot=CORAL, font_size=10.2)}
  {pill(630, 248, "500/500 SQL · 9 DBs · WebGPU", LAVENDER, INK, w=188, h=20, font_size=10)}
  <text x="1040" y="261" text-anchor="end" font-family="{MONO}" font-size="10" font-weight="700" fill="{BLUE}">LIVE DEMO</text>
  {mini_bar(526, 271, 516, 7.5, [(46, BLUE), (38, CORAL), (16, AMBER)])}

  <!-- Inset row 2: GuardianDrive AI -->
  <rect x="518" y="290" width="534" height="42" rx="10" fill="{CREAM}" stroke="{INK}" stroke-width="1.35"/>
  {pill(526, 297, "GuardianDrive", SKY, INK, w=112, h=20, dot=BLUE, font_size=10.2)}
  {pill(646, 297, "EAR/PERCLOS · YOLOv8 · WS", MINT, INK, w=184, h=20, font_size=10)}
  <text x="1040" y="310" text-anchor="end" font-family="{MONO}" font-size="10" font-weight="700" fill="{GREEN}">30 FPS CPU</text>
  {mini_bar(526, 320, 516, 7.5, [(52, BLUE), (36, CORAL), (12, AMBER)])}

  <!-- Inset row 3: E-Commerce Customer Intel -->
  <rect x="518" y="339" width="534" height="42" rx="10" fill="{CREAM}" stroke="{INK}" stroke-width="1.35"/>
  {pill(526, 346, "E-Com Intel", YELLOW, INK, w=100, h=20, dot=AMBER, font_size=10.2)}
  {pill(634, 346, "11-Aspect ABSA · Star Schema", STONE, INK, w=178, h=20, font_size=10)}
  <text x="1040" y="359" text-anchor="end" font-family="{MONO}" font-size="10" font-weight="700" fill="{CORAL}">97/97 TESTS</text>
  {mini_bar(526, 369, 516, 7.5, [(58, BLUE), (24, CORAL), (18, AMBER)])}
</svg>
"""


def build_stack_card() -> str:
    # Exact homage to Screenshot 1's "Why this classification" numbered 1-2-3-4 panel!
    layers = [
        (
            "1",
            "Languages &amp; CS Fundamentals",
            "Python · 80.2%",
            SKY,
            BLUE,
            "Python, Java, SQL, JavaScript, HTML &amp; CSS across ML and web apps.",
            "Core CS: DSA (LeetCode @Hithesh2795), OOPS, DBMS, OS, Networks, SDLC.",
        ),
        (
            "2",
            "AI, ML &amp; Computer Vision",
            "PyTorch · YOLOv8",
            PEACH,
            CORAL,
            "CNNs, RL self-play, explainable tabular ML &amp; real-time CPU vision.",
            "PyTorch, TensorFlow, scikit-learn, OpenCV, MediaPipe 478-pt, python-chess.",
        ),
        (
            "3",
            "LLMs, NLP &amp; Edge Inference",
            "Local-First",
            LAVENDER,
            PURPLE,
            "Prompt design, RAG basics, local offline LLMs &amp; browser WASM/WebGPU.",
            "Ollama (Qwen-2.5), Gemini, Claude, OpenAI, Grok, Pyodide, WebLLM, sql.js.",
        ),
        (
            "4",
            "Backend, Cloud &amp; Shipping",
            "Production",
            MINT,
            GREEN,
            "Taking experiments into live APIs, dashboards &amp; desktop releases.",
            "FastAPI, WebSockets, React 18, Streamlit, SQLite, MySQL, MongoDB, Docker, AWS, Power BI.",
        ),
    ]

    rows = []
    ry = 148
    for num, title, badge_txt, badge_bg, dot_color, line1, line2 in layers:
        rows.append(
            f'{card_shell(22, ry, 1070, 82, rx=12, fill=WHITE, shadow=0, stroke_w=1.6)}'
            f'<circle cx="46" cy="{ry + 25}" r="11" fill="{INK}"/>'
            f'<text x="46" y="{ry + 29.5}" text-anchor="middle" font-family="{SANS}" font-size="11.5" font-weight="800" fill="{WHITE}">{num}</text>'
            f'<text x="67" y="{ry + 29}" font-family="{SANS}" font-size="14" font-weight="800" fill="{INK}">{title}</text>'
            + pill(918, ry + 13, badge_txt, badge_bg, INK, w=156, h=22, dot=dot_color, font_size=10.5)
            + f'<line x1="22" y1="{ry + 43}" x2="1092" y2="{ry + 43}" stroke="#E7DED2" stroke-width="1"/>'
            + f'<text x="38" y="{ry + 61}" font-family="{SANS}" font-size="12" font-weight="600" fill="{INK}">{line1}</text>'
            + f'<text x="38" y="{ry + 75}" font-family="{MONO}" font-size="10.8" fill="{MUTED}">{line2}</text>'
        )
        ry += 92

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1120 532" width="1120" height="532" role="img" aria-label="Technical stack and engineering layers">
  {card_shell(0, 0, 1114, 526, rx=18, fill=CARD, shadow=5, stroke_w=2.0)}

  <!-- Header icon + title -->
  <g transform="translate(26, 22)">
    <circle cx="9" cy="9" r="7" fill="none" stroke="{INK}" stroke-width="2"/>
    <line x1="14" y1="14" x2="19" y2="19" stroke="{INK}" stroke-width="2.2" stroke-linecap="round"/>
  </g>
  <text x="54" y="38" font-family="{SANS}" font-size="17" font-weight="800" fill="{INK}">How I build systems — 4-layer stack</text>
  {pill(912, 19, "Applied · Local-First", YELLOW, INK, w=180, h=24, font_size=11)}

  <!-- Soft blue summary box (exact Screenshot 1 homage) -->
  <rect x="22" y="58" width="1070" height="74" rx="12" fill="{SKY}" stroke="{INK}" stroke-width="1.6"/>
  <text x="40" y="84" font-family="{SANS}" font-size="13.2" font-weight="700" fill="#1E3A5F">Engineering summary</text>
  <text x="40" y="104" font-family="{SANS}" font-size="12.6" fill="#234268">I focus on end-to-end applied AI that actually ships — from browser-side WASM/WebLLM SQL engines and offline quantized</text>
  <text x="40" y="121" font-family="{SANS}" font-size="12.6" fill="#234268">models to ~30 FPS CPU computer vision, reproducible ML testing suites (97/97 pytest), and standalone desktop releases.</text>

  {"".join(rows)}
</svg>
"""


def build_timeline_card() -> str:
    # Exact homage to Screenshot 1's "Activity timeline" card with yellow milestone flag!
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1120 198" width="1120" height="198" role="img" aria-label="Build timeline from July 2025 to December 2026">
  {card_shell(0, 0, 1114, 192, rx=18, fill=CARD, shadow=5, stroke_w=2.0)}

  <!-- Header -->
  <circle cx="34" cy="34" r="8" fill="none" stroke="{INK}" stroke-width="1.8"/>
  <path d="M34 30 V34.5 L37 36.5" fill="none" stroke="{INK}" stroke-width="1.8" stroke-linecap="round"/>
  <text x="51" y="39.5" font-family="{SANS}" font-size="16" font-weight="800" fill="{INK}">Build timeline</text>

  <!-- Legend -->
  <circle cx="712" cy="34" r="4.5" fill="{BLUE}" stroke="{INK}" stroke-width="1"/>
  <text x="723" y="38.5" font-family="{SANS}" font-size="11.5" font-weight="700" fill="{INK}">ML Foundations</text>
  <circle cx="836" cy="34" r="4.5" fill="{AMBER}" stroke="{INK}" stroke-width="1"/>
  <text x="847" y="38.5" font-family="{SANS}" font-size="11.5" font-weight="700" fill="{INK}">RL &amp; Full-Stack</text>
  <circle cx="964" cy="34" r="4.5" fill="{CORAL}" stroke="{INK}" stroke-width="1"/>
  <text x="975" y="38.5" font-family="{SANS}" font-size="11.5" font-weight="700" fill="{INK}">Shipped AI Systems</text>

  <!-- Butter-yellow milestone pill callout (matches "Hand-off to human 0:57") -->
  <rect x="652" y="58" width="214" height="23" rx="6" fill="{YELLOW}" stroke="{INK}" stroke-width="1.4"/>
  <text x="759" y="73.5" text-anchor="middle" font-family="{SANS}" font-size="11" font-weight="800" fill="{INK}">Shift to deployed AI · Sep–Dec 2026</text>
  <line x1="759" y1="81" x2="759" y2="92" stroke="{INK}" stroke-width="2"/>

  <!-- Primary segmented timeline bar -->
  {mini_bar(28, 92, 1058, 28, [(34, BLUE), (24, AMBER), (42, CORAL)])}
  <!-- Crisp vertical marker overlaid cleanly inside the bar -->
  <line x1="759" y1="92" x2="759" y2="120" stroke="{INK}" stroke-width="2.2"/>

  <!-- Phase labels directly under bar -->
  <text x="28" y="138" font-family="{MONO}" font-size="11" font-weight="600" fill="{MUTED}">Jul 2025</text>
  <text x="210" y="138" text-anchor="middle" font-family="{SANS}" font-size="11" font-weight="600" fill="{BLUE}">Sentiment · Churn · Mental Health · A/B</text>
  <text x="518" y="138" text-anchor="middle" font-family="{SANS}" font-size="11" font-weight="600" fill="#9A6700">CheckMate-RL · Oxygen · SmartTone · NexRate</text>
  <text x="862" y="138" text-anchor="middle" font-family="{SANS}" font-size="11" font-weight="600" fill="{CORAL}">ResumeIQ · E-Com · PixelCraft · GuardianDrive · NeuralSQL</text>
  <text x="1086" y="138" text-anchor="end" font-family="{MONO}" font-size="11" font-weight="600" fill="{MUTED}">Dec 2026</text>

  <!-- Subtle bottom caption (mirrors "Share of actions: ...") -->
  <text x="28" y="169" font-family="{SANS}" font-size="12" font-weight="600" fill="{MUTED}">Repository focus:  4 Data/ML Notebooks (29%)  ·  4 RL / Web / Desktop Apps (29%)  ·  5 Production AI Systems (36%)  ·  1 Profile (6%)</text>
</svg>
"""


def build_project_card(title: str, subtitle: str, desc1: str, desc2: str, tags: list[str],
                       badge: str, badge_bg: str, dot: str, bar: list[tuple[float, str]], status: str) -> str:
    tag_svg = []
    tx = 22.0
    for t in tags:
        tw = max(48, len(t) * 6.8 + 18)
        tag_svg.append(
            f'<rect x="{tx:.1f}" y="130" width="{tw:.1f}" height="21" rx="6" fill="{STONE}" stroke="{INK}" stroke-width="1"/>'
            f'<text x="{tx + tw / 2:.1f}" y="144" text-anchor="middle" font-family="{MONO}" font-size="10.2" font-weight="600" fill="{INK}">{esc(t)}</text>'
        )
        tx += tw + 7

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 548 190" width="548" height="190" role="img" aria-label="{esc(title)} — {esc(subtitle)}">
  {card_shell(0, 0, 542, 184, rx=15, fill=CARD, shadow=4, stroke_w=1.9)}
  {pill(20, 18, badge, badge_bg, INK, w=None, h=22, dot=dot, font_size=10.3)}
  <text x="520" y="33" text-anchor="end" font-family="{MONO}" font-size="10.2" font-weight="700" fill="{MUTED}">{esc(status)}</text>

  <text x="22" y="68" font-family="{SANS}" font-size="20" font-weight="800" fill="{INK}">{esc(title)}</text>
  <text x="22" y="87" font-family="{SANS}" font-size="12.2" font-weight="700" fill="{dot}">{esc(subtitle)}</text>

  <text x="22" y="107" font-family="{SANS}" font-size="11.8" fill="{MUTED}">{esc(desc1)}</text>
  <text x="22" y="122" font-family="{SANS}" font-size="11.8" fill="{MUTED}">{esc(desc2)}</text>

  {"".join(tag_svg)}

  {mini_bar(22, 162, 498, 7.5, bar)}
</svg>
"""


def build_avatar() -> str:
    # Matches the exact warm-cream + bold ink + coral-dot identity of the header brand mark!
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024" width="1024" height="1024" role="img" aria-label="HM monogram avatar">
  <rect x="0" y="0" width="1024" height="1024" fill="{PEACH}"/>
  <!-- Outer decorative ring inside GitHub circular crop -->
  <circle cx="512" cy="512" r="416" fill="{CREAM}" stroke="{INK}" stroke-width="26"/>
  <!-- Hard offset shadow plate -->
  <circle cx="528" cy="528" r="290" fill="{INK}"/>
  <circle cx="508" cy="508" r="290" fill="{WHITE}" stroke="{INK}" stroke-width="22"/>
  <!-- Crisp geometric HM monogram -->
  <g fill="none" stroke="{INK}" stroke-width="58" stroke-linecap="round" stroke-linejoin="round">
    <path d="M 318 394 L 318 622"/>
    <path d="M 318 508 L 468 508"/>
    <path d="M 468 394 L 468 622"/>
    <path d="M 468 394 L 584 552 L 700 394 L 700 622"/>
  </g>
  <!-- Signature coral accent dot -->
  <circle cx="718" cy="296" r="54" fill="{CORAL}" stroke="{INK}" stroke-width="20"/>
</svg>
"""


def build_credentials_card() -> str:
    # Compact warm editorial Certifications & Activities card (no CGPA / grades / phone)
    certs = [
        ("AWS Cloud Foundations", "Amazon Web Services · Credly Badge", PEACH, CORAL),
        ("GenAI using Watsonx", "IBM", SKY, BLUE),
        ("Machine Learning", "IBM", LAVENDER, PURPLE),
        ("MATLAB Onramp", "MathWorks", YELLOW, AMBER),
        ("IGNITE 3.4", "Wadhwani Foundation", MINT, GREEN),
    ]
    cert_tiles = []
    cx = 22
    widths = [242, 196, 178, 178, 224]
    for (title, org, bg, dot), w in zip(certs, widths):
        cert_tiles.append(
            f'<rect x="{cx + 2}" y="62" width="{w}" height="62" rx="11" fill="{INK}"/>'
            f'<rect x="{cx}" y="60" width="{w}" height="62" rx="11" fill="{bg}" stroke="{INK}" stroke-width="1.5"/>'
            f'<circle cx="{cx + 16}" cy="82" r="4" fill="{dot}" stroke="{INK}" stroke-width="0.9"/>'
            f'<text x="{cx + 27}" y="86" font-family="{SANS}" font-size="12.2" font-weight="800" fill="{INK}">{esc(title)}</text>'
            f'<text x="{cx + 14}" y="106" font-family="{SANS}" font-size="10.8" font-weight="600" fill="{MUTED}">{esc(org)}</text>'
        )
        cx += w + 13

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1120 206" width="1120" height="206" role="img" aria-label="Certifications and activities">
  {card_shell(0, 0, 1114, 200, rx=18, fill=CARD, shadow=5, stroke_w=2.0)}

  <!-- Header -->
  <g transform="translate(26, 20)">
    <rect x="0" y="2" width="18" height="14" rx="3" fill="none" stroke="{INK}" stroke-width="1.9"/>
    <path d="M5 9 L8 12 L13 6" fill="none" stroke="{CORAL}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  </g>
  <text x="54" y="34" font-family="{SANS}" font-size="17" font-weight="800" fill="{INK}">Certifications &amp; activities</text>
  {pill(904, 15, "5 Credentials · Active DSA", MINT, INK, w=188, h=24, dot=GREEN, font_size=10.8)}

  {"".join(cert_tiles)}

  <!-- Bottom Activities Strip -->
  <rect x="22" y="138" width="1070" height="40" rx="10" fill="{CREAM}" stroke="{INK}" stroke-width="1.35"/>
  <circle cx="42" cy="158" r="4" fill="{CORAL}"/>
  <text x="54" y="162" font-family="{SANS}" font-size="11.8" font-weight="700" fill="{INK}">ECS Expo presenter</text>
  <text x="176" y="162" font-family="{SANS}" font-size="11.6" fill="{MUTED}">— live AI/ML &amp; analytics project demos</text>
  <line x1="418" y1="149" x2="418" y2="167" stroke="#D5CBBF" stroke-width="1.2"/>
  <circle cx="436" cy="158" r="4" fill="{BLUE}"/>
  <text x="448" y="162" font-family="{SANS}" font-size="11.8" font-weight="700" fill="{INK}">AWS Credly badge</text>
  <text x="562" y="162" font-family="{SANS}" font-size="11.6" fill="{MUTED}">— verified cloud foundations</text>
  <line x1="744" y1="149" x2="744" y2="167" stroke="#D5CBBF" stroke-width="1.2"/>
  <circle cx="762" cy="158" r="4" fill="{AMBER}"/>
  <text x="774" y="162" font-family="{SANS}" font-size="11.8" font-weight="700" fill="{INK}">LeetCode @Hithesh2795</text>
  <text x="926" y="162" font-family="{SANS}" font-size="11.6" fill="{MUTED}">— DSA in Python</text>
</svg>
"""


def build_footer() -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1120 74" width="1120" height="74" role="img" aria-label="Hithesh Medasani footer">
  {card_shell(0, 0, 1114, 68, rx=14, fill=PEACH, shadow=4, stroke_w=1.8)}
  <g transform="translate(26, 20)">
    <rect x="0" y="0" width="28" height="28" rx="8" fill="{WHITE}" stroke="{INK}" stroke-width="1.6"/>
    <path d="M8.5 8.5 V19.5 M19.5 8.5 V19.5 M8.5 14 H19.5" fill="none" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"/>
    <circle cx="23.5" cy="5.5" r="3.4" fill="{CORAL}" stroke="{INK}" stroke-width="1.2"/>
  </g>
  <text x="68" y="39" font-family="{SANS}" font-size="13.5" font-weight="800" fill="{INK}">Hithesh Medasani</text>
  <text x="560" y="39" text-anchor="middle" font-family="{MONO}" font-size="11.5" font-weight="700" letter-spacing="1.6" fill="{INK}">ALWAYS BUILDING · ALWAYS EXPLORING · ALWAYS LEARNING</text>
  <text x="1086" y="39" text-anchor="end" font-family="{MONO}" font-size="11" font-weight="600" fill="{MUTED}">@Hithesh279</text>
</svg>
"""


def main() -> int:
    out_dir = pathlib.Path(__file__).resolve().parent.parent / "assets"
    out_dir.mkdir(parents=True, exist_ok=True)

    files = {
        "hero-card.svg": build_hero_card(),
        "stack-breakdown.svg": build_stack_card(),
        "timeline-card.svg": build_timeline_card(),
        "credentials-card.svg": build_credentials_card(),
        "footer-card.svg": build_footer(),
        "avatar-hm.svg": build_avatar(),
        "project-neuralsql.svg": build_project_card(
            "NeuralSQL v2.0",
            "Dual-Brain & Edge Text-to-SQL Engine",
            "PyTorch AST + offline Qwen-2.5-Coder (Ollama) with 500/500 structured SQL",
            "accuracy, 9 built-in DBs, live charts & browser WASM/WebGPU edge mode.",
            ["Python", "PyTorch", "Ollama", "Pyodide", "WebGPU", "WASM"],
            "Edge + LLM",
            PEACH,
            CORAL,
            [(46, BLUE), (38, CORAL), (16, AMBER)],
            "500/500 · LIVE",
        ),
        "project-guardiandrive.svg": build_project_card(
            "GuardianDrive AI",
            "Real-Time CPU Driver Safety Co-Pilot",
            "30 FPS target on CPU: MediaPipe EAR/PERCLOS, blink suppression, YOLOv8",
            "proximity filter, RF hybrid risk engine, WebSockets MJPEG & Maps alerts.",
            ["Python", "OpenCV", "MediaPipe", "YOLOv8", "FastAPI", "WS"],
            "Computer Vision",
            SKY,
            BLUE,
            [(52, BLUE), (36, CORAL), (12, AMBER)],
            "30 FPS CPU",
        ),
        "project-ecommerce.svg": build_project_card(
            "E-Commerce Customer Intel",
            "NLP, 11-Aspect ABSA & Personalization",
            "End-to-end DS/BI suite with negation-window sentiment, NMF topics, 4-strategy",
            "hybrid recommender, Star-Schema Power BI, FastAPI + Streamlit & pytest suite.",
            ["Python", "NLP", "FastAPI", "Streamlit", "Power BI"],
            "Data & BI",
            YELLOW,
            AMBER,
            [(58, BLUE), (24, CORAL), (18, AMBER)],
            "97/97 TESTS",
        ),
        "project-checkmate.svg": build_project_card(
            "CheckMate-RL",
            "Dual-Agent Self-Play Chess Arena",
            "Comparative deep RL study pitting Double Dueling DQN + PER (White) against",
            "PPO-LSTM + Entropy Annealing (Black), with Stockfish benchmarking & GUI.",
            ["Python", "PyTorch", "DQN", "PPO-LSTM", "Self-Play"],
            "Reinforcement Learning",
            LAVENDER,
            PURPLE,
            [(62, PURPLE), (26, BLUE), (12, CORAL)],
            "SELF-PLAY",
        ),
        "project-resumeiq.svg": build_project_card(
            "ResumeIQ (SmartResume)",
            "Multi-Provider LLM Candidate Evaluator",
            "Batch screens up to 50 PDF resumes via two-stage extraction + 1-100 semantic",
            "fit scoring across Gemini, Claude, OpenAI & Grok — kept local in SQLite.",
            ["FastAPI", "React 18", "JS", "LLMs", "SQLite"],
            "Agentic App",
            MINT,
            GREEN,
            [(36, BLUE), (34, AMBER), (30, GREEN)],
            "LOCAL PRIVATE",
        ),
        "project-pixelcraft.svg": build_project_card(
            "PixelCraft Studio",
            "Procedural 4K Wallpapers & Desktop App",
            "12 real-time HTML5 Canvas procedural algorithms paired with Wallhaven 4K",
            "search, hex-palette filters, 4K exports & 1-click wallpaper apply.",
            ["Python", "JS", "Canvas", "Vercel", ".exe"],
            "Creative Tool",
            STONE,
            CORAL,
            [(40, CORAL), (36, AMBER), (24, BLUE)],
            "WEB + .EXE",
        ),
    }

    for name, content in files.items():
        path = out_dir / name
        path.write_text(content, encoding="utf-8")
        print(f"Wrote {path.name} ({path.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
