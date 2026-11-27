"""Hero: dark, cinematic. A planet horizon with warm dawn light gliding along its rim.

SMIL only, so the preview renderer can scrub it frame by frame.
"""
import random
from pathlib import Path

T = 8.0
OUT = Path(__file__).resolve().parent.parent / "assets" / "hero.svg"
SANS = "'Inter Display','Inter','SF Pro Display','Segoe UI Variable Display','Segoe UI',-apple-system,'Helvetica Neue',Arial,sans-serif"

# planet: big circle whose top edge forms the horizon
CX, CY, R = 600, 1680, 1300  # top of rim at y = 380


def kt(pts):
    v = ";".join(str(p[1]) for p in pts)
    k = ";".join(f"{p[0] / T:.4f}" for p in pts)
    return v, k


def loop(attr, pts, spline=True):
    v, k = kt(pts)
    ks = ""
    if spline:
        ks = 'calcMode="spline" keySplines="' + ";".join([".45 0 .55 1"] * (len(pts) - 1)) + '"'
    return f'<animate attributeName="{attr}" dur="{T}s" repeatCount="indefinite" values="{v}" keyTimes="{k}" {ks}/>'


def once(attr, frm, to, begin, dur):
    return (f'<animate attributeName="{attr}" from="{frm}" to="{to}" begin="{begin}s" dur="{dur}s" fill="freeze" '
            f'calcMode="spline" keyTimes="0;1" keySplines=".2 .7 .2 1"/>')


def build():
    d, s = [], []
    # the hotspot glides left -> right -> left along the rim
    sweep = [(0, 0.36), (T / 2, 0.64), (T, 0.36)]
    sweep_cx = [(t, round(v * 1200)) for t, v in sweep]

    d.append('<clipPath id="frame"><rect width="1200" height="480" rx="16"/></clipPath>')
    # rim stroke: bright at the hotspot, falling off to the sides
    stops = []
    for off, op in ((-.30, 0), (-.12, .35), (0, 1), (.12, .35), (.30, 0)):
        anim = loop("offset", [(t, round(min(max(v + off, 0), 1), 4)) for t, v in sweep])
        stops.append(f'<stop offset="0" stop-color="#FFF4E0" stop-opacity="{op}">{anim}</stop>')
    d.append(f'<linearGradient id="rim" x1="0" x2="1200" y1="0" y2="0" gradientUnits="userSpaceOnUse">{"".join(stops)}</linearGradient>')
    # atmosphere above the rim
    d.append('<radialGradient id="atmo" cx=".5" cy=".5" r=".5">'
             '<stop stop-color="#FFD9A0" stop-opacity=".34"/><stop offset=".4" stop-color="#E9A45E" stop-opacity=".12"/>'
             '<stop offset="1" stop-color="#E9A45E" stop-opacity="0"/></radialGradient>')
    d.append('<radialGradient id="core" cx=".5" cy=".5" r=".5">'
             '<stop stop-color="#FFFFFF" stop-opacity=".95"/><stop offset=".35" stop-color="#FFE9C8" stop-opacity=".55"/>'
             '<stop offset="1" stop-color="#FFE9C8" stop-opacity="0"/></radialGradient>')
    # planet body: faint lit edge fading into black
    d.append(f'<radialGradient id="body" cx="{CX}" cy="{CY}" r="{R}" gradientUnits="userSpaceOnUse">'
             '<stop offset=".93" stop-color="#050507"/><stop offset=".992" stop-color="#14110E"/><stop offset="1" stop-color="#2A2219"/></radialGradient>')
    d.append('<filter id="soft" x="-20%" y="-200%" width="140%" height="500%"><feGaussianBlur stdDeviation="7"/></filter>')
    d.append('<filter id="sun" x="-50%" y="-200%" width="200%" height="500%"><feGaussianBlur stdDeviation="16"/></filter>')
    d.append('<filter id="wide" x="-20%" y="-200%" width="140%" height="500%"><feGaussianBlur stdDeviation="26"/></filter>')
    d.append('<filter id="focus"><feGaussianBlur stdDeviation="0"><animate attributeName="stdDeviation" from="9" to="0" begin="0s" dur="1.4s" fill="freeze" calcMode="spline" keyTimes="0;1" keySplines=".2 .7 .2 1"/></feGaussianBlur></filter>')
    d.append('<linearGradient id="vignette" x1="0" y1="0" x2="0" y2="480" gradientUnits="userSpaceOnUse">'
             '<stop stop-color="#000" stop-opacity=".0"/><stop offset=".6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".35"/></linearGradient>')

    s.append('<rect width="1200" height="480" fill="#040405"/>')

    # stars: sparse, still, a few breathe very slowly
    rnd = random.Random(7)
    for i in range(70):
        x, y = rnd.uniform(20, 1180), rnd.uniform(14, 330)
        if 300 < x < 900 and 90 < y < 290:  # keep the type area clean
            continue
        r = rnd.choice((.6, .7, .8, 1.0, 1.2))
        op = rnd.uniform(.12, .45)
        tw = ""
        if i % 6 == 0:
            ph = rnd.uniform(0, T)
            lo = round(op * .25, 3)
            tw = loop("opacity", [(0, op), (T / 2, lo), (T, op)])
        s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="#FFF8EE" opacity="{op:.2f}">{tw}</circle>')

    # gold light BEHIND the planet, rising vertically; the planet is drawn after and hides its base
    d.append('<radialGradient id="gold" cx=".5" cy=".5" r=".5">'
             '<stop stop-color="#FFD98A" stop-opacity=".55"/><stop offset=".35" stop-color="#E9A23B" stop-opacity=".22"/>'
             '<stop offset=".7" stop-color="#B8741F" stop-opacity=".06"/><stop offset="1" stop-color="#B8741F" stop-opacity="0"/></radialGradient>')
    d.append('<linearGradient id="goldRim" x1="0" x2="1200" y1="0" y2="0" gradientUnits="userSpaceOnUse">'
             '<stop offset=".18" stop-color="#E9A23B" stop-opacity="0"/><stop offset=".40" stop-color="#F3C063" stop-opacity=".55"/>'
             '<stop offset=".5" stop-color="#FFF1CF"/><stop offset=".60" stop-color="#F3C063" stop-opacity=".55"/>'
             '<stop offset=".82" stop-color="#E9A23B" stop-opacity="0"/></linearGradient>')
    d.append(f'<mask id="outside"><rect width="1200" height="480" fill="#fff"/><circle cx="{CX}" cy="{CY}" r="{R}" fill="#000"/></mask>')
    breathe = lambda lo, hi: loop("opacity", [(0, lo), (T / 2, hi), (T, lo)])
    rise = lambda a, b: loop("ry", [(0, a), (T / 2, b), (T, a)])
    # light rays fanning up from behind the planet, slowly swinging
    d.append('<linearGradient id="ray" x1="0" y1="382" x2="0" y2="40" gradientUnits="userSpaceOnUse">'
             '<stop stop-color="#FFE3A3" stop-opacity=".55"/><stop offset=".5" stop-color="#E9A23B" stop-opacity=".12"/>'
             '<stop offset="1" stop-color="#E9A23B" stop-opacity="0"/></linearGradient>')
    d.append('<filter id="rayblur" x="-50%" y="-20%" width="200%" height="140%"><feGaussianBlur stdDeviation="6"/></filter>')
    rays = []
    for k, (ang, w, op) in enumerate([(-58, 10, .5), (-40, 16, .7), (-24, 9, .55), (-10, 20, .9), (0, 12, 1),
                                      (11, 18, .85), (26, 10, .6), (41, 15, .7), (57, 9, .45)]):
        flick = loop("opacity", [(0, op), (T * (.25 + .05 * (k % 3)), op * .35), (T * .6, op), (T * .85, op * .5), (T, op)])
        rays.append(f'<path d="M600 382 L{600 - w} 20 L{600 + w} 20 Z" fill="url(#ray)" opacity="{op}" '
                    f'transform="rotate({ang} 600 382)">{flick}</path>')
    swing = (f'<animateTransform attributeName="transform" type="rotate" dur="{T}s" repeatCount="indefinite" '
             f'values="-5 600 382;5 600 382;-5 600 382" keyTimes="0;.5;1" calcMode="spline" keySplines=".45 0 .55 1;.45 0 .55 1"/>')
    s.append(f'<g filter="url(#rayblur)">{swing}{"".join(rays)}</g>')

    # the gold column: clearly rises and falls
    s.append(f'<ellipse cx="600" cy="380" rx="300" ry="330" fill="url(#gold)">{breathe(.45, 1)}{rise(200, 400)}</ellipse>')
    s.append(f'<ellipse cx="600" cy="380" rx="90" ry="250" fill="#FFD98A" opacity=".22" filter="url(#wide)">{breathe(.08, .4)}{rise(120, 320)}</ellipse>')
    s.append(f'<ellipse cx="600" cy="384" rx="360" ry="60" fill="#F3B44E" opacity=".45" filter="url(#wide)">{breathe(.25, .7)}</ellipse>')
    # the sun itself peeking over the rim
    s.append(f'<ellipse cx="600" rx="110" ry="26" fill="#FFF4D6" filter="url(#sun)" cy="398">'
             f'{loop("cy", [(0, 404), (T / 2, 390), (T, 404)])}{breathe(.5, 1)}</ellipse>')

    # planet in front: solid black, with a gold rim line and a halo that only spills outward
    s.append(f'<circle cx="{CX}" cy="{CY}" r="{R}" fill="#030304"/>')
    s.append(f'<circle cx="{CX}" cy="{CY}" r="{R}" stroke="url(#goldRim)" stroke-width="10" opacity=".7" filter="url(#soft)" mask="url(#outside)"/>')
    s.append(f'<circle cx="{CX}" cy="{CY}" r="{R}" stroke="url(#goldRim)" stroke-width="1.6"/>')
    s.append('<rect width="1200" height="480" fill="url(#vignette)"/>')

    # type: comes into focus once, then holds
    txt = (f'<text x="600" y="132" text-anchor="middle" font-family="{SANS}" font-size="15" fill="#8C8C94" letter-spacing=".2">'
           f'Founder at Regnum Tech Studio <tspan fill="#55555C">·</tspan> Surat, India</text>'
           f'<text x="600" y="214" text-anchor="middle" font-family="{SANS}" font-size="72" font-weight="600" letter-spacing="-2.6" fill="#F4F4F6">Abhishek Kansariwala</text>'
           f'<text x="600" y="266" text-anchor="middle" font-family="{SANS}" font-size="22" fill="#9A9AA3">Designing and engineering the future of wealth in India</text>')
    s.append(f'<g filter="url(#focus)" opacity="0">{once("opacity", 0, 1, 0, 1.4)}'
             f'<g transform="translate(0 10)"><animateTransform attributeName="transform" type="translate" from="0 10" to="0 0" begin="0s" dur="1.4s" fill="freeze" calcMode="spline" keyTimes="0;1" keySplines=".2 .7 .2 1"/>{txt}</g></g>')

    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="480" viewBox="0 0 1200 480" fill="none" role="img" '
            f'aria-label="Abhishek Kansariwala, founder at Regnum Tech Studio, Surat. Designing and engineering the future of wealth in India.">'
            f'<defs>{"".join(d)}</defs><g clip-path="url(#frame)">{"".join(s)}</g></svg>')


if __name__ == "__main__":
    OUT.write_text(build(), encoding="utf-8")
    print("wrote", OUT)
