r"""G17, Chapter 10, fig:mcgs-chain.

The surface of genus 4, seen from above, with the 2g + 1 = 9 curves of Humphries. Curves on the upper side are solid, and the parts
on the lower side are dashed.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, tint

G, STEP, HALF, RISE = 4, 1.6, 0.36, 0.13
XS = [STEP * (i - (G - 1) / 2) for i in range(G)]
HEIGHT = 0.92
END = XS[-1] + 1.02                      # the right end of the outline

ROUND = 0.92


def outline(n=40):
    """A rectangle with half circles at the ends."""
    x = END - ROUND
    right = [(x + ROUND * math.cos(t), HEIGHT * math.sin(t)) for t in np.linspace(-math.pi / 2, math.pi / 2, n)]
    return right + [(-a, -b) for a, b in right]


def bow(p, q, h, n=40):
    """The parabola from p to q with the height h to the left of the direction from p to q."""
    p, q = np.array(p, float), np.array(q, float)
    d = q - p
    left = np.array([-d[1], d[0]]) / math.hypot(*d)
    return [tuple(p + t * d + 4 * t * (1 - t) * h * left) for t in np.linspace(0, 1, n)]


def cut(s, t):
    """The number of crossings of two polygonal lines."""
    n = 0
    for (x1, y1), (x2, y2) in zip(s, s[1:]):
        for (x3, y3), (x4, y4) in zip(t, t[1:]):
            d = (x2 - x1) * (y4 - y3) - (y2 - y1) * (x4 - x3)
            if abs(d) > 1e-15:
                a = ((x3 - x1) * (y4 - y3) - (y3 - y1) * (x4 - x3)) / d
                b = ((x3 - x1) * (y2 - y1) - (y3 - y1) * (x2 - x1)) / d
                n += 0 <= a < 1 and 0 <= b < 1
    return n


ellipse = np.linspace(0.013, 0.013 + 2 * math.pi, 121)
A = [[(x + 0.6 * math.cos(u), 0.4 * math.sin(u)) for u in ellipse] for x in XS]
TUBES = {"b_1": ((-END, 0), (XS[0] - HALF, 0)), "b_2": ((XS[1], -RISE), (XS[1], -HEIGHT))}
TUBES |= {f"c_{i + 1}": ((XS[i] + HALF, 0), (XS[i + 1] - HALF, 0)) for i in range(G - 1)}
H = 0.11
FRONT = {k: bow(p, q, -H) for k, (p, q) in TUBES.items()}
WANT = {"b_1": [1], "b_2": [2]} | {f"c_{i}": [i, i + 1] for i in range(1, G)}
for k, f in FRONT.items():
    assert [i + 1 for i in range(G) if cut(f, A[i])] == WANT[k] and all(cut(f, a) <= 1 for a in A), k

ALT = ("A closed surface with four holes in a row, seen from above. The curves a1 to a4 run around the holes. The curve b1 goes around the "
       "tube between the first hole and the left end, and c1, c2, c3 go around the tubes between neighbouring holes. The curve b2 goes "
       "around the tube between the second hole and the lower edge.")


@figure("g17-mcgs-chain", size=(FULL, 1.75), alt=ALT)
def chain(c):
    c.view(-END - 0.35, END + 0.1, -1.12, 1.0)
    c.path(outline(), color="ink", width=1.0, closed=True, fill=tint("ink", 0.92))
    for i, x in enumerate(XS):
        lens = bow((x - HALF, 0), (x + HALF, 0), RISE) + bow((x + HALF, 0), (x - HALF, 0), RISE)
        c.path(lens, color="ink", width=0.9, closed=True, fill="white")
        c.path(A[i], color="ink", width=1.1)
        c.label((x, 0.4), f"a_{i + 1}", pos="above")
    for k, (p, q) in TUBES.items():
        c.path(FRONT[k], color="accent", width=1.3)
        c.path(bow(p, q, H), color="accent", width=0.9, dash="dashed")
    c.label((-END, 0), "b_1", pos="left", color="accent")
    c.label((XS[1] - 0.1, -0.68), "b_2", pos="left", color="accent")
    for i in range(G - 1):
        c.label(((XS[i] + XS[i + 1]) / 2, -0.2), f"c_{i + 1}", pos="below", color="accent")
