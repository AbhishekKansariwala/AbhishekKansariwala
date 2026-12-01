"""Black + sapphire section art for the profile README: project cards, stack panel, footer.

Every element carries the hero's signature: a small horizon arc whose rim light drifts slowly.
IDs are prefixed per file so the SVGs can also be inlined together in a preview page.
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets"
SANS = "'Inter','SF Pro Display','Segoe UI Variable Display','Segoe UI',-apple-system,'Helvetica Neue',Arial,sans-serif"
MONO = "'JetBrains Mono','Cascadia Mono',Consolas,'SF Mono',Menlo,monospace"
DEVA = "'Inter','Segoe UI','Nirmala UI','Kohinoor Devanagari','Noto Sans Devanagari',-apple-system,sans-serif"
ACCENT = "#5083C5"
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

# Public repos. "on X" credits the upstream project each one is built on.
OSS_FEATURE = dict(slug="sarthi", kicker="सारथी · charioteer", title="Sarthi",
                   lines=["MCP server that lets Claude work with your Zerodha and Dhan accounts.",
                          "Runs on your own machine, starts read-only, with order limits."],
                   quote="“What's my portfolio worth across Zerodha and Dhan?”",
                   stack="Go · MCP · MIT")
OSS = [
    dict(slug="sauda", kicker="सौदा · a trade", title="Sauda",
         lines=["One API and live feed for 30+ Indian brokers,",
                "with charts, option tools and no-code strategies"],
         stack="Python · TypeScript · on OpenAlgo · AGPL-3.0"),
    dict(slug="nazar", kicker="नज़र · sight", title="Nazar",
         lines=["Self-hosted web analytics with no cookies",
                "and a plain-language weekly insights card"],
         stack="TypeScript · Next.js · on Umami · MIT"),
    dict(slug="kosh", kicker="कोश · treasury", title="Kosh",
         lines=["Local-first envelope budgeting set up for India,",
                "with ₹ and lakh/crore grouping by default"],
         stack="TypeScript · on Actual Budget · MIT"),
    dict(slug="samvad", kicker="संवाद · conversation", title="Samvad",
         lines=["Self-hosted AI chat workspace, rebuilt for",
                "current Claude models and the new SDK"],
         stack="TypeScript · Supabase · on Chatbot UI · MIT"),
    dict(slug="prahari", kicker="प्रहरी · sentinel", title="Prahari",
         lines=["Uptime monitoring for sites, APIs and servers,",
                "with the timezone chosen at first setup"],
         stack="JavaScript · Vue · on Uptime Kuma · MIT"),
    dict(slug="rekha", kicker="रेखा · line", title="Rekha",
         lines=["Hand-drawn whiteboard with a gold ink mode",
                "that stays true on the dark canvas"],
         stack="TypeScript · on Excalidraw · MIT"),
]

LOGOS = Path(__file__).resolve().parent / "logos"  # marks copied from each repo


def logo(slug, p, x, y, size):
    """Inline a repo's own mark as a nested <svg>, with ids prefixed so cards never collide."""
    import re
    src = (LOGOS / f"{slug}.svg").read_text(encoding="utf-8")
    vb = re.search(r'viewBox="([^"]+)"', src).group(1)
    body = src[src.index(">", src.index("<svg")) + 1:src.rindex("</svg>")]
    body = re.sub(r"<title[^>]*>.*?</title>|<!--.*?-->", "", body, flags=re.S)
    body = re.sub(r'id="([^"]+)"', lambda m: f'id="{p}L{m[1]}"', body)
    body = re.sub(r"url\(#([^)]+)\)", lambda m: f"url(#{p}L{m[1]})", body)
    # every mark sits on the same tile; marks drawn without their own tile get inset to match
    box = f'x="{x + .5}" y="{y + .5}" width="{size - 1}" height="{size - 1}" rx="13.5"'
    inset = 9 if slug in ("nazar", "samvad") else 0
    m = size - 2 * inset
    return (f'<rect {box} fill="#0A0A0A"/>'
            f'<svg x="{x + inset}" y="{y + inset}" width="{m}" height="{m}" viewBox="{vb}">'
            f'{" ".join(body.split())}</svg><rect {box} stroke="#30363D"/>')


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def drift(values, dur, begin):
    """Slow back-and-forth SMIL loop; a negative begin staggers elements so they never move in step."""
    v = ";".join(str(x) for x in values)
    k = ";".join(f"{i / (len(values) - 1):.4f}" for i in range(len(values)))
    sp = ";".join([".45 0 .55 1"] * (len(values) - 1))
    return (f'dur="{dur}s" begin="{begin}s" repeatCount="indefinite" values="{v}" keyTimes="{k}" '
            f'calcMode="spline" keySplines="{sp}"')


def horizon_defs(p, cx, cy, r, glow_rx, glow_ry, dur=9, begin=0):
    # the rim hotspot glides along the arc, same motion language as the hero
    stops = []
    for off, col, op in ((-.2, "#2E7EE8", 0), (0, "#BDD7FA", 1), (.2, "#2E7EE8", 0)):
        vals = [round(.5 + off + d, 3) for d in (-.12, .12, -.12)]
        stops.append(f'<stop offset="{vals[0]}" stop-color="{col}" stop-opacity="{op}">'
                     f'<animate attributeName="offset" {drift(vals, dur, begin)}/></stop>')
    return (f'<radialGradient id="{p}g" cx=".5" cy=".5" r=".5">'
            '<stop stop-color="#81B3F5" stop-opacity=".42"/><stop offset=".4" stop-color="#2E7EE8" stop-opacity=".14"/>'
            '<stop offset="1" stop-color="#2E7EE8" stop-opacity="0"/></radialGradient>'
            f'<linearGradient id="{p}rim" x1="{cx - r}" x2="{cx + r}" y1="0" y2="0" gradientUnits="userSpaceOnUse">'
            f'{"".join(stops)}</linearGradient>')


def horizon(p, cx, cy, r, glow_rx, glow_ry, top, dur=9, begin=0):
    breathe = f'<animate attributeName="opacity" {drift([.55, 1, .55], dur, begin)}/>'
    return (f'<ellipse cx="{cx}" cy="{top}" rx="{glow_rx}" ry="{glow_ry}" fill="url(#{p}g)">{breathe}</ellipse>'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{BG}"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" stroke="url(#{p}rim)" stroke-width="1.2"/>')


def card(i, c, p=None, w=440):
    p = p or f"c{i}"
    # small horizon in the top-right corner: planet top at y=64
    cx, r, top = w - 68, 220, 64
    cy = top + r
    lines = "".join(f'<text x="28" y="{132 + k * 22}" font-family="{SANS}" font-size="14" fill="{T2}">{esc(l)}</text>'
                    for k, l in enumerate(c["lines"]))
    has = (LOGOS / f"{c['slug']}.svg").exists()
    mark = logo(c["slug"], p, 28, 30, 56) if has else ""
    tx, ky = (100, 52) if has else (28, 44)
    quote = (f'<text x="{w - 28}" y="196" text-anchor="end" font-family="{MONO}" font-size="13" fill="{ACCENT}">'
             f'{esc(c["quote"])}</text>') if c.get("quote") else ""
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="220" viewBox="0 0 {w} 220" fill="none">
<defs><clipPath id="{p}clip"><rect width="{w}" height="220" rx="16"/></clipPath>{horizon_defs(p, cx, cy, r, 150, 70, 9, -2.25 * i)}</defs>
<g clip-path="url(#{p}clip)">
  <rect width="{w}" height="220" fill="{BG}"/>
  <g opacity=".9">{horizon(p, cx, cy, r, 150, 70, top, 9, -2.25 * i)}</g>
</g>
<rect x=".5" y=".5" width="{w - 1}" height="219" rx="15.5" stroke="{LINE}"/>
{mark}<text x="{tx}" y="{ky}" font-family="{DEVA}" font-size="13" fill="{T3}">{esc(c["kicker"])}</text>
<text x="{tx}" y="80" font-family="{SANS}" font-size="24" font-weight="600" letter-spacing="-.6" fill="{T1}">{esc(c["title"])}</text>
{lines}{quote}
<text x="28" y="196" font-family="{MONO}" font-size="12" fill="{T3}">{esc(c["stack"])}</text>
</svg>
'''


STACK = [
    ("Design", ["Figma", "Adobe XD", "Photoshop", "Illustrator"]),
    ("Frontend", ["Angular", "TypeScript", "React · Next.js", "Flutter"]),
    ("Backend", [".NET Core · C#", "Go · Python", "Node.js", "MySQL · Postgres"]),
    ("Infra and AI", ["AWS · Cloudflare", "Docker · Nginx", "Supabase", "Claude API · MCP"]),
]


def stack():
    cols = []
    for i, (head, items) in enumerate(STACK):
        x = 40 + i * 290
        rows = "".join(f'<text x="{x}" y="{96 + k * 30}" font-family="{SANS}" font-size="16" fill="{T1}">{esc(it)}</text>'
                       for k, it in enumerate(items))
        sep = f'<path d="M{x - 24} 40V196" stroke="{LINE}"/>' if i else ""
        cols.append(f'{sep}<text x="{x}" y="56" font-family="{MONO}" font-size="12" fill="#5083C5">{esc(head)}</text>{rows}')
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
<defs><clipPath id="{p}clip"><rect width="1200" height="180" rx="16"/></clipPath>{horizon_defs(p, cx, cy, r, 420, 90, 12)}</defs>
<g clip-path="url(#{p}clip)">
  <rect width="1200" height="180" fill="#040405"/>
  {horizon(p, cx, cy, r, 420, 90, top, 12)}
</g>
<text x="600" y="62" text-anchor="middle" font-family="{SANS}" font-size="18" fill="{T1}">Building from Surat, for India</text>
<text x="600" y="88" text-anchor="middle" font-family="{MONO}" font-size="12" fill="{T3}">regnum.co.in</text>
</svg>
'''


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for i, c in enumerate(CARDS):
        (OUT / f"card-{c['slug']}.svg").write_text(card(i, c), encoding="utf-8")
    (OUT / "oss-sarthi.svg").write_text(card(0, OSS_FEATURE, "o0", 900), encoding="utf-8")
    for i, c in enumerate(OSS, 1):
        (OUT / f"oss-{c['slug']}.svg").write_text(card(i, c, f"o{i}"), encoding="utf-8")
    (OUT / "stack.svg").write_text(stack(), encoding="utf-8")
    (OUT / "footer.svg").write_text(footer(), encoding="utf-8")
    print("wrote cards, open-source cards, stack, footer")
