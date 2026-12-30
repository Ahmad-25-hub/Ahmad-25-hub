"""Banner: rotating planet, portrait, and a ring of text orbiting in real perspective."""
import base64, math, random
from svgkit import *

PHRASES = ["AI-integrated web apps", "Production websites", "Tested & shipped", "Laravel & Next.js", "Based in Jakarta"]


def uri(name):
    return "data:image/webp;base64," + base64.b64encode((HERE / "img" / name).read_bytes()).decode()


def ring(cx, cy, R, size, tilt=9, D=1100, T=48, steps=60, phrases=PHRASES):
    a = math.radians(tilt)

    def proj(x, y, z):
        y, z = y * math.cos(a) + z * math.sin(a), -y * math.sin(a) + z * math.cos(a)
        k = D / (D - z)
        return cx + x * k, cy + y * k

    def frame(th, side):
        s, c = math.sin(th), math.cos(th)
        tx, tz = side * c, side * -s
        o = proj(R * s, 0, R * c)
        u = proj(R * s + tx, 0, R * c + tz)
        v = proj(R * s, 1, R * c)
        return "matrix(" + ",".join(f"{n:.3f}" for n in (u[0]-o[0], u[1]-o[1], v[0]-o[0], v[1]-o[1])) + f",{o[0]:.1f},{o[1]:.1f})"

    css = ""
    for name, side, top in (("rf", 1, 1), ("rb", -1, .34)):
        kf = ""
        for i in range(steps + 1):
            p = i / steps
            th = math.pi * (1 - 2 * p) if side == 1 else 2 * math.pi * (1 - p)
            face = math.cos(th) * side
            if face < -.12:
                if p in (0, 1): kf += f"{p*100:.0f}%{{opacity:0;transform:{frame(th, side)}}}"
                continue
            op = max(0, min(1, face * 2.6)) * top
            kf += f"{p*100:.2f}%{{opacity:{op:.2f};transform:{frame(th, side)}}}"
        css += f"@keyframes {name}{{{kf}}}.{name}{{animation:{name} {T}s linear infinite}}"

    circ = 2 * math.pi * R
    text = sum(SERIF.width(p, size) for p in phrases)
    gap = (circ - text) / (2 * len(phrases))
    glyphs, x = [], 0
    for p in phrases:
        for ch in p:
            w = SERIF.adv(ch, size)
            if ch != " ": glyphs.append((ch, x + w / 2))
            x += w
        x += gap; glyphs.append(("*", x)); x += gap
    defs, ids = "", {}
    for ch, _ in glyphs:
        if ch not in ids:
            ids[ch] = f"g{len(ids)}"
            d = star(0, -size * .27, size * .25) if ch == "*" else SERIF.d(ch, size, 0, 0, "middle")
            defs += f'<path id="{ids[ch]}" d="{d}"/>'
    front = back = ""
    for ch, px in glyphs:
        phi = px / circ
        fd, bd = (.5 - phi) % 1 * T, (.5 + phi) % 1 * T
        front += f'<use href="#{ids[ch]}" class="rf" style="animation-delay:-{fd:.2f}s"/>'
        back += f'<use href="#{ids[ch]}" class="rb" style="animation-delay:-{bd:.2f}s"/>'
    return css, defs, front, back


def hero(name, W, H, px, py, pr, ph, ptop, rc, R, rs, name_base, name_w, mobile=False):
    random.seed(7)
    pad = 24 if not mobile else 18
    rcss, rdefs, front, back = ring(px, rc, R, rs, D=R * 3.6)
    pw = ph * 264 / 450
    tw = pr * 2 * 960 / 360
    css = rcss + f"""
@keyframes spin{{to{{transform:translateX(-{tw:.1f}px)}}}}.spin{{animation:spin 70s linear infinite}}
@keyframes breathe{{50%{{opacity:.72}}}}.breathe{{animation:breathe 7s ease-in-out infinite}}
@keyframes tw{{50%{{opacity:.15}}}}.tw{{animation:tw 4s ease-in-out infinite}}
@keyframes tick{{to{{stroke-dashoffset:-400}}}}.tick{{animation:tick 26s linear infinite}}
@keyframes px{{from{{opacity:0}}}}.px{{animation:px .28s steps(2) both}}
@keyframes rise{{from{{transform:translateY({H-name_base+190}px)}}}}.rise{{animation:rise 1.1s cubic-bezier(.16,1,.3,1) both}}
@keyframes turn{{to{{transform:rotate(360deg)}}}}
@keyframes ping{{0%{{transform:scale(1);opacity:.7}}70%,to{{transform:scale(3.4);opacity:0}}}}.ping{{animation:ping 2.4s ease-out infinite;transform-box:fill-box;transform-origin:center}}
"""
    defs = rdefs + f"""
<radialGradient id="glow"><stop offset=".50" stop-color="#ff5a1f" stop-opacity=".85"/><stop offset=".60" stop-color="#ff4a12" stop-opacity=".38"/><stop offset=".78" stop-color="#c2330a" stop-opacity=".12"/><stop offset="1" stop-color="#7a1c04" stop-opacity="0"/></radialGradient>
<radialGradient id="shade" cx=".78" cy=".2" r=".88"><stop offset="0" stop-color="#ffd9b0" stop-opacity=".32"/><stop offset=".22" stop-color="#ff7a3a" stop-opacity="0"/><stop offset=".52" stop-color="#0a0304" stop-opacity=".58"/><stop offset=".95" stop-color="#070203" stop-opacity=".93"/></radialGradient>
<linearGradient id="floor" x2="0" y2="1"><stop offset="0" stop-color="{INK}" stop-opacity="0"/><stop offset="1" stop-color="{INK}"/></linearGradient>
<clipPath id="disc"><circle cx="{px}" cy="{py}" r="{pr}"/></clipPath>
<clipPath id="namebox"><rect y="{name_base-250}" width="{W}" height="{H-name_base+250}"/></clipPath>"""
    b = f'<rect width="{W}" height="{H}" fill="{INK}"/>'
    for i in range(70 if not mobile else 34):
        x, y, r = random.uniform(0, W), random.uniform(0, H * .72), random.choice([.6, .8, 1.1])
        cls = f' class="tw" style="animation-delay:-{random.uniform(0,4):.1f}s"' if i % 5 == 0 else ""
        b += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="{BONE}" opacity="{random.uniform(.15,.6):.2f}"{cls}/>'
    b += f'<circle class="breathe" cx="{px}" cy="{py}" r="{pr*1.95:.0f}" fill="url(#glow)"/>'
    img = uri("planet.webp")
    b += (f'<g clip-path="url(#disc)"><g class="spin"><image id="tex" href="{img}" x="{px-pr}" y="{py-pr}" width="{tw+.5:.1f}" height="{pr*2}" preserveAspectRatio="none"/>'
          f'<use href="#tex" x="{tw:.1f}"/></g><circle cx="{px}" cy="{py}" r="{pr}" fill="url(#shade)"/></g>'
          f'<circle cx="{px}" cy="{py}" r="{pr-.6}" fill="none" stroke="#ffb27a" stroke-opacity=".55" stroke-width="1.2"/>')
    ox, oy = R * .98, R * .60
    orbit = f"M{px-ox:.0f} {rc}a{ox:.0f} {oy:.0f} 0 1 1 {2*ox:.0f} 0a{ox:.0f} {oy:.0f} 0 1 1 {-2*ox:.0f} 0"
    b += f'<g transform="rotate(24 {px} {rc})"><path d="{orbit}" fill="none" stroke="{BONE}" stroke-opacity=".3" stroke-dasharray="1 7" stroke-linecap="round" stroke-width="1.6"/><circle r="4" fill="{BONE}"><animateMotion dur="22s" repeatCount="indefinite" path="{orbit}"/></circle></g>'
    b += f'<g transform="rotate(-6 {px} {rc})" fill="{BONE}">{back}</g>'
    # ticked ring around the planet: far half behind the portrait, near half in front
    rx, ry, yy = pr * 1.36, pr * .27, py + pr * .16

    def dial(sweep):
        half = f"M{px-rx:.0f} {yy:.0f}A{rx:.0f} {ry:.0f} 0 0 {sweep} {px+rx:.0f} {yy:.0f}"
        return f'<g transform="rotate(-16 {px} {yy:.0f})" fill="none" stroke="{ACCENT}" opacity="{.45 if sweep else 1}"><path d="{half}" stroke-width="1.1"/><path class="tick" d="{half}" stroke-width="9" stroke-dasharray="1.2 6.8" stroke-opacity=".75"/></g>'
    b += dial(1)
    # portrait, assembled from blocks on load
    x0, cols = px - pw / 2 - pw * .005, 9
    cell = pw / cols
    rows = math.ceil(ph / cell)
    mask = "".join(f'<rect class="px in" x="{x0+c*cell:.1f}" y="{ptop+r*cell:.1f}" width="{cell+.6:.1f}" height="{cell+.6:.1f}" style="animation-delay:{.25+random.random()*.9+(rows-r)*.035:.2f}s"/>' for r in range(rows) for c in range(cols))
    defs += f'<mask id="blocks" maskUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}"><g fill="#fff">{mask}</g></mask>'
    face = uri("portrait.webp")
    b += f'<image mask="url(#blocks)" href="{face}" x="{x0:.1f}" y="{ptop}" width="{pw:.1f}" height="{ph}"/>'
    b += dial(0)
    b += f'<g transform="rotate(-6 {px} {rc})" fill="{BONE}">{front}</g>'
    # name
    size = name_w / SANS6.width("AHMAD", 1, -.03)
    cap = size * .71
    b += f'<rect y="{name_base-cap-30:.0f}" width="{W}" height="{H-name_base+cap+30:.0f}" fill="url(#floor)" opacity=".9"/><g clip-path="url(#namebox)">'
    x = (W - name_w) / 2
    for i, ch in enumerate("AHMAD"):
        b += t(ch, round(x, 1), name_base, size, SANS6, extra=f'class="rise in" style="animation-delay:{.15+i*.07:.2f}s"')
        x += SANS6.adv(ch, size) - .03 * size
    b += "</g>"
    fs = 15 if not mobile else 14
    role, ry = (25 if not mobile else 18), name_base - cap - (20 if not mobile else 14)
    b += t("Software Engineer", pad, ry, role, SANS5)
    ww = SANS5.width("Web Developer", role)
    b += t("Web Developer", W - pad, ry, role, SANS5, anchor="end") + t("&", W - pad - ww - role * .25, ry, role * 1.15, SERIF, ACCENT, "end")
    b += f'<circle class="ping loop" cx="{pad+5}" cy="{pad+11}" r="4.5" fill="{ACCENT}"/><circle cx="{pad+5}" cy="{pad+11}" r="4.5" fill="{ACCENT}"/>'
    b += t("Open to internships", pad + 20, pad + 16, fs, SANS5)
    b += t("Jakarta, Indonesia", W - pad, pad + 16, fs, SANS, MUTE, "end")
    if not mobile:
        b += t("Computer Science", pad, pad + 48, fs, SANS, MUTE) + t("Universitas Negeri Jakarta", pad, pad + 69, fs, SANS, MUTE)
        sx, sy, sr = W - 82, 148, 46
        ringtxt = "EXASTI 2.0 WEB APP COMPETITION  "
        L = 2 * math.pi * (sr - 7)
        trk = (L - MONO.width(ringtxt, 9.5)) / len(ringtxt)
        g, pos = "", 0
        for ch in ringtxt:
            w = MONO.adv(ch, 9.5) + trk
            if ch != " ": g += f'<path transform="rotate({(pos+w/2)/L*360:.1f})" d="{MONO.d(ch, 9.5, 0, -(sr-7), "middle")}"/>'
            pos += w
        b += (f'<g transform="translate({sx} {sy})"><circle r="{sr+4}" fill="{INK}" fill-opacity=".85" stroke="{LINE}"/>'
              f'<g fill="{BONE}" style="animation:turn 24s linear infinite">{g}</g><circle r="26" fill="{ACCENT}"/>'
              + t("3rd", 0, 8, 26, SERIF, INK, "middle") + "</g>")
    save(name, W, H, b, css, "Ahmad, Software Engineer and Web Developer", defs)


if __name__ == "__main__":
    hero("hero.svg", 880, 600, px=440, py=205, pr=158, ph=490, ptop=58, rc=284, R=300, rs=31, name_base=574, name_w=836)
    hero("hero-mobile.svg", 400, 470, px=200, py=182, pr=112, ph=350, ptop=74, rc=246, R=165, rs=21, name_base=452, name_w=366, mobile=True)
