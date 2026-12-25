"""G17, Chapter 4, fig:hypg-pingpong.

The four half-discs of the motions a: z -> z + 2 and b: z -> z/(2z + 1) in the disc model, where z goes to
i(z - i)/(z + i), so that infinity is at the top. The pale lines are the images of the four geodesics under all reduced
words with at most three letters in a and b.

The program checks that a carries the border of A_- to the border of A_+, and b the border of B_- to that of B_+.
"""

import cmath
import math

import numpy as np

from mhb.figlib import WIDE, figure
from mhb.figlib.tikz import tint

A = np.array([[1, 2], [0, 1]])
B = np.array([[1, 0], [2, 1]])
MOVES = [A, B, np.array([[1, -2], [0, 1]]), np.array([[1, 0], [-2, 1]])]
CAYLEY = np.array([[1j, 1], [1, 1j]])
assert abs(CAYLEY[0, 0] * 1j + CAYLEY[0, 1]) < 1e-12


def end(m, p):
    # the image in the disc of the ideal point p = (x : y) under the matrix m
    v = CAYLEY @ m @ np.array(p)
    return complex(v[0] / v[1])


def arc(p, q, n=48):
    # the geodesic between two ideal points of the disc
    if abs(p + q) < 1e-9:
        return [p, q]
    c = 2 / (p + q).conjugate()
    s, t = cmath.phase((p - c) / (q - c)), abs(p - c)
    return [c + t * (q - c) / abs(q - c) * cmath.exp(1j * s * (1 - i / n)) for i in range(n + 1)]


IDEAL = {"-1": (-1, 1), "0": (0, 1), "1": (1, 1), "inf": (1, 0)}
SIDES = {"A-": ("-1", "inf"), "A+": ("1", "inf"), "B-": ("-1", "0"), "B+": ("1", "0")}
ONE = np.eye(2, dtype=int)
AT = {k: end(ONE, v) for k, v in IDEAL.items()}
for k, z in (("-1", -1), ("0", -1j), ("1", 1), ("inf", 1j)):
    assert abs(AT[k] - z) < 1e-12
for m, s, t in ((A, "A-", "A+"), (B, "B-", "B+")):
    got = {complex(round(z.real, 9), round(z.imag, 9)) for z in (end(m, IDEAL[k]) for k in SIDES[s])}
    assert all(min(abs(z - AT[k]) for z in got) < 1e-6 for k in SIDES[t])
# the outside goes to the inside: the point i of the middle part goes into A_+ and B_+
assert (1j + 2).real > 1 and abs(1j / (2j + 1) - 0.5) < 0.5

WORDS = [((), ONE)]
layer = WORDS
for _ in range(3):
    layer = [(w + (k,), m @ MOVES[k]) for w, m in layer for k in range(4) if not w or w[-1] != (k + 2) % 4]
    WORDS = WORDS + layer
assert len(WORDS) == 1 + 4 + 12 + 36
ALT = ("A disc with four shaded parts at its edge, cut off by four arcs. Neighbouring parts touch at the top, left, "
       "bottom and right point, marked infinity, -1, 0 and 1. The upper ones are A minus on the left and A plus on the "
       "right, the lower ones B minus and B plus. An arrow a leads from A minus to A plus, and an arrow b from B minus "
       "to B plus. Pale arcs in the four parts are smaller and smaller copies of the four arcs.")


def xy(pts):
    return [(z.real, z.imag) for z in pts]


@figure("g17-hypg-pingpong", size=(WIDE, 2.9), alt=ALT)
def pingpong(a):
    a.view(-1.18, 1.18, -1.18, 1.18)
    for p, q in SIDES.values():
        z, w = AT[p], AT[q]
        s = cmath.phase(z / w)
        rim = [w * cmath.exp(1j * s * i / 40) for i in range(41)]
        a.path(xy(arc(z, w) + rim), color=None, closed=True, fill=tint("accent", 0.78))
    for _, m in WORDS[1:]:
        for p, q in SIDES.values():
            z, w = end(m, IDEAL[p]), end(m, IDEAL[q])
            if abs(z - w) > 0.01:
                a.path(xy(arc(z, w, 24)), color="muted", width=0.35)
    a.circle((0, 0), 1.0, color="muted", width=0.6)
    for p, q in SIDES.values():
        a.path(xy(arc(AT[p], AT[q])), color="ink", width=1.2)
    r = math.sqrt(2) - 1
    for y, name, bow in ((1, "a", -0.10), (-1, "b", 0.10)):
        p, q = r * cmath.exp(1j * math.radians(135)), r * cmath.exp(1j * math.radians(45))
        t = np.linspace(-1, 1, 41)
        pts = [(0.66 * p.real * -u, y * (p.imag - 0.02) + bow * (1 - u * u)) for u in t]
        a.path([(x, v) for x, v in pts], color="accent", width=1.5, arrow="->")
        a.label((0, pts[20][1]), name, pos="below" if y > 0 else "above", color="accent")
        assert q.real > 0
    for (x, y), name in (((-1, 1), "A_-"), ((1, 1), "A_+"), ((-1, -1), "B_-"), ((1, -1), "B_+")):
        a.label((0.52 * x, 0.52 * y), name, pos="center", halo=True, gap=0)
    for k, name, pos in (("-1", "-1", "left"), ("0", "0", "below"), ("1", "1", "right"), ("inf", r"\infty", "above")):
        a.point((AT[k].real, AT[k].imag), name, pos=pos, r=1.8)
