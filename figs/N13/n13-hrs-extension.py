"""N13, Chapter 11, fig:hrs-extension. The modulus of E g(x) = int g(t) exp(2 pi i x . (cos t, sin t)) dt for two functions g.

The sums use the rule of alg:hrs-extension. For g = 1 the value is 2 pi J_0(2 pi |x|).
"""

import cmath
import math

import numpy as np

from mhb.figlib import FULL, figure


def extension(x, y, a, m):
    """The integral over |t| <= a: m nodes, equally spaced on the circle, or midpoints on an arc."""
    s = np.zeros(np.shape(x), complex)
    for k in range(m):
        t = -a + 2 * a * (k + 0.5) / m
        s += np.exp(2j * np.pi * (x * np.cos(t) + y * np.sin(t)))
    return 2 * a / m * s


r = np.linspace(0, 8.4, 841)
full = np.abs(extension(r, 0 * r, np.pi, 100))
assert abs(full[0] - 2 * np.pi) < 1e-12
assert np.max(np.abs(full - np.abs(extension(r, 0 * r, np.pi, 160)))) < 1e-9
# the peaks of the rings: |x|^(1/2) |E1(x)| <= 2, and close to 2
peaks = [np.sqrt(r[i]) * full[i] for i in range(100, 840) if full[i] > full[i - 1] and full[i] > full[i + 1]]
assert len(peaks) >= 12 and all(1.98 < p < 2.001 for p in peaks)

G = np.linspace(-6, 6, 241)
X, Y = np.meshgrid(G, G)
ONE = np.abs(extension(X, Y, np.pi, 100))
ARC = np.abs(extension(X, Y, 0.25, 60))
assert np.max(np.abs(ARC - np.abs(extension(X, Y, 0.25, 240)))) < 1e-2
assert abs(np.max(ARC) - 0.5) < 1e-9
SHARE = np.sum(ARC[np.abs(Y) <= 2] ** 2) / np.sum(ARC**2)
assert SHARE > 0.9, SHARE



def radius(level):
    """The radii below 8.5 where |E1| crosses the level, from the table on r, by linear interpolation."""
    out = []
    for i in range(len(r) - 1):
        u, v = full[i] - level, full[i + 1] - level
        if u * v < 0:
            out.append(r[i] + (r[i + 1] - r[i]) * u / (u - v))
    return out


def disc(q):
    """The disc of radius q, cut by the square."""
    out = []
    for k in range(184):
        c, s = np.cos(np.pi * k / 92), np.sin(np.pi * k / 92)
        m = min(q, 6 / max(abs(c), abs(s)))
        out.append((float(m * c), float(m * s)))
    return out


NODES = [(math.cos(-0.25 + 0.5 * (k + 0.5) / 60), math.sin(-0.25 + 0.5 * (k + 0.5) / 60)) for k in range(60)]


def arc(x, y):
    return abs(sum(cmath.exp(2j * math.pi * (x * a + y * b)) for a, b in NODES)) / 120


assert abs(arc(6.0, -6.0) - ARC[0, -1]) < 1e-12


def bands(f, xs, y0, y1, level, n=400):
    """The set f > level over the columns xs, as polygons. In a column it is a list of intervals, found on n steps and then by
    halving. An interval that meets exactly one interval of the next column continues in the same polygon."""
    ys = [y0 + (y1 - y0) * k / n for k in range(n + 1)]

    def cut(x, a, b):
        up = f(x, a) > level
        for _ in range(12):
            m = (a + b) / 2
            a, b = (m, b) if (f(x, m) > level) == up else (a, m)
        return (a + b) / 2

    def column(x):
        on = [f(x, y) > level for y in ys]
        out, start = [], y0 if on[0] else None
        for k in range(n):
            if on[k] != on[k + 1]:
                c = cut(x, ys[k], ys[k + 1])
                if on[k]:
                    out.append((start, c))
                else:
                    start = c
        return out + ([(start, y1)] if on[n] else [])

    done, live, half = [], [], (xs[1] - xs[0]) / 2
    for x in xs:
        new, keep = [], []
        ivs = column(x)
        for iv in ivs:
            old = [p for p in live if p[-1][1] < iv[1] and iv[0] < p[-1][2]]
            if len(old) == 1 and sum(1 for w in ivs if old[0][-1][1] < w[1] and w[0] < old[0][-1][2]) == 1:
                old[0].append((x, *iv))
                keep.append(old[0])
            else:
                new.append([(max(x - half, xs[0]), *iv), (x, *iv)])
        for p in live:
            if not any(p is q for q in keep):
                p.append((min(p[-1][0] + half, xs[-1]), p[-1][1], p[-1][2]))
                done.append(p)
        live = keep + new
    done += live
    return [[(x, a) for x, a, _ in p] + [(x, b) for x, _, b in reversed(p)] for p in done]


ALT = ("Two square maps. Left: a dark spot at the center with pale rings around it in all directions. Right: a dark horizontal "
       "band through the center, with pale bands above and below it.")


@figure("n13-hrs-extension", size=(FULL * 0.95, 2.5), panels=2, share=True, alt=ALT)
def draw(a, b):
    levels = (0.5, 1.0, 1.5, 2.0)
    cuts = sorted((q, c) for c in levels for q in radius(c))
    # outside in: the disc below each crossing gets the tone of the values just inside it
    for i in range(len(cuts) - 1, -1, -1):
        inner = cuts[i - 1][0] if i else 0
        mid = np.interp((cuts[i][0] + inner) / 2, r, full)
        n = sum(1 for c in levels if mid > c)
        a.region(disc(cuts[i][0]), color="accent" if n else "white", k=0.95 - 0.2 * n if n else 0)
    xs = [-6 + 0.1 * k for k in range(121)]
    for m in range(1, 9):
        for p in bands(arc, xs, -6.0, 6.0, 0.05 * m, 120):
            b.region(p, color="accent", k=0.95 - 0.1 * m)
    for c, name in ((a, "$g = 1$"), (b, "$g = 1$ on an arc")):
        c.view(-7, 7, -7, 7)
        c.path([(-6, -6), (6, -6), (6, 6), (-6, 6)], color="ink", width=0.5, closed=True)
        for v in (-6, 0, 6):
            c.tick((v, -6))
            c.tick((-6, v), (1, 0))
            c.label((v, -6), str(v), pos="below", size="footnotesize", gap=3)
            c.label((-6, v), str(v), pos="left", size="footnotesize", gap=3)
        c.caption = name
