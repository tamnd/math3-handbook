"""C13, Chapter 2, fig:rvgn-randu. Triples P = (u_k, u_{k+1}, u_{k+2}) of consecutive outputs, seen along the
direction c = (9, -6, 1) of Example ex:rvgn-randu. The horizontal coordinate is c . P, the vertical one is P . e with
the unit vector e = (1, 2, 3)/sqrt(14), which is orthogonal to c. (a) RANDU, x_{k+1} = 65539 x_k mod 2^31 and
u_k = x_k / 2^31, from the seed x_0 = 1; the 3000 disjoint triples start at u_1. (b) SplitMix64 from the seed 2026,
with the uniform double of Definition def:rvgn-float-uniform. Checked: c . e = 0; every RANDU value c . P is an
integer in {-5, ..., 9} (exactly, in integer arithmetic) and all 15 values occur; the SplitMix64 values of c . P
are not near integers (more than 2000 of them lie at distance above 0.05 from every integer)."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure, style  # noqa: E402

import math  # noqa: E402

MASK = (1 << 64) - 1
N = 3000
C = (9, -6, 1)
E = tuple(x / math.sqrt(14) for x in (1, 2, 3))
assert sum(a * b for a, b in zip(C, (1, 2, 3))) == 0


def randu_triples(n):
    x, out = 1, []
    for _ in range(n):
        t = []
        for _ in range(3):
            x = (65539 * x) % 2 ** 31
            t.append(x)
        out.append(t)
    return out


def splitmix_triples(n):
    s, out = 2026, []
    for _ in range(n):
        t = []
        for _ in range(3):
            s = (s + 0x9E3779B97F4A7C15) & MASK
            z = s
            z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & MASK
            z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & MASK
            z ^= z >> 31
            t.append((z >> 11) * 2.0 ** -53)
        out.append(t)
    return out


RI = randu_triples(N)
LINES = set()
for t in RI:
    s = sum(a * b for a, b in zip(C, t))
    assert s % 2 ** 31 == 0
    LINES.add(s // 2 ** 31)
assert LINES == set(range(-5, 10))
RANDU = [[x / 2 ** 31 for x in t] for t in RI]
SPLIT = splitmix_triples(N)


def coords(t):
    return (sum(a * b for a, b in zip(C, t)), sum(a * b for a, b in zip(E, t)))


PA = [coords(t) for t in RANDU]
PB = [coords(t) for t in SPLIT]
assert sum(1 for x, _ in PB if abs(x - round(x)) > 0.05) > 2000
YMAX = 6 / math.sqrt(14)

ALT = ("Two scatter plots with the horizontal axis from minus 6 to 10 and the vertical axis from 0 to 1.6. Left, "
       "for RANDU: the 3000 dots sit on 15 vertical lines at the integers from minus 5 to 9. Right, for "
       "SplitMix64: the 3000 dots fill a lens shaped band with no lines.")


@figure("c13-rvgn-randu-planes", size=(FULL, 2.4), panels=2, aspect="auto", alt=ALT)
def draw(a, b):
    for cv, pts in ((a, PA), (b, PB)):
        cv.axes(-6, 10, 0, YMAX, xlabel=r"c \cdot P", ylabel="", xticks=[-5, 0, 5, 9], yticks=[0.5, 1, 1.5],
                origin=(-6, 0), zero="", over=0.3)
        cv.scatter(pts, color="accent", r=0.45)
    for j in (-5, 9):
        a.segment((j, 0), (j, YMAX), color="muted", width=style.CONSTR, dash="dashed")
