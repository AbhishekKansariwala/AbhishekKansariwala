"""Black + gold section art for the profile README: project cards, stack panel, footer.

Every element carries the hero's signature: a small horizon arc with gold rim light.
IDs are prefixed per file so the SVGs can also be inlined together in a preview page.
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets"
SANS = "'Inter','SF Pro Display','Segoe UI Variable Display','Segoe UI',-apple-system,'Helvetica Neue',Arial,sans-serif"
MONO = "'JetBrains Mono','Cascadia Mono',Consolas,'SF Mono',Menlo,monospace"
BG, LINE, T1, T2, T3 = "#0A0A0B", "#1E1D1B", "#F4F4F6", "#9A9AA3", "#6B6862"

CARDS = [
    dict(slug="regnum-digital", kicker="Wealth platform", title="Regnum Digital",
         lines=["Mutual funds, insurance, PMS, AIFs, bonds and FDs",
                "in one app, for investors aged 18 to 28"],
         stack="Angular · .NET Core · MySQL · AWS"),
    dict(slug="irecord", kicker="Portfolio software", title="iRecord",
         lines=["Share accounting and portfolio management",
                "for Indian investors and their advisors"],
         stack="TypeScript · Web"),
    dict(slug="sip-platform", kicker="Distribution", title="RWPL SIP Engine",
         lines=["Income projections for a four-tier franchise",
                "network, with brokerage splits and GST"],
         stack="TypeScript · Supabase · Postgres"),
    dict(slug="market-pulse", kicker="Research", title="Regnum Market Pulse",
         lines=["Market reports and scanners that turn",
                "daily market data into a readable brief"],
         stack="TypeScript · Python"),
]


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def horizon_defs(p, cx, cy, r, glow_rx, glow_ry):
    return (f'<radialGradient id="{p}g" cx=".5" cy=".5" r=".5">'
            '<stop stop-color="#FFD98A" stop-opacity=".42"/><stop offset=".4" stop-color="#E9A23B" stop-opacity=".14"/>'
            '<stop offset="1" stop-color="#E9A23B" stop-opacity="0"/></radialGradient>'
            f'<linearGradient id="{p}rim" x1="{cx - r}" x2="{cx + r}" y1="0" y2="0" gradientUnits="userSpaceOnUse">'
            '<stop offset=".3" stop-color="#E9A23B" stop-opacity="0"/><stop offset=".5" stop-color="#FFF1CF"/>'
            '<stop offset=".7" stop-color="#E9A23B" stop-opacity="0"/></linearGradient>')


def horizon(p, cx, cy, r, glow_rx, glow_ry, top):
    return (f'<ellipse cx="{cx}" cy="{top}" rx="{glow_rx}" ry="{glow_ry}" fill="url(#{p}g)"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{BG}"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" stroke="url(#{p}rim)" stroke-width="1.2"/>')


def card(i, c):
    p = f"c{i}"
    # small horizon in the top-right corner: planet top at y=64
    cx, r, top = 372, 220, 64
    cy = top + r
    lines = "".join(f'<text x="28" y="{132 + k * 22}" font-family="{SANS}" font-size="14" fill="{T2}">{esc(l)}</text>'
                    for k, l in enumerate(c["lines"]))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="440" height="220" viewBox="0 0 440 220" fill="none">
<defs><clipPath id="{p}clip"><rect width="440" height="220" rx="16"/></clipPath>{horizon_defs(p, cx, cy, r, 150, 70)}</defs>
<g clip-path="url(#{p}clip)">
  <rect width="440" height="220" fill="{BG}"/>
  <g opacity=".9">{horizon(p, cx, cy, r, 150, 70, top)}</g>
</g>
<rect x=".5" y=".5" width="439" height="219" rx="15.5" stroke="{LINE}"/>
<text x="28" y="44" font-family="{SANS}" font-size="13" fill="{T3}">{esc(c["kicker"])}</text>
<text x="28" y="80" font-family="{SANS}" font-size="24" font-weight="600" letter-spacing="-.6" fill="{T1}">{esc(c["title"])}</text>
{lines}
<text x="28" y="196" font-family="{MONO}" font-size="12" fill="{T3}">{esc(c["stack"])}</text>
</svg>
'''


STACK = [
    ("Design", ["Figma", "Adobe XD", "Photoshop", "Illustrator"]),
    ("Frontend", ["Angular", "TypeScript", "React", "Flutter"]),
    ("Backend", [".NET Core · C#", "Node.js", "MySQL · Postgres", "Supabase"]),
    ("Infrastructure", ["AWS", "Cloudflare", "Docker", "Nginx"]),
]


def stack():
    cols = []
    for i, (head, items) in enumerate(STACK):
        x = 40 + i * 290
        rows = "".join(f'<text x="{x}" y="{96 + k * 30}" font-family="{SANS}" font-size="16" fill="{T1}">{esc(it)}</text>'
                       for k, it in enumerate(items))
        sep = f'<path d="M{x - 24} 40V196" stroke="{LINE}"/>' if i else ""
        cols.append(f'{sep}<text x="{x}" y="56" font-family="{MONO}" font-size="12" fill="#C9A35B">{esc(head)}</text>{rows}')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="236" viewBox="0 0 1200 236" fill="none">
<rect x=".5" y=".5" width="1199" height="235" rx="15.5" fill="{BG}" stroke="{LINE}"/>
{"".join(cols)}
</svg>
'''


def footer():
    p = "ft"
    cx, r, top = 600, 900, 112
    cy = top + r
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="180" viewBox="0 0 1200 180" fill="none">
<defs><clipPath id="{p}clip"><rect width="1200" height="180" rx="16"/></clipPath>{horizon_defs(p, cx, cy, r, 420, 90)}</defs>
<g clip-path="url(#{p}clip)">
  <rect width="1200" height="180" fill="#040405"/>
  {horizon(p, cx, cy, r, 420, 90, top)}
</g>
<text x="600" y="62" text-anchor="middle" font-family="{SANS}" font-size="18" fill="{T1}">Building from Surat, for India</text>
<text x="600" y="88" text-anchor="middle" font-family="{MONO}" font-size="12" fill="{T3}">regnum.co.in</text>
</svg>
'''


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for i, c in enumerate(CARDS):
        (OUT / f"card-{c['slug']}.svg").write_text(card(i, c), encoding="utf-8")
    (OUT / "stack.svg").write_text(stack(), encoding="utf-8")
    (OUT / "footer.svg").write_text(footer(), encoding="utf-8")
    print("wrote cards, stack, footer")
