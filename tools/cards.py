"""Project cards, stack panel and link buttons."""
import random
from svgkit import *


def wave(n, x, y, w, color, seed=3):
    random.seed(seed); g = ""; step = w / n
    for i in range(n):
        h = 6 + 30 * abs(math_sin(i * .55)) * random.uniform(.5, 1) + random.uniform(0, 5)
        g += f'<rect class="bar loop" x="{x+i*step:.1f}" y="{y-h/2:.1f}" width="{step*.45:.1f}" height="{h:.1f}" rx="1.5" fill="{color}" style="animation-delay:-{random.uniform(0,1):.2f}s"/>'
    return g


def math_sin(v):
    import math
    return math.sin(v)


def caption(w, h, title, line, stack, color, link=True, size=34):
    y = h - 84
    b = t(title, 26, y, size, SANS6, track=-.6)
    if link:
        b += f'<circle cx="{w-42}" cy="{y-11}" r="17" fill="{color}"/>' + arrow(w - 47.5, y - 5.5, 11, INK, 2)
    return b + t(line, 26, y + 29, 16) + t(stack, 26, y + 55, 14.5, fill="#a9a5a0")


def rujuk():
    W, H, C, C2, T = 432, 400, "#ff2d55", "#7fe7ff", 10
    css = f"""@keyframes bar{{50%{{transform:scaleY(.35)}}}}.bar{{animation:bar .9s ease-in-out infinite;transform-box:fill-box;transform-origin:center}}
@keyframes soap{{0%,14%{{fill-opacity:.12}}20%,94%{{fill-opacity:1}}100%{{fill-opacity:.12}}}}.soap{{animation:soap {T}s linear infinite}}
@keyframes ltr{{0%,14%{{fill:{C2}}}20%,94%{{fill:#05121a}}100%{{fill:{C2}}}}}.ltr{{animation:ltr {T}s linear infinite}}
@keyframes dim{{0%,40%{{opacity:.85}}50%,94%{{opacity:.2}}100%{{opacity:.85}}}}.dim{{animation:dim {T}s linear infinite}}
@keyframes route{{0%,54%{{stroke-dashoffset:1}}76%,94%{{stroke-dashoffset:0;opacity:1}}100%{{stroke-dashoffset:0;opacity:0}}}}.route{{animation:route {T}s ease-in-out infinite}}
@keyframes hit{{0%,74%{{transform:scale(0)}}79%{{transform:scale(1.25)}}83%,94%{{transform:scale(1);opacity:1}}100%{{transform:scale(1);opacity:0}}}}.hit{{animation:hit {T}s ease-out infinite;transform-box:fill-box;transform-origin:center}}"""
    b = f'<rect width="{W}" height="{H}" fill="#05161f"/>' + wave(26, 28, 58, 176, C)
    for i, ch in enumerate("SOAP"):
        x = 226 + i * 46
        dl = f'style="animation-delay:{i*.5}s"'
        b += f'<rect class="soap loop" x="{x}" y="38" width="40" height="40" rx="5" fill="{C2}" {dl}/>' + t(ch, x + 20, 65.5, 21, SANS6, "#05121a", "middle", extra=f'class="ltr loop" {dl}')
    cols, rows, sx, sy, x0, y0 = 25, 8, 15.6, 18, 29, 112
    pick, fits = (18, 2), {(3, 1), (6, 5), (9, 2), (11, 6), (14, 4), (16, 0), (21, 5), (23, 2), (8, 0), (20, 7), (13, 1)}
    off = on = ""
    for r in range(rows):
        for c in range(cols):
            x, y = x0 + c * sx, y0 + r * sy
            if (c, r) == pick: tx, ty = x, y; on += f'<circle cx="{x:.1f}" cy="{y}" r="3.6"/>'
            elif (c, r) in fits: on += f'<circle cx="{x:.1f}" cy="{y}" r="3.6"/>'
            else: off += f'<circle cx="{x:.1f}" cy="{y}" r="2.7"/>'
    b += f'<g class="dim loop" fill="{C2}" opacity=".2">{off}</g><g fill="{C2}">{on}</g>'
    gx = lambda c: x0 + (c + .5) * sx
    gy = lambda r: y0 + (r + .5) * sy
    p = f"M{x0} {y0+7*sy}H{gx(4):.1f}V{gy(3)}H{gx(11):.1f}V{gy(4)}H{gx(15):.1f}V{gy(2)}H{tx:.1f}V{ty}"
    b += f'<path class="route loop" d="{p}" pathLength="1" stroke-dasharray="1" fill="none" stroke="{C}" stroke-width="3.2" stroke-linejoin="round" stroke-linecap="round"/>'
    b += f'<circle cx="{x0}" cy="{y0+7*sy}" r="6" fill="{C}"/><g class="hit loop"><circle cx="{tx:.1f}" cy="{ty}" r="12" fill="{C}"/><path d="M{tx-6:.1f} {ty}h12M{tx:.1f} {ty-6}v12" stroke="#fff" stroke-width="3"/></g>'
    b += caption(W, H, "RujukCepat", "Voice report to the right emergency room", "Next.js, Supabase, Gemini API", C)
    save("rujukcepat.svg", W, H, b, css, "RujukCepat: emergency referral PWA")


def taskflow():
    W, H, C, C2, T = 432, 400, "#7b5cff", "#d4c6ff", 9
    css = f"""@keyframes type{{0%,3%{{transform:scaleX(0)}}18%,100%{{transform:scaleX(1)}}}}.type{{animation:type {T}s steps(24) infinite;transform-origin:42px 0}}
@keyframes fly{{0%,20%{{transform:translate(var(--x),var(--y)) scale(.3);opacity:0}}23%{{opacity:1}}30%,90%{{transform:none;opacity:1}}95%,100%{{transform:none;opacity:0}}}}.fly{{animation:fly {T}s cubic-bezier(.16,1,.3,1) infinite both}}"""
    msg = "Plan our launch: 20 tasks"
    mw = SANS5.width(msg, 17)
    defs = f'<clipPath id="tp"><rect class="type loop" x="42" y="24" width="{mw+4:.0f}" height="40"/></clipPath>'
    b = f'<rect width="{W}" height="{H}" fill="#120b2b"/><path d="M36 26H{mw+58:.0f}a10 10 0 0 1 10 10V54a10 10 0 0 1-10 10H40L26 74V36a10 10 0 0 1 10-10Z" fill="{C}"/><g clip-path="url(#tp)">' + t(msg, 43, 51, 17, SANS5, "#fff") + "</g>"
    cw, i = 120, 0
    for c, (name, n, op) in enumerate((("To do", 7, 1), ("In progress", 7, .72), ("Done", 6, .42))):
        x = 26 + c * (cw + 10)
        b += t(name, x, 101, 14, SANS5, C2)
        for r in range(n):
            y = 111 + r * 21.4
            random.seed(i * 5 + 1)
            lw = random.randint(38, 84)
            b += (f'<g class="fly loop" style="--x:{150-x-cw/2:.0f}px;--y:{45-y:.0f}px;animation-delay:{i*.09:.2f}s;transform-origin:{x+cw/2}px {y+8}px">'
                  f'<rect x="{x}" y="{y:.1f}" width="{cw}" height="17" rx="4" fill="{C2}" fill-opacity="{op}"/><rect x="{x+8}" y="{y+6.5:.1f}" width="{lw}" height="4" rx="2" fill="#120b2b" fill-opacity=".75"/></g>')
            i += 1
    assert i == 20
    b += caption(W, H, "TaskFlow", "Chat to create up to 20 tasks at once", "React, PHP, MySQL, Gemini API", C2)
    save("taskflow.svg", W, H, b, css, "TaskFlow: AI-assisted team Kanban", defs)


def bayt():
    W, H, C, T = 432, 400, "#3ddc84", 8
    css = f"""@keyframes ok{{0%,8%{{transform:scale(0)}}13%{{transform:scale(1.2)}}16%,92%{{transform:scale(1)}}97%,100%{{transform:scale(0)}}}}.ok{{animation:ok {T}s ease-out infinite both;transform-box:fill-box;transform-origin:center}}
@keyframes grow{{0%,8%{{transform:scaleY(0)}}70%,92%{{transform:scaleY(1);opacity:1}}97%,100%{{transform:scaleY(1);opacity:0}}}}.grow{{animation:grow {T}s linear infinite;transform-origin:0 57px}}
@keyframes scan{{0%,100%{{transform:translateY(0)}}50%{{transform:translateY(46px)}}}}.scan{{animation:scan 2.6s ease-in-out infinite}}
@keyframes bob{{50%{{transform:translateY(-6px)}}}}.bob{{animation:bob 4s ease-in-out infinite}}"""
    b = f'<rect width="{W}" height="{H}" fill="#04190e"/>'
    steps = ["Payment verified", "Stock reserved", "Label printed", "Courier tracked"]
    b += f'<path d="M39 57V207" stroke="{C}" stroke-opacity=".25" stroke-width="2"/><path class="grow loop" d="M39 57V207" stroke="{C}" stroke-width="2"/>'
    for i, s in enumerate(steps):
        y = 57 + i * 50
        b += f'<circle cx="39" cy="{y}" r="12" fill="#04190e" stroke="{C}" stroke-opacity=".5" stroke-width="1.5"/><g class="ok loop" style="animation-delay:{i*1.35:.2f}s"><circle cx="39" cy="{y}" r="12" fill="{C}"/><path d="M33.5 {y}l4 4.2 7.5-8" fill="none" stroke="#04190e" stroke-width="2.6"/></g>' + t(s, 62, y + 5.5, 16, SANS5)
    # parcel: three planes, lit from the upper left
    cx, cy, a, z = 314, 92, 86, 100
    k = a * .5
    b += f'<ellipse cx="{cx}" cy="{cy+k+z+8}" rx="92" ry="13" fill="#000" opacity=".35"/><g class="bob">'
    b += f'<path d="M{cx} {cy-k}L{cx+a} {cy}L{cx} {cy+k}L{cx-a} {cy}Z" fill="#a6f5c8"/><path d="M{cx-a} {cy}L{cx} {cy+k}V{cy+k+z}L{cx-a} {cy+z}Z" fill="{C}"/><path d="M{cx+a} {cy}L{cx} {cy+k}V{cy+k+z}L{cx+a} {cy+z}Z" fill="#1c9a56"/>'
    q = .16
    b += f'<path d="M{cx-a*(.5+q)} {cy-k*(.5-q)}L{cx-a*(.5-q)} {cy-k*(.5+q)}L{cx+a*(.5+q)} {cy+k*(.5-q)}L{cx+a*(.5-q)} {cy+k*(.5+q)}Z" fill="#04190e" fill-opacity=".22"/>'
    random.seed(11)
    bars, x = "", 8
    while x < 60:
        w = random.choice([1.6, 1.6, 3, 4.4]); bars += f'<rect x="{x:.1f}" y="10" width="{w}" height="34"/>'; x += w + random.choice([1.8, 2.6])
    b += (f'<g transform="matrix(1 .5 0 1 {cx-a+9} {cy+18})"><rect width="68" height="66" rx="2" fill="#f3fff8"/><g fill="#04190e">{bars}<rect x="8" y="50" width="40" height="3.4"/><rect x="8" y="57" width="26" height="3.4"/></g>'
          f'<rect class="scan loop" x="-4" y="6" width="76" height="2.6" fill="{ACCENT}"/></g></g>')
    b += caption(W, H, "BaytMart", "Checkout to courier, with safe webhooks", "Laravel, MySQL, Midtrans, Biteship", C, link=False)
    save("baytmart.svg", W, H, b, css, "BaytMart: single-vendor e-commerce")


def fmipa():
    W, H, C, C2 = 432, 400, "#2f7bff", "#a8d8ff"
    css = "@keyframes scroll{0%,12%{transform:none}45%,60%{transform:translateY(-74px)}92%,100%{transform:none}}.scroll{animation:scroll 11s cubic-bezier(.6,0,.3,1) infinite}@keyframes load{0%{transform:scaleX(0)}40%,80%{transform:scaleX(1);opacity:1}100%{transform:scaleX(1);opacity:0}}.load{animation:load 5.5s ease-out infinite}"
    b, defs = f'<rect width="{W}" height="{H}" fill="#04112e"/>', ""
    names = ["FMIPA UNJ", "Biology", "Mathematics Education", "Biology Education"]
    shades = [C, "#1fa7c9", "#6a6cf0", "#2b9bff"]
    w, h = 185, 100
    for i, n in enumerate(names):
        x, y = 26 + (i % 2) * (w + 10), 26 + (i // 2) * (h + 10)
        c = shades[i]
        defs += f'<clipPath id="w{i}"><path d="M{x} {y+25}h{w}v{h-31}a6 6 0 0 1-6 6h-{w-12}a6 6 0 0 1-6-6Z"/></clipPath>'
        b += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="#eaf3ff"/>' + t(n, x + 10, y + 17.5, 13, SANS6, "#04112e")
        px = x + 10; py = y + 25; iw = w - 20
        page = f'<rect x="{x}" y="{py}" width="{w}" height="46" fill="{c}"/><path d="M{x} {py+46}V{py+34}Q{x+w*.3} {py+16} {x+w*.55} {py+32}T{x+w} {py+22}V{py+46}Z" fill="#04112e" fill-opacity=".22"/><rect x="{px}" y="{py+10}" width="{74+i*9}" height="7" rx="2" fill="#fff"/><rect x="{px}" y="{py+22}" width="52" height="4" rx="2" fill="#fff" fill-opacity=".7"/>'
        for k in range(3):
            kx = px + k * (iw + 6) / 3
            page += f'<rect x="{kx:.1f}" y="{py+54}" width="{(iw-12)/3:.1f}" height="34" rx="3" fill="{C2}"/><rect x="{kx:.1f}" y="{py+93}" width="{(iw-12)/3*.8:.1f}" height="4" rx="2" fill="#04112e" fill-opacity=".45"/>'
        page += "".join(f'<rect x="{px}" y="{py+108+k*9}" width="{iw*(1-.13*k):.0f}" height="4" rx="2" fill="#04112e" fill-opacity=".25"/>' for k in range(4))
        b += f'<g clip-path="url(#w{i})"><g class="scroll loop" style="animation-delay:{-i*2.6:.1f}s">{page}</g></g><rect class="load loop" x="{x}" y="{y+23.5}" width="{w}" height="2.5" fill="{ACCENT}" style="transform-origin:{x}px 0;animation-delay:{-i*1.3:.1f}s"/>'
    b += caption(W, H, "FMIPA UNJ", "Four websites for a university faculty", "WordPress, UI/UX, migration, server upkeep", C2)
    save("fmipa-unj.svg", W, H, b, css, "FMIPA UNJ: four institutional websites", defs)


def nadi(mobile=False):
    W, H = (880, 350) if not mobile else (400, 520)
    C, C2, T = ACCENT, "#ffc38a", 9
    ox, oy, sc = (386, 28, 1) if not mobile else (18, 20, .78)
    css = f"""@keyframes beat{{to{{stroke-dashoffset:-1}}}}.beat{{animation:beat 3.2s linear infinite}}
@keyframes up{{0%,4%{{transform:scaleY(.12)}}30%,92%{{transform:scaleY(1)}}100%{{transform:scaleY(.12)}}}}.up{{animation:up {T}s cubic-bezier(.16,1,.3,1) infinite}}
@keyframes ask{{0%,38%{{opacity:0;transform:translateY(8px)}}44%,94%{{opacity:1;transform:none}}100%{{opacity:0}}}}.ask{{animation:ask {T}s ease-out infinite both}}"""
    b = f'<rect width="{W}" height="{H}" fill="#210a03"/><g transform="translate({ox} {oy}) scale({sc})">'
    # 460 x 294 diagram: three channels feeding one dashboard
    px, pw = 206, 260
    for i, s in enumerate(("TikTok Seller CSV", "Shopee XLSX", "Offline entries")):
        y = 34 + i * 98
        p = f"M158 {y+18}C186 {y+18} 180 147 {px} 147"
        b += f'<path d="{p}" fill="none" stroke="{C}" stroke-opacity=".45" stroke-width="2"/>'
        for k in range(3):
            b += f'<circle r="4" fill="{C2}"><animateMotion dur="2.4s" begin="-{k*.8+i*.27:.2f}s" repeatCount="indefinite" path="{p}"/></circle>'
        b += f'<rect y="{y}" width="158" height="37" rx="6" fill="{C2}"/>' + t(s, 79, y + 24, 15.5 if not mobile else 17, SANS5, "#210a03", "middle")
    b += f'<rect x="{px}" width="{pw}" height="294" rx="10" fill="#fff3e8"/>'
    ecg = f"M{px+18} 62h46l8-9 8 9h12l7 9 11-52 12 70 8-27h22l9-11 9 11h72"
    b += f'<path d="{ecg}" fill="none" stroke="{C}" stroke-opacity=".22" stroke-width="3" stroke-linejoin="round"/><path class="beat loop" d="{ecg}" pathLength="1" stroke-dasharray=".34 .66" fill="none" stroke="{C}" stroke-width="3.4" stroke-linejoin="round" stroke-linecap="round"/>'
    for i, v in enumerate((46, 60, 40, 74, 56, 88, 70)):
        b += f'<rect class="up loop" x="{px+18+i*33}" y="{206-v}" width="24" height="{v}" rx="3" fill="{C if i == 5 else "#ffb98c"}" style="transform-origin:0 206px;animation-delay:{i*.08:.2f}s"/>'
    b += f'<g class="ask loop"><path d="M{px+18} 226h214a9 9 0 0 1 9 9v34a9 9 0 0 1-9 9H{px+18}a0 0 0 0 1 0 0Z" fill="#210a03"/>' + t("Which product sold best?", px + 34, 257, 15.5, SANS5, "#fff3e8") + "</g></g>"
    y = 112 if not mobile else 338
    x = 34 if not mobile else 24
    chip = "3rd place, EXASTI 2.0"
    cw = SANS6.width(chip, 14.5) + 24
    b += t("Nadi", x - 3, y, 76 if not mobile else 58, SANS6, track=-2.5)
    b += f'<rect x="{x}" y="{y+22}" width="{cw:.0f}" height="28" rx="4" fill="{C}"/>' + t(chip, x + 12, y + 41, 14.5, SANS6, "#210a03")
    b += t("Every sales channel in one dashboard,", x, y + 84, 17) + t("with answers in plain language", x, y + 108, 17) + t("Laravel, Groq API", x, y + 138, 15, fill="#c7a897")
    if mobile: b += f'<circle cx="{W-42}" cy="{y-20}" r="18" fill="{C}"/>' + arrow(W - 47.5, y - 14.5, 11, INK, 2)
    else: b += t("Read the case study", x, y + 196, 16, SANS5) + arrow(x + SANS5.width("Read the case study", 16) + 9, y + 195, 10)
    save("nadi-mobile.svg" if mobile else "nadi.svg", W, H, b, css, "Nadi: business monitoring for small businesses")


STACK = [("Languages", ["PHP", "JavaScript", "TypeScript", "SQL"]), ("Back end", ["Laravel", "Node.js", "Express", "Socket.IO"]),
         ("Front end", ["React", "Next.js", "Tailwind CSS", "Leaflet"]), ("Databases", ["MySQL", "PostgreSQL", "Supabase"]),
         ("APIs", ["Gemini", "Groq", "Midtrans", "Biteship"]), ("Testing", ["PHPUnit", "Playwright", "Vitest"]), ("Tools", ["Git", "WordPress", "Server deployment"])]


def stack(mobile=False):
    W, T = (880 if not mobile else 400), 9
    fs, row, x0, top = (31, 58, 176, 60) if not mobile else (19, 62, 22, 60)
    H = top + row * len(STACK) - (12 if not mobile else 20)
    css = f"""@keyframes lit{{0%,3%{{fill:{ACCENT}}}16%,100%{{fill:{BONE}}}}}.lit{{animation:lit {T}s linear infinite}}
@keyframes sweep{{from{{transform:translateX(0)}}to{{transform:translateX({W}px)}}}}.sweep{{animation:sweep {T}s linear infinite}}"""
    defs = f'<linearGradient id="tail"><stop stop-color="{ACCENT}" stop-opacity="0"/><stop offset="1" stop-color="{ACCENT}" stop-opacity=".2"/></linearGradient>'
    ticks = "".join(f'<path d="M-{7 if i%5 else 14} {i*8}H0"/>' for i in range(H // 8 + 1))
    b = f'<rect width="{W}" height="{H}" fill="{INK}"/><g class="sweep loop" style="transform:translateX(-300px)"><rect x="-130" width="130" height="{H}" fill="url(#tail)"/><g stroke="{ACCENT}" stroke-width="1.2" stroke-opacity=".8">{ticks}<path d="M0 0V{H}" stroke-width="1.6"/></g></g>'
    for r, (g, items) in enumerate(STACK):
        y = top + r * row
        if r and not mobile: b += f'<path d="M26 {y-row/2-8.5}H{W-26}" stroke="{LINE}"/>'
        b += t(g, 26 if not mobile else 22, y if not mobile else y - 25, 16 if not mobile else 14, SANS, MUTE)
        x = x0
        for it in items:
            w = SANS5.width(it, fs, -.3)
            b += t(it, x, y, fs, SANS5, track=-.3, extra=f'class="lit loop" style="animation-delay:{(x+w/2)/W*T:.2f}s"')
            x += w + (42 if not mobile else 17)
        assert x < W, (g, x)
    save("stack-mobile.svg" if mobile else "stack.svg", W, H, b, css, "Tech stack", defs)


def button(name, label, primary=False):
    w = round(SANS5.width(label, 16) + 58); h = 44; c = 10
    shape = f"M1 1H{w-c}L{w-1} {c}V{h-1}H{c}L1 {h-c}Z"
    fill, ink = (ACCENT, INK) if primary else (INK, BONE)
    css = "@keyframes go{0%,70%,100%{transform:none}80%{transform:translate(3px,-3px)}}.go{animation:go 4s ease-in-out infinite}"
    b = f'<path d="{shape}" fill="{fill}" stroke="{fill if primary else "#6b6761"}" stroke-width="1.4"/>' + t(label, 18, 27.5, 16, SANS5, ink) + f'<g class="go loop">{arrow(w-29, 27, 10, ink, 1.8)}</g>'
    save(name, w, h, b, css, label, radius=0)


if __name__ == "__main__":
    rujuk(); taskflow(); bayt(); fmipa(); nadi(); nadi(True); stack(); stack(True)
    button("btn-portfolio.svg", "Portfolio", True); button("btn-linkedin.svg", "LinkedIn"); button("btn-email.svg", "Email")
