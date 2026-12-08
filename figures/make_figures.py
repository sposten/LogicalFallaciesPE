#!/usr/bin/env python3
"""Generate 7 clean, print-ready SVG figures for:
The "Pro Enough" Guide to Logical Fallacies & Debate Strategies.

Run:
    python3 figures/make_figures.py
"""
from __future__ import annotations

from pathlib import Path
from xml.sax.saxutils import escape
import xml.etree.ElementTree as ET

OUT = Path(__file__).resolve().parent

FONT = "system-ui, -apple-system, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace"
INK = "#0f172a"
SLATE = "#475569"
MUTED = "#64748b"
LIGHT_BG = "#f8fafc"
BORDER = "#cbd5e1"
BLUE = "#2563eb"
BLUE_BG = "#eff6ff"
GREEN = "#16a34a"
GREEN_BG = "#f0fdf4"
RED = "#dc2626"
RED_BG = "#fef2f2"
AMBER = "#d97706"
AMBER_BG = "#fffbeb"
PURPLE = "#7c3aed"
PURPLE_BG = "#f5f3ff"


def svg_wrap(w: int, h: int, body: str, defs: str = "") -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" role="img" fill="{INK}">\n'
        f"  <defs>\n"
        f"    <style>\n"
        f"      text {{ font-family: {FONT}; }}\n"
        f"      .mono {{ font-family: {MONO}; }}\n"
        f"      .title {{ font-size: 14.5px; font-weight: 700; fill: {INK}; }}\n"
        f"      .subtitle {{ font-size: 11px; fill: {SLATE}; }}\n"
        f"      .sub {{ font-size: 11.5px; font-weight: 700; fill: {SLATE}; }}\n"
        f"      .lbl {{ font-size: 11px; font-weight: 700; fill: {INK}; }}\n"
        f"      .body {{ font-size: 10.5px; fill: {INK}; }}\n"
        f"      .sm {{ font-size: 10px; fill: {SLATE}; }}\n"
        f"      .hdr {{ font-size: 10.5px; font-weight: 700; fill: #ffffff; }}\n"
        f"    </style>\n"
        f'    <marker id="arrowBlue" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">\n'
        f'      <path d="M 0 1 L 10 5 L 0 9 z" fill="{BLUE}"/>\n'
        f"    </marker>\n"
        f'    <marker id="arrowSlate" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">\n'
        f'      <path d="M 0 1 L 10 5 L 0 9 z" fill="{SLATE}"/>\n'
        f"    </marker>\n"
        f'    <marker id="arrowGreen" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">\n'
        f'      <path d="M 0 1 L 10 5 L 0 9 z" fill="{GREEN}"/>\n'
        f"    </marker>\n"
        f'    <marker id="arrowRed" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">\n'
        f'      <path d="M 0 1 L 10 5 L 0 9 z" fill="{RED}"/>\n'
        f"    </marker>\n"
        f'    <marker id="arrowAmber" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">\n'
        f'      <path d="M 0 1 L 10 5 L 0 9 z" fill="{AMBER}"/>\n'
        f"    </marker>\n"
        f"{defs}\n"
        f"  </defs>\n"
        f'  <rect width="{w}" height="{h}" fill="#ffffff" stroke="{BORDER}" stroke-width="1" rx="8"/>\n'
        f"{body}\n"
        f"</svg>\n"
    )


def add_lines(
    parts: list[str],
    x: float,
    y: float,
    lines: list[str],
    cls: str = "sm",
    line_h: float = 14.5,
    anchor: str = "start",
    fill: str | None = None,
    weight: str | None = None,
) -> None:
    for i, line in enumerate(lines):
        attrs = f'x="{x}" y="{y + i * line_h}" class="{cls}" text-anchor="{anchor}"'
        if fill:
            attrs += f' fill="{fill}"'
        if weight:
            attrs += f' font-weight="{weight}"'
        parts.append(f"  <text {attrs}>{escape(line)}</text>")


def card(
    parts: list[str],
    x: int,
    y: int,
    w: int,
    h: int,
    header: str,
    lines: list[str],
    accent: str = BLUE,
    bg: str = BLUE_BG,
    header_h: int = 24,
) -> None:
    parts.append(
        f'  <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{bg}" stroke="{accent}" stroke-width="1.5"/>'
    )
    parts.append(
        f'  <rect x="{x}" y="{y}" width="{w}" height="{header_h}" rx="6" fill="{accent}"/>'
    )
    parts.append(
        f'  <rect x="{x}" y="{y + header_h - 5}" width="{w}" height="5" fill="{accent}"/>'
    )
    parts.append(
        f'  <text x="{x + 10}" y="{y + 16}" class="hdr">{escape(header)}</text>'
    )
    add_lines(parts, x + 10, y + header_h + 16, lines, cls="body", line_h=15)


def make_fig01_toulmin() -> str:
    w, h = 800, 430
    p: list[str] = []
    p.append(f'  <text x="24" y="30" class="title">The Toulmin Model of Argumentation (Six Working Parts)</text>')
    p.append(f'  <text x="24" y="48" class="subtitle">Map any real-world proposal into Grounds, Warrant, Backing, Qualifier, Claim, and Rebuttal.</text>')

    # 1. Grounds (left)
    card(
        p, 24, 72, 224, 108,
        "1. GROUNDS (Data / Evidence)",
        [
            "Observable facts you start from:",
            "Maplewood Corridor moves 42k",
            "daily trips; buses lose 19 min",
            "in mixed-traffic bottlenecks.",
        ],
        accent=BLUE, bg=BLUE_BG,
    )

    # 5. Qualifier (middle-top)
    card(
        p, 312, 76, 174, 96,
        "5. QUALIFIER",
        [
            "Limits claim strength:",
            '"In peak rush hours,',
            'very likely cuts travel',
            'time by 25% to 35%."',
        ],
        accent=PURPLE, bg=PURPLE_BG,
    )

    # 2. Claim (right)
    card(
        p, 536, 72, 240, 108,
        "2. CLAIM (Conclusion)",
        [
            "What you want accepted:",
            "Dedicated Bus Rapid Transit",
            "lanes will deliver faster, more",
            "reliable peak commutes.",
        ],
        accent=GREEN, bg=GREEN_BG,
    )

    # Main horizontal arrows: Grounds -> Qualifier -> Claim
    p.append(f'  <line x1="248" y1="122" x2="306" y2="122" stroke="{BLUE}" stroke-width="2.2" marker-end="url(#arrowBlue)"/>')
    p.append(f'  <text x="277" y="114" class="sm" text-anchor="middle" font-weight="700" fill="{BLUE}">SO</text>')
    p.append(f'  <line x1="486" y1="122" x2="530" y2="122" stroke="{GREEN}" stroke-width="2.2" marker-end="url(#arrowGreen)"/>')

    # 3. Warrant (center-middle)
    card(
        p, 152, 212, 304, 86,
        "3. WARRANT (The Reasoning Bridge)",
        [
            "Why Grounds justify Claim (often unstated):",
            "Separating transit from car traffic removes",
            "signal queuing and lane-merge delays.",
        ],
        accent=AMBER, bg=AMBER_BG,
    )
    # Arrow from Warrant up to Grounds->Qualifier bridge
    p.append(f'  <line x1="277" y1="212" x2="277" y2="132" stroke="{AMBER}" stroke-width="2" stroke-dasharray="5,3" marker-end="url(#arrowAmber)"/>')
    p.append(f'  <text x="285" y="198" class="sm" font-weight="700" fill="{AMBER}">SINCE</text>')

    # 4. Backing (bottom-left/center)
    card(
        p, 152, 326, 304, 82,
        "4. BACKING (Support for the Warrant)",
        [
            "Evidence that the Warrant itself holds up:",
            "Telemetry across 12 peer-city BRT lines",
            "shows 25% to 35% peak speed gains.",
        ],
        accent=SLATE, bg=LIGHT_BG,
    )
    p.append(f'  <line x1="304" y1="326" x2="304" y2="304" stroke="{SLATE}" stroke-width="2" marker-end="url(#arrowSlate)"/>')
    p.append(f'  <text x="314" y="318" class="sm" font-weight="700">BECAUSE</text>')

    # 6. Rebuttal (bottom-right)
    card(
        p, 502, 220, 274, 118,
        "6. REBUTTAL (Conditions of Exception)",
        [
            "When the Claim stops holding true:",
            "Unless camera enforcement fails and",
            "trucks double-park in the bus lane,",
            "or snow clearing lags behind traffic.",
            "Naming limits early builds trust.",
        ],
        accent=RED, bg=RED_BG,
    )
    # Arrow from Rebuttal up to Qualifier
    p.append(f'  <path d="M 502 260 L 474 260 L 474 178" fill="none" stroke="{RED}" stroke-width="2" stroke-dasharray="5,3" marker-end="url(#arrowRed)"/>')
    p.append(f'  <text x="480" y="206" class="sm" font-weight="700" fill="{RED}">UNLESS</text>')

    # Helpful footer box
    p.append(f'  <rect x="502" y="356" width="274" height="52" rx="6" fill="{LIGHT_BG}" stroke="{BORDER}" stroke-width="1"/>')
    add_lines(
        p, 512, 374,
        [
            "Pro Enough Audit Rule:",
            "Most hidden disagreements live in the",
            "Warrant (step 3) or unstated Rebuttals (step 6).",
        ],
        cls="sm", line_h=14,
    )

    return svg_wrap(w, h, "\n".join(p))


def make_fig02_valid_vs_sound() -> str:
    w, h = 780, 410
    p: list[str] = []
    p.append(f'  <text x="24" y="30" class="title">Validity vs. Soundness: Structure and Truth Are Independent</text>')
    p.append(f'  <text x="24" y="48" class="subtitle">Validity checks whether the conclusion follows from the premises; soundness requires valid form AND true premises.</text>')

    # Column headers
    p.append(f'  <rect x="150" y="68" width="296" height="28" rx="5" fill="{BLUE}"/>')
    p.append(f'  <text x="298" y="86" class="hdr" text-anchor="middle">VALID STRUCTURE (No Logical Leak)</text>')
    p.append(f'  <rect x="460" y="68" width="296" height="28" rx="5" fill="{RED}"/>')
    p.append(f'  <text x="608" y="86" class="hdr" text-anchor="middle">INVALID STRUCTURE (Logical Leak)</text>')

    # Row labels
    p.append(f'  <rect x="24" y="106" width="114" height="132" rx="6" fill="{LIGHT_BG}" stroke="{BORDER}"/>')
    add_lines(p, 81, 162, ["ALL PREMISES", "ARE TRUE"], cls="lbl", line_h=16, anchor="middle", fill=GREEN)

    p.append(f'  <rect x="24" y="250" width="114" height="132" rx="6" fill="{LIGHT_BG}" stroke="{BORDER}"/>')
    add_lines(p, 81, 304, ["AT LEAST ONE", "FALSE PREMISE"], cls="lbl", line_h=16, anchor="middle", fill=RED)

    # Quadrant 1: Valid + True = SOUND
    card(
        p, 150, 106, 296, 132,
        "SOUND ARGUMENT (Gold Standard)",
        [
            "Conclusion is GUARANTEED true.",
            "P1: All HTTP 5xx codes signal server errors.",
            "P2: Our API returned HTTP 503.",
            "C:  Therefore, a server error occurred.",
            "Status: Valid form + true inputs.",
        ],
        accent=GREEN, bg=GREEN_BG,
    )

    # Quadrant 2: Invalid + True
    card(
        p, 460, 106, 296, 132,
        "UNSOUND (Invalid Despite True Facts)",
        [
            "True premises do NOT fix broken logic.",
            "P1: If the server crashed, health check fails.",
            "P2: Health check failed.",
            "C:  Therefore, the server crashed. (Maybe DNS!)",
            "Status: Affirming the Consequent.",
        ],
        accent=RED, bg=RED_BG,
    )

    # Quadrant 3: Valid + False Premise
    card(
        p, 150, 250, 296, 132,
        "VALID, BUT UNSOUND (Garbage In)",
        [
            "Logic is airtight, but starting claim is false.",
            "P1: Every open-source repo is bug-free.",
            "P2: SQLite is an open-source repo.",
            "C:  Therefore, SQLite is bug-free.",
            "Status: Challenge Premise 1, not the math.",
        ],
        accent=AMBER, bg=AMBER_BG,
    )

    # Quadrant 4: Invalid + False Premise
    card(
        p, 460, 250, 296, 132,
        "INVALID & UNSOUND (Double Failure)",
        [
            "Broken structure AND false inputs.",
            "P1: All fast languages require manual memory.",
            "P2: Python does not require manual memory.",
            "C:  Therefore, Python cannot call C libraries.",
            "Status: Reject both premises and form.",
        ],
        accent=SLATE, bg=LIGHT_BG,
    )

    return svg_wrap(w, h, "\n".join(p))


def make_fig03_taxonomy() -> str:
    w, h = 820, 448
    p: list[str] = []
    p.append(f'  <text x="24" y="30" class="title">Field Taxonomy of Logical Fallacies</text>')
    p.append(f'  <text x="24" y="48" class="subtitle">Organize fallacies by what actually broke: structure, relevance, hidden assumptions, or evidence.</text>')

    # Root node
    p.append(f'  <rect x="260" y="64" width="300" height="32" rx="16" fill="{INK}"/>')
    p.append(f'  <text x="410" y="84" class="hdr" text-anchor="middle">FLAWED ARGUMENT (SPOT THE BREAKDOWN)</text>')

    # Connector trunk & branches
    p.append(f'  <line x1="410" y1="96" x2="410" y2="114" stroke="{SLATE}" stroke-width="1.8"/>')
    p.append(f'  <line x1="114" y1="114" x2="706" y2="114" stroke="{SLATE}" stroke-width="1.8"/>')
    centers = [114, 311, 509, 706]
    colors = [BLUE, RED, AMBER, GREEN]
    bgs = [BLUE_BG, RED_BG, AMBER_BG, GREEN_BG]
    titles = [
        "1. FORMAL & STATS",
        "2. RELEVANCE",
        "3. PRESUMPTION",
        "4. EVIDENCE & CAUSE",
    ]
    subtitles = [
        "Form or math fails",
        "Distracts from claim",
        "Rigs terms or options",
        "Leaps past the data",
    ]
    items = [
        [
            "- Affirming Consequent",
            "- Denying Antecedent",
            "- Undistributed Middle",
            "- Composition / Division",
            "- Base-Rate Neglect",
            "- Prosecutor's Fallacy",
            "- Simpson's Paradox",
        ],
        [
            "- Ad Hominem (3 types)",
            "- Poisoning the Well",
            "- Genetic Fallacy",
            "- Strawman",
            "- Red Herring",
            "- Whataboutism",
            "- Appeals to Fear / Pity",
        ],
        [
            "- Begging the Question",
            "- False Dilemma",
            "- Loaded Question",
            "- No True Scotsman",
            "- Moving Goalposts",
            "- Equivocation",
            "- Motte-and-Bailey",
        ],
        [
            "- Post Hoc Ergo Propter",
            "- Correlation = Cause",
            "- Slippery Slope",
            "- Hasty Generalization",
            "- Cherry-Picking",
            "- Appeal to Ignorance",
            "- False Authority / Crowd",
        ],
    ]

    for cx, col, bg, ttl, sub, lst in zip(centers, colors, bgs, titles, subtitles, items):
        p.append(f'  <line x1="{cx}" y1="114" x2="{cx}" y2="132" stroke="{col}" stroke-width="1.8" marker-end="url(#arrowSlate)"/>')
        x = cx - 90
        p.append(f'  <rect x="{x}" y="138" width="180" height="236" rx="6" fill="{bg}" stroke="{col}" stroke-width="1.5"/>')
        p.append(f'  <rect x="{x}" y="138" width="180" height="26" rx="6" fill="{col}"/>')
        p.append(f'  <rect x="{x}" y="159" width="180" height="5" fill="{col}"/>')
        p.append(f'  <text x="{cx}" y="155" class="hdr" text-anchor="middle">{escape(ttl)}</text>')
        p.append(f'  <text x="{cx}" y="180" class="sm" text-anchor="middle" font-weight="700" fill="{col}">{escape(sub)}</text>')
        p.append(f'  <line x1="{x + 12}" y1="189" x2="{x + 168}" y2="189" stroke="{col}" stroke-opacity="0.3" stroke-width="1"/>')
        add_lines(p, x + 12, 208, lst, cls="body", line_h=22)

    # Bottom reminder banner
    p.append(f'  <rect x="24" y="390" width="772" height="42" rx="6" fill="{LIGHT_BG}" stroke="{INK}" stroke-width="1.2"/>')
    p.append(f'  <text x="410" y="408" class="lbl" text-anchor="middle">Guardrail: The Fallacy Fallacy</text>')
    p.append(f'  <text x="410" y="423" class="sm" text-anchor="middle">Spotting a fallacy proves the argument is defective — NOT that the conclusion is automatically false. Ask for better evidence instead.</text>')

    return svg_wrap(w, h, "\n".join(p))


def make_fig04_motte_and_bailey() -> str:
    w, h = 800, 405
    p: list[str] = []
    p.append(f'  <text x="24" y="30" class="title">The Motte-and-Bailey Shell Game (and How to Pin It Down)</text>')
    p.append(f'  <text x="24" y="48" class="subtitle">Speakers enjoy the bold Bailey claim while unchallenged, then retreat to the boring Motte whenever pressed.</text>')

    # Left: The Motte (fortified hill + keep)
    p.append(f'  <path d="M 28 286 Q 168 218 308 286 Z" fill="#dcfce7" stroke="{GREEN}" stroke-width="1.5"/>')
    p.append(f'  <rect x="58" y="110" width="220" height="148" rx="6" fill="{GREEN_BG}" stroke="{GREEN}" stroke-width="2"/>')
    # Battlements
    for bx in (58, 106, 154, 202, 250):
        p.append(f'  <rect x="{bx}" y="100" width="28" height="12" fill="{GREEN}"/>')
    p.append(f'  <text x="168" y="132" class="lbl" text-anchor="middle" fill="{GREEN}">THE MOTTE (Safe Truism)</text>')
    add_lines(
        p, 72, 152,
        [
            "Easy to defend, almost trivial:",
            '"All I am saying is that we',
            'should verify our metrics',
            'before making big bets."',
            "",
            "Status: Nobody disagrees.",
        ],
        cls="body", line_h=16,
    )

    # Right: The Bailey (wide open courtyard)
    p.append(f'  <rect x="444" y="110" width="320" height="168" rx="8" fill="{RED_BG}" stroke="{RED}" stroke-width="2" stroke-dasharray="7,4"/>')
    p.append(f'  <text x="604" y="134" class="lbl" text-anchor="middle" fill="{RED}">THE BAILEY (Bold, Controversial Claim)</text>')
    add_lines(
        p, 462, 156,
        [
            "Valuable rhetorically, weak under scrutiny:",
            '"Our analytics dashboards are completely',
            'worthless, and product telemetry never',
            'predicts what users actually want!"',
            "",
            "Status: Broad, dramatic, unverified.",
        ],
        cls="body", line_h=16,
    )

    # Top arrow: Retreat (Bailey -> Motte)
    p.append(f'  <path d="M 442 152 C 392 126, 322 126, 276 152" fill="none" stroke="{RED}" stroke-width="2.2" marker-end="url(#arrowRed)"/>')
    p.append(f'  <rect x="288" y="96" width="136" height="32" rx="4" fill="#ffffff" stroke="{RED}" stroke-width="1"/>')
    p.append(f'  <text x="356" y="110" class="sm" text-anchor="middle" font-weight="700" fill="{RED}">1. Challenged!</text>')
    p.append(f'  <text x="356" y="122" class="sm" text-anchor="middle">Retreat to Motte</text>')

    # Bottom arrow: Re-advance (Motte -> Bailey)
    p.append(f'  <path d="M 276 226 C 322 252, 392 252, 442 226" fill="none" stroke="{AMBER}" stroke-width="2.2" marker-end="url(#arrowAmber)"/>')
    p.append(f'  <rect x="282" y="246" width="148" height="32" rx="4" fill="#ffffff" stroke="{AMBER}" stroke-width="1"/>')
    p.append(f'  <text x="356" y="260" class="sm" text-anchor="middle" font-weight="700" fill="{AMBER}">2. Critic backs off</text>')
    p.append(f'  <text x="356" y="272" class="sm" text-anchor="middle">Reclaim the Bailey</text>')

    # Bottom counter-strategy box
    p.append(f'  <rect x="24" y="308" width="752" height="78" rx="6" fill="{BLUE_BG}" stroke="{BLUE}" stroke-width="1.5"/>')
    p.append(f'  <text x="40" y="330" class="lbl" fill="{BLUE}">The Calm Counter-Move: Separate and Pin Both Claims</text>')
    add_lines(
        p, 40, 348,
        [
            '1. Grant the Motte explicitly: "Totally agree we should audit data quality before making big decisions."',
            '2. Pin the Bailey politely:    "Just to be clear, are we dropping the earlier claim that all telemetry is worthless,',
            '                               or do you still want to argue that one separately?"',
        ],
        cls="body", line_h=15.5,
    )

    return svg_wrap(w, h, "\n".join(p))


def make_fig05_base_rate() -> str:
    w, h = 800, 430
    p: list[str] = []
    p.append(f'  <text x="24" y="30" class="title">Base-Rate Neglect: Why a "99% Accurate" Test Can Be Wrong Half the Time</text>')
    p.append(f'  <text x="24" y="48" class="subtitle">Screening 1,000 people for a rare 1% condition (99% sensitivity, 99% specificity — exact math verified in code/logic_lab.py).</text>')

    # Top population box
    p.append(f'  <rect x="230" y="66" width="340" height="38" rx="6" fill="{INK}"/>')
    p.append(f'  <text x="400" y="83" class="hdr" text-anchor="middle">POPULATION SCREENED: 1,000 PEOPLE</text>')
    p.append(f'  <text x="400" y="97" class="sm" text-anchor="middle" style="fill:#e2e8f0">Base Rate (Prevalence) = 1.0%</text>')

    # Branch lines down to two groups
    p.append(f'  <path d="M 320 104 L 320 124 L 200 124 L 200 138" fill="none" stroke="{RED}" stroke-width="2" marker-end="url(#arrowRed)"/>')
    p.append(f'  <path d="M 480 104 L 480 124 L 600 124 L 600 138" fill="none" stroke="{BLUE}" stroke-width="2" marker-end="url(#arrowBlue)"/>')

    # Left group: 10 Truly Affected
    card(
        p, 40, 144, 320, 96,
        "TRULY AFFECTED: 10 people (1%)",
        [
            "Test sensitivity = 99% (catches almost all):",
            "  -> Positive test (True Positive):   9.9  (~10)",
            "  -> Negative test (False Negative):  0.1  (~0)",
        ],
        accent=RED, bg=RED_BG,
    )

    # Right group: 990 Truly Unaffected
    card(
        p, 440, 144, 320, 96,
        "TRULY UNAFFECTED: 990 people (99%)",
        [
            "Test false-alarm rate = 1% (99% specificity):",
            "  -> Positive test (False Positive):   9.9  (~10)",
            "  -> Negative test (True Negative):  980.1 (~980)",
        ],
        accent=BLUE, bg=BLUE_BG,
    )

    # Arrows converging into All Positives box
    p.append(f'  <path d="M 200 240 L 200 272 L 296 272" fill="none" stroke="{RED}" stroke-width="2" marker-end="url(#arrowRed)"/>')
    p.append(f'  <path d="M 600 240 L 600 272 L 504 272" fill="none" stroke="{AMBER}" stroke-width="2" marker-end="url(#arrowAmber)"/>')
    p.append(f'  <text x="190" y="264" class="sm" text-anchor="end" font-weight="700" fill="{RED}">9.9 True Positives</text>')
    p.append(f'  <text x="610" y="264" class="sm" text-anchor="start" font-weight="700" fill="{AMBER}">9.9 False Positives</text>')

    # Center badge: Total Positive Tests
    p.append(f'  <rect x="302" y="252" width="196" height="40" rx="6" fill="{AMBER_BG}" stroke="{AMBER}" stroke-width="1.8"/>')
    p.append(f'  <text x="400" y="269" class="lbl" text-anchor="middle">ALL POSITIVE TESTS: 19.8</text>')
    p.append(f'  <text x="400" y="284" class="sm" text-anchor="middle">(~20 people receive a positive result)</text>')

    # Visual 50/50 split bar
    p.append(f'  <line x1="400" y1="292" x2="400" y2="314" stroke="{SLATE}" stroke-width="1.8" marker-end="url(#arrowSlate)"/>')
    p.append(f'  <rect x="80" y="320" width="320" height="34" rx="4" fill="{GREEN}"/>')
    p.append(f'  <text x="240" y="341" class="hdr" text-anchor="middle">9.9 TRUE POSITIVES (50.0%)</text>')
    p.append(f'  <rect x="400" y="320" width="320" height="34" rx="4" fill="{AMBER}"/>')
    p.append(f'  <text x="560" y="341" class="hdr" text-anchor="middle">9.9 FALSE POSITIVES (50.0%)</text>')

    # Formula & takeaway footer
    p.append(f'  <rect x="40" y="368" width="720" height="46" rx="6" fill="{LIGHT_BG}" stroke="{BORDER}"/>')
    p.append(f'  <text x="400" y="387" class="lbl" text-anchor="middle">P(Affected | Positive Test) = 9.9 / (9.9 + 9.9) = 50.0%  (In 10,000 people: 99 true vs. 99 false positives)</text>')
    p.append(f'  <text x="400" y="404" class="sm" text-anchor="middle">Never confuse P(Positive | Affected) = 99% with P(Affected | Positive) = 50%. Always ask for the base rate.</text>')

    return svg_wrap(w, h, "\n".join(p))


def make_fig06_rapoport_steelman() -> str:
    w, h = 800, 415
    p: list[str] = []
    p.append(f'  <text x="24" y="30" class="title">Strawman Escalation vs. Rapoport\'s 4-Step Steelman Bridge</text>')
    p.append(f'  <text x="24" y="48" class="subtitle">Mocking a weak version of someone\'s view triggers defensiveness; steelmanning opens the door to real persuasion.</text>')

    # Track 1: Strawman Loop (top)
    p.append(f'  <rect x="24" y="66" width="752" height="148" rx="8" fill="{RED_BG}" stroke="{RED}" stroke-width="1.2"/>')
    p.append(f'  <text x="40" y="88" class="lbl" fill="{RED}">THE STRAWMAN ESCALATION LOOP (High Heat, Zero Movement)</text>')

    s_boxes = [
        (40, "1. Caricature", ["Distort opponent's", "claim into an easy", "target to mock."]),
        (224, "2. Defensiveness", ["Opponent feels", "misrepresented and", "stops listening."]),
        (408, "3. Counter-Attack", ["Opponent returns", "an equally unfair", "caricature of you."]),
        (592, "4. Deadlock", ["Both sides dig in;", "audience tunes out;", "decision stalls."]),
    ]
    for bx, ttl, lines in s_boxes:
        p.append(f'  <rect x="{bx}" y="102" width="160" height="82" rx="6" fill="#ffffff" stroke="{RED}" stroke-width="1.3"/>')
        p.append(f'  <text x="{bx + 10}" y="120" class="lbl" fill="{RED}">{escape(ttl)}</text>')
        add_lines(p, bx + 10, 138, lines, cls="sm", line_h=14.5)
    for x1, x2 in ((200, 220), (384, 404), (568, 588)):
        p.append(f'  <line x1="{x1}" y1="143" x2="{x2}" y2="143" stroke="{RED}" stroke-width="2" marker-end="url(#arrowRed)"/>')
    # Return loop arrow
    p.append(f'  <path d="M 672 184 L 672 200 L 120 200 L 120 188" fill="none" stroke="{RED}" stroke-width="1.5" stroke-dasharray="4,3" marker-end="url(#arrowRed)"/>')
    p.append(f'  <text x="400" y="197" class="sm" text-anchor="middle" fill="{RED}" font-weight="700">Cycle repeats louder</text>')

    # Track 2: Rapoport's 4 Rules (bottom)
    p.append(f'  <rect x="24" y="230" width="752" height="164" rx="8" fill="{GREEN_BG}" stroke="{GREEN}" stroke-width="1.2"/>')
    p.append(f'  <text x="40" y="252" class="lbl" fill="{GREEN}">RAPOPORT\'S 4-STEP STEELMAN BRIDGE (Earn Trust First, Critique Last)</text>')

    r_boxes = [
        (40, "Step 1: Re-Express", ["State their case so", "clearly they say:", '"Wish I put it', 'that way."'], BLUE),
        (224, "Step 2: Agreements", ["List every shared", "fact, goal, or", "constraint you", "already agree on."], GREEN),
        (408, "Step 3: Learned", ["Name something", "genuinely useful", "you learned from", "their argument."], PURPLE),
        (592, "Step 4: Critique", ["ONLY NOW offer", "your focused", "rebuttal on the", "core disagreement."], INK),
    ]
    for bx, ttl, lines, col in r_boxes:
        p.append(f'  <rect x="{bx}" y="266" width="160" height="96" rx="6" fill="#ffffff" stroke="{col}" stroke-width="1.5"/>')
        p.append(f'  <text x="{bx + 10}" y="284" class="lbl" fill="{col}">{escape(ttl)}</text>')
        add_lines(p, bx + 10, 302, lines, cls="sm", line_h=14.5)
    for x1, x2 in ((200, 220), (384, 404), (568, 588)):
        p.append(f'  <line x1="{x1}" y1="314" x2="{x2}" y2="314" stroke="{GREEN}" stroke-width="2" marker-end="url(#arrowGreen)"/>')

    p.append(f'  <text x="400" y="382" class="sm" text-anchor="middle" font-weight="700" fill="{GREEN}">Result: Lower defensiveness -> sharper focus on the real trade-off -> durable decision.</text>')

    return svg_wrap(w, h, "\n".join(p))


def make_fig07_flow_sheet() -> str:
    w, h = 820, 445
    p: list[str] = []
    p.append(f'  <text x="24" y="30" class="title">Debate Flow Sheet: Maplewood $120M BRT vs. Route 14 Highway Expansion</text>')
    p.append(f'  <text x="24" y="48" class="subtitle">Track each argument horizontally across speeches so dropped points, refutations, and final weighing stay visible.</text>')

    cols = [
        (24, 184, "1. AFFIRMATIVE (BRT)", BLUE, BLUE_BG),
        (220, 184, "2. NEGATIVE (HWY)", AMBER, AMBER_BG),
        (416, 184, "3. AFF REBUILD", GREEN, GREEN_BG),
        (612, 184, "4. IMPACT WEIGHING", INK, LIGHT_BG),
    ]
    for x, cw, hdr, col, bg in cols:
        p.append(f'  <rect x="{x}" y="66" width="{cw}" height="28" rx="5" fill="{col}"/>')
        p.append(f'  <text x="{x + cw/2}" y="84" class="hdr" text-anchor="middle">{escape(hdr)}</text>')

    rows = [
        (
            104, 102,
            ["Contention A: Commuters", "- 42,000 daily corridor trips", "- Dedicated BRT cuts peak", "  commute 28% (19 min saved)", "- Zero homes demolished"],
            ["Turn / Mitigation:", "- Buses miss 18% freight", "  truck traffic on Route 14", "- Winter cold may cut", "  projected ridership"],
            ["Rebuilt + Empirical:", "- Induced demand fills new", "  lanes in 5-7 yrs (no gain)", "- Heated stations + signal", "  priority keep winter flow"],
            ["Magnitude & Scope:", "BRT wins daily person-", "throughput (score 9 vs 5)", "and neighborhood preservation", "(score 8 vs 4)."],
        ),
        (
            216, 102,
            ["Contention B: Budget", "- Both plans cost $120M", "  upfront capital grant", "- BRT launches in 3 yrs", "  vs. 6 yrs for widening"],
            ["Counter-Contention:", "- BRT adds $11M/yr city", "  operating subsidy", "- Route 14 resurfacing", "  costs only $2.5M/yr"],
            ["Concede + Weigh:", "- Concede higher OpEx", "- Farebox recovers ~35%", "- Net ~$7.2M/yr buys 2x", "  person-capacity & speed"],
            ["Sustainability Trade-off:", "Negative wins 10-yr OpEx", "(score 8 vs 5). Council must", "weigh $7.2M/yr vs. recurring", "congestion losses."],
        ),
        (
            328, 98,
            ["Contention C: Freight", "- Not primary BRT goal", "- Suggests off-peak truck", "  windows + ramp metering"],
            ["Primary Advantage:", "- 6,800 regional freight", "  trucks/day use Route 14", "- Widening saves $14M/yr", "  in regional logistics delay"],
            ["Hybrid Compromise:", "- Keep $105M BRT core +", "  $15M freight ramp/merge", "  fixes at Exit 9 bottleneck"],
            ["Judge Decision Rule:", "Commuter goal -> BRT (7.55)", "Freight+OpEx -> Hwy (7.25)", "Hybrid solves bottleneck", "without 6-yr demolition."],
        ),
    ]

    for ry, rh, c1, c2, c3, c4 in rows:
        row_data = [c1, c2, c3, c4]
        for idx, ((x, cw, _, col, bg), lines) in enumerate(zip(cols, row_data)):
            p.append(f'  <rect x="{x}" y="{ry}" width="{cw}" height="{rh}" rx="5" fill="{bg}" stroke="{col}" stroke-width="1.2"/>')
            add_lines(p, x + 8, ry + 18, [lines[0]], cls="lbl", line_h=14, fill=col)
            add_lines(p, x + 8, ry + 34, lines[1:], cls="sm", line_h=14.5)
            if idx < 3:
                ax1 = x + cw + 1
                ax2 = cols[idx + 1][0] - 2
                ay = ry + rh / 2
                p.append(f'  <line x1="{ax1}" y1="{ay}" x2="{ax2}" y2="{ay}" stroke="{SLATE}" stroke-width="1.4" marker-end="url(#arrowSlate)"/>')

    return svg_wrap(w, h, "\n".join(p))


def main() -> None:
    generators = {
        "fig01_toulmin_model.svg": make_fig01_toulmin,
        "fig02_valid_vs_sound_matrix.svg": make_fig02_valid_vs_sound,
        "fig03_fallacy_taxonomy.svg": make_fig03_taxonomy,
        "fig04_motte_and_bailey.svg": make_fig04_motte_and_bailey,
        "fig05_base_rate_fallacy.svg": make_fig05_base_rate,
        "fig06_rapoport_steelman_flow.svg": make_fig06_rapoport_steelman,
        "fig07_debate_flow_sheet.svg": make_fig07_flow_sheet,
    }
    for filename, fn in generators.items():
        svg_text = fn()
        # Validate XML strictly before saving
        ET.fromstring(svg_text)
        out_path = OUT / filename
        out_path.write_text(svg_text, encoding="utf-8")
        print(f"Wrote {out_path.name} ({len(svg_text):,} bytes) - XML valid")


if __name__ == "__main__":
    main()
