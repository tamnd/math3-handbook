"""T3, Chapter 1, fig:ands-half-planes. The half-planes of the alternating series and its partial sums at three points.

The program checks the values at s = 1/2 and s = -1/5 that the text quotes, and the limits at the first two points."""

import cmath
import math

from mhb.figlib import FULL, figure, tint

T, N = 5, 40
SIGMA = (1.5, 0.5, -0.2)


def sums(s, n):
    out, z = [], 0
    for k in range(1, n + 1):
        z += (-1) ** (k + 1) * cmath.exp(-s * math.log(k))
        out.append(z)
    return out


S = sums(0.5, 1001)
assert abs(S[999] - 0.5891) < 5e-5 and abs(S[1000] - 0.6207) < 5e-5
S = sums(-0.2, 1001)
assert abs(S[999] + 1.5371) < 5e-5 and abs(S[1000] - 2.4448) < 5e-5
PATHS = [sums(complex(x, T), N) for x in SIGMA]
LIMIT = []
for x in SIGMA[:2]:
    s = sums(complex(x, T), 20001)
    LIMIT.append((s[-1] + s[-2]) / 2)
    assert abs(LIMIT[-1] - (sum(sums(complex(x, T), 10001)[-2:]) / 2)) < 1e-4
assert abs(PATHS[2][-1] - PATHS[2][-2]) > 2
ALT = ("Four panels. (a) The complex plane: the half-plane to the right of 0 is light, and the part to the right of 1 is "
       "dark. Three points at the height 5 have the real parts 1.5, 0.5 and -0.2. (b) At 1.5 the path of the partial sums "
       "comes quickly to one point. (c) At 0.5 the path jumps between two sides of a point, with jumps that get slowly "
       "shorter. (d) At -0.2 the jumps grow, and the path comes to no point.")


@figure("t3-ands-half-planes", size=(FULL, 2.1), panels=4, share=False, aspect="auto", ratios=(1.15, 1, 1, 1), alt=ALT)
def half_planes(c, *ds):
    c.region([(0, -1), (2.4, -1), (2.4, 7), (0, 7)], k=0.85)
    c.region([(1, -1), (2.4, -1), (2.4, 7), (1, 7)], k=0.6)
    c.axes(-1, 2.4, -1, 7, xlabel=r"\sigma", ylabel="t", xticks=[1], yticks=[5], over=0.25, zero="0", bare="y5")
    c.label((0, T), "5", pos="below right", size="footnotesize", gap=2)
    for x, w in zip(SIGMA, "bcd", strict=True):
        c.point((x, T), color="ink", r=1.8)
        c.label((x, T), rf"\text{{{w}}}", pos="above", size="footnotesize", gap=3)
    for i, (d, z) in enumerate(zip(ds, PATHS, strict=True)):
        pts = [(w.real, w.imag) for w in z]
        x0, x1 = min(p[0] for p in pts), max(p[0] for p in pts)
        y0, y1 = min(p[1] for p in pts), max(p[1] for p in pts)
        d.view(x0 - 0.12 * (x1 - x0), x1 + 0.12 * (x1 - x0), y0 - 0.12 * (y1 - y0), y1 + 0.12 * (y1 - y0))
        d.polyline(pts, color="accent", width=0.5)
        for p in pts:
            d.point(p, color="accent", r=0.8)
        d.label(pts[0], "S_1", pos="auto", size="scriptsize")
        if i < 2:
            d.point((LIMIT[i].real, LIMIT[i].imag), color="ink", r=1.8, hollow=True)
