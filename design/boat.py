"""Draws the boat for the cover and the before-and-after picture, to the scale of an AC75 racing yacht.

Usage: python3 tools/boat.py, then tools/build.py and tools/images.py

One unit is one foot: 75 ft long with the bowsprit, an 87 ft mast, 16 ft of draft, and sails of about
1,560 and 970 square feet. The stern is x = 0, the deck is y = 0 and up is positive.
"""
import pathlib
import random

COMPONENTS = pathlib.Path(__file__).resolve().parent.parent / "design-system" / "components"
HULL = [(0, 0), (66, 0), (68, -2), (68, -4.5), (61, -6.5), (30, -7), (11, -4.5), (0, -1.2)]
MAIN = [(33.4, 1.5), (8.5, 1.5), (22, 86), (33.4, 86)]
JIB = [(36.4, 1.5), (65.4, 1.5), (38.4, 63.5), (36.4, 63.5)]
MAST = [(34.2, 0), (34.2, 87)]
SPRIT = [(68, -2.4), (75, -1.4)]
FOIL = [(32, -6.9), (35, -19.6), (30, -19.9), (30, -21), (43, -21), (43, -19.9), (38, -19.6), (36, -6.8)]
RUDDER = [(1, -1.4), (1.6, -16.4), (-1.6, -16.7), (-1.6, -17.6), (6.4, -17.6), (6.4, -16.7), (3.4, -16.4), (4, -2.4)]
CELL = 5
WATER = -14


def area(shape):
    return abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(shape, shape[1:] + shape[:1]))) / 2


def inside(point, shape):
    turns = [(b[0] - a[0]) * (point[1] - a[1]) - (b[1] - a[1]) * (point[0] - a[0]) for a, b in zip(shape, shape[1:] + shape[:1])]
    return min(turns) >= -1e-9 or max(turns) <= 1e-9


def cells(shape, left):
    """Whole squares that fit inside a sail, as their lower-left corners."""
    return [(left + c * CELL, 2.2 + r * CELL) for r in range(18) for c in range(-6, 7)
            if all(inside((left + (c + i) * CELL, 2.2 + (r + j) * CELL), shape) for i in (0, 1) for j in (0, 1))]


CLAIMS = cells(MAIN, 33) + cells(JIB, 36.8)
NOT_SUPPORTED = {(28, 32.2)}
NO_SOURCE = {(23, 57.2), (18, 12.2), (41.8, 22.2), (51.8, 7.2), (28, 72.2)}
assert NOT_SUPPORTED | NO_SOURCE <= set(CLAIMS), sorted(CLAIMS)
COUNTS = (len(CLAIMS), len(CLAIMS) - len(NO_SOURCE) - len(NOT_SUPPORTED), len(NOT_SUPPORTED), len(NO_SOURCE))


class Pen:
    def __init__(self, scale, x, y):
        self.scale, self.x, self.y = scale, x, y

    def at(self, p):
        return self.x + p[0] * self.scale, self.y - p[1] * self.scale

    def path(self, points, close=True):
        return "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in map(self.at, points)) + ("Z" if close else "")

    def checked(self):
        line = 'fill="none" stroke="var(--ink)" stroke-width="1.5" stroke-linejoin="round"'
        out = [f'<path d="{self.path(s)}" {line}/>' for s in (FOIL, RUDDER, HULL, MAIN, JIB)]
        out += [f'<path d="{self.path(MAST, False)}{self.path(SPRIT, False)}" {line}/>']
        size = CELL * self.scale - 3.4
        for claim in CLAIMS:
            x, y = self.at((claim[0], claim[1] + CELL))
            x, y = x + 1.7, y + 1.7
            if claim in NOT_SUPPORTED:
                a, b = x + 1, y + 1
                s = size - 2
                out.append(f'<path d="M{a:.1f} {b:.1f}h{s:.1f}v{s:.1f}h-{s:.1f}zl{s:.1f} {s:.1f}" fill="none" stroke="var(--buoy)" stroke-width="2.2"/>')
            elif claim in NO_SOURCE:
                out.append(f'<rect x="{x + .7:.1f}" y="{y + .7:.1f}" width="{size - 1.4:.1f}" height="{size - 1.4:.1f}" fill="none" stroke="var(--edge)" stroke-width="1.4"/>')
            else:
                out.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{size:.1f}" height="{size:.1f}" fill="var(--sea)"/>')
        return "".join(out)

    def draft(self, stop=None):
        """The same outline as flat streaks. No color, because nothing has been checked."""
        rnd, out, step = random.Random(7), [], 6
        y = self.at((0, 87))[1]
        while y < self.at((0, -7))[1]:
            height = (self.y - y - 2.5) / self.scale
            for shape in (MAIN, JIB, HULL):
                xs = [a[0] + (height - a[1]) * (b[0] - a[0]) / (b[1] - a[1]) for a, b in zip(shape, shape[1:] + shape[:1])
                      if a[1] != b[1] and min(a[1], b[1]) <= height <= max(a[1], b[1])]
                if len(xs) < 2:
                    continue
                left, right = self.x + min(xs) * self.scale, self.x + max(xs) * self.scale
                start = left - rnd.choice([20, 45, 80, 120, 170])
                if stop is not None:
                    start = max(start, stop + rnd.randint(0, 80))
                tone = rnd.choices(["ink", "quiet", "edge", "faint"], [3, 2, 2, 4])[0]
                out.append(f'<rect x="{start:.0f}" y="{y:.0f}" width="{right + rnd.choice([0, 3, 8, 14]) - start:.0f}" height="{rnd.choice([3, 4, 5])}" fill="var(--{tone})"/>')
            y += step
        return "".join(out)

    def water(self, left, right):
        rnd, out, y = random.Random(4), [], self.at((0, WATER))[1]
        for _ in range(4):
            x = left
            while x < right:
                w = rnd.randint(40, 150)
                out.append(f'<rect x="{x}" y="{y:.0f}" width="{min(w, right - x)}" height="2" fill="var(--faint)"/>')
                x += w + rnd.randint(14, 50)
            y += 9
        return "".join(out)


def page(style, markup):
    return f'<!doctype html><html lang="en"><body style="margin:0">\n<style>\n{style}</style>\n{markup}</body></html>\n'


def cover():
    pen, split = Pen(3.75, 650, 344), 23
    cut = pen.at((split, 0))[0]
    style = (".cv{position:relative;width:960px;height:440px;background:var(--ground);overflow:hidden}\n.cv svg{position:absolute;inset:0}\n"
             ".cv .t{position:absolute;left:32px;bottom:36px;color:var(--ink)}\n.cv h1{font:800 88px/.9 var(--font-display);letter-spacing:-.02em;margin:0 0 12px -7px}\n"
             ".cv p{font:400 16px/22px var(--font-sans);margin:0}\n")
    art = (f'<defs><clipPath id="cv-draft"><rect width="{cut - 2:.1f}" height="440"/></clipPath><clipPath id="cv-checked"><rect x="{cut:.1f}" width="600" height="440"/></clipPath></defs>'
           f'{pen.water(520, 960)}<g clip-path="url(#cv-draft)">{pen.draft(505)}</g><g clip-path="url(#cv-checked)">{pen.checked()}</g>')
    return page(style, f'<!-- the boat sails out of a blur and turns sharp as its claims are checked; drawn by tools/boat.py -->\n<div class="cv"><svg width="960" height="440" viewBox="0 0 960 440" aria-hidden="true">{art}</svg>'
                       '<div class="t"><h1>NautaSum</h1><p>Checks every claim in an AI-written report.</p></div></div>')


def before_after():
    total, yes, no, none = COUNTS
    label = 'font-family="var(--font-mono)" font-size="13" fill="var(--ink)"'
    head = 'font-family="var(--font-display)" font-weight="700" font-size="28" fill="var(--ink)"'
    note = 'font-family="var(--font-sans)" font-size="15" fill="var(--quiet)"'
    left, right = Pen(4, 190, 392), Pen(4, 672, 392)
    x, y = right.at((69, 66))
    counts = "".join(f'<text x="{x + 14:.0f}" y="{y + 20 + 20 * i:.0f}" {label}>{t}</text>' for i, t in enumerate((f"{total} claims", f"{yes} supported", f"{no} not supported", f"{none} no source")))
    alt = (f"Two pictures of one racing yacht. On the left it is a colorless blur, the unchecked draft. On the right it is a sharp drawing whose sails are {total} squares, "
           f"one for each claim: {yes} supported, {no} not supported and {none} with no source.")
    svg = (f'<svg class="ba" viewBox="0 0 1200 592" role="img" aria-label="{alt}">{left.water(32, 568)}{left.draft(24)}<path d="M600 32V560" stroke="var(--faint)"/>'
           f'{right.water(640, 1168)}{right.checked()}<path d="M{x - 9:.0f} {y:.0f}h18M{x:.0f} {y - 9:.0f}v18" stroke="var(--ink)" stroke-width="1.5"/>{counts}'
           f'<text x="32" y="528" {head}>The draft: fast, and unchecked</text><text x="32" y="556" {note}>No color, because nothing has been checked yet.</text>'
           f'<text x="640" y="528" {head}>The same report, checked</text><text x="640" y="556" {note}>Each square in the sails is one claim. Invented data.</text></svg>')
    return page(".ba{display:block;width:100%;height:auto;background:var(--ground)}\n", svg)


if __name__ == "__main__":
    print(f"mainsail {area(MAIN):.0f} sq ft, jib {area(JIB):.0f} sq ft, claims {COUNTS}")
    for name, html in (("Cover", cover()), ("BeforeAfter", before_after())):
        (COMPONENTS / name).mkdir(exist_ok=True)
        (COMPONENTS / name / "preview.html").write_text(html, encoding="utf-8")
