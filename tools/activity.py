"""Contribution skyline. Runs daily in GitHub Actions; needs GITHUB_TOKEN and GITHUB_REPOSITORY_OWNER."""
import datetime as dt, json, os, urllib.request
from svgkit import *

LOGIN = os.environ.get("GITHUB_REPOSITORY_OWNER", "Ahmad-25-hub")


def fetch():
    q = "query($l:String!){user(login:$l){contributionsCollection{contributionCalendar{weeks{contributionDays{date contributionCount}}}}}}"
    req = urllib.request.Request("https://api.github.com/graphql", json.dumps({"query": q, "variables": {"l": LOGIN}}).encode(),
                                 {"Authorization": "bearer " + os.environ["GITHUB_TOKEN"], "User-Agent": "profile-readme"})
    data = json.load(urllib.request.urlopen(req, timeout=30))
    if data.get("errors"): raise SystemExit(data["errors"])
    return [[(d["date"], d["contributionCount"]) for d in w["contributionDays"]] for w in data["data"]["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]]


def mix(a, b, k):
    a, b = (tuple(int(c[i:i+2], 16) for i in (1, 3, 5)) for c in (a, b))
    return "#%02x%02x%02x" % tuple(round(x + (y - x) * k) for x, y in zip(a, b))


def draw(weeks, name, W, H, wx, wy, dx, dy, ox, oy, top, pad, ty, title, small):
    peak = max(1, max(c for w in weeks for _, c in w))
    total = sum(c for w in weeks for _, c in w)
    g, labels, month = "", "", None
    for i, w in enumerate(weeks):
        for date, c in w:
            d = dt.date.fromisoformat(date)
            j = (d.weekday() + 1) % 7
            x, y = ox + i * wx + j * dx, oy + i * wy + j * dy
            s = .86
            ax, ay, bx, by = wx * s, wy * s, dx * s, dy * s
            if not c:
                g += f'<path d="M{x:.1f} {y:.1f}l{ax:.1f} {ay:.1f} {bx:.1f} {by:.1f} {-ax:.1f} {-ay:.1f}Z" fill="#1d1c1d"/>'
                continue
            k = (c / peak) ** .6
            h = 8 + k * top
            col = mix("#8a3213", ACCENT, min(1, k * 1.5)) if k < .67 else mix(ACCENT, "#ffb27a", (k - .67) * 3)
            g += (f'<g class="b in" style="animation-delay:{.2+i*.045+j*.02:.2f}s">'
                  f'<path d="M{x+bx:.1f} {y+by:.1f}v{-h:.1f}l{ax:.1f} {ay:.1f}v{h:.1f}Z" fill="{mix(col, INK, .28)}"/>'
                  f'<path d="M{x+ax+bx:.1f} {y+ay+by:.1f}v{-h:.1f}l{-bx:.1f} {-by:.1f}v{h:.1f}Z" fill="{mix(col, INK, .55)}"/>'
                  f'<path d="M{x:.1f} {y-h:.1f}l{ax:.1f} {ay:.1f} {bx:.1f} {by:.1f} {-ax:.1f} {-ay:.1f}Z" fill="{mix(col, "#ffffff", .16)}"/></g>')
        first = dt.date.fromisoformat(w[0][0])
        if first.month != month and len(w) == 7:
            if month is not None or first.day <= 10:
                labels += t(first.strftime("%b"), max(small * 2, ox + i * wx + 7.5 * dx), oy + i * wy + 7.5 * dy + small, small, SANS, MUTE, "middle")
            month = first.month
    css = "@keyframes b{from{transform:scaleY(0)}}.b{animation:b .9s cubic-bezier(.16,1,.3,1) both;transform-box:fill-box;transform-origin:50% 100%}"
    b = f'<rect width="{W}" height="{H}" fill="{INK}"/>' + g + labels
    n = f"{total:,}"
    b += t(n, pad, ty, title, SANS6, track=-title * .03)
    b += t(f"contributions in the last {len(weeks)} weeks", pad + 2, ty + small * 1.9, small + 2)
    save(name, W, H, b, css, f"{total} contributions in the last {len(weeks)} weeks")


if __name__ == "__main__":
    weeks = fetch()
    draw(weeks[-26:], "activity.svg", 880, 392, 26.5, 6.2, -17, 10, 146, 122, 104, 28, 338, 76, 15)
    draw(weeks[-13:], "activity-mobile.svg", 400, 390, 22, 6.4, -14, 9.4, 112, 206, 86, 22, 66, 58, 14)
