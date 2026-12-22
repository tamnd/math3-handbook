"""C6, Chapter 2, fig:smpl-copies. The copies of a spectrum for a rate above and a rate below the Nyquist rate.

The spectrum is h(xi) = (1 + 0.5 cos(3 pi xi)) (1 - xi^2) on [-1, 1], so the Nyquist rate is 2. The program checks
that for F = 2.6 at most one copy is different from 0 at each point, and that for F = 1.5 the sum of the copies is
larger than h at 0.7.
"""

import math

from mhb.figlib import FULL, figure


def h(x):
    return (1 + 0.5 * math.cos(3 * math.pi * x)) * (1 - x * x) if abs(x) < 1 else 0.0


def copies(F, x):
    return [h(x + k * F) for k in range(-4, 5)]


for j in range(-400, 401):
    x = j / 100
    assert sum(v > 0 for v in copies(2.6, x)) <= 1
assert sum(v > 0 for v in copies(1.5, 0.7)) == 2 and sum(copies(1.5, 0.7)) > h(0.7) + 0.1

ALT = ("Two panels. Left, above the Nyquist rate: three separate copies of the same spectrum, centred at -F, 0 and F, "
       "with gaps between them. The middle one is shaded. Right, below the Nyquist rate: five copies that overlap. "
       "Near F/2 and -F/2 the thick line of the sum lies above the single copies.")


def outline(k, F, a, b, n=120):
    lo, hi = max(a, k * F - 1), min(b, k * F + 1)
    return [(lo + (hi - lo) * i / n, h(lo + (hi - lo) * i / n - k * F)) for i in range(n + 1)] if lo < hi else []


@figure("c6-smpl-copies", size=(FULL * 0.95, 1.7), panels=2, share=False, aspect="auto", alt=ALT)
def copies_figure(left, right):
    for c, F, R, cap in ((left, 2.6, 3.7, "$F = 2.6$"), (right, 1.5, 2.6, "$F = 1.5$")):
        c.axes(-R, R, 0, 1.7, xlabel=r"\xi", ylabel="", xticks=[-F, -F / 2, 0, F / 2, F],
               xticklabels=["-F", r"-\frac F2", "0", r"\frac F2", "F"], yticks=(), over=0.12, zero="",
               origin=(-R, 0.0))
        for k in range(-2, 3):
            pts = outline(k, F, -R, R)
            if pts:
                if k == 0:
                    c.region([(pts[0][0], 0)] + pts + [(pts[-1][0], 0)])
                c.polyline(pts, color="accent" if k == 0 else "muted", width=1.1 if k == 0 else 0.7)
        for s in (-1, 1):
            c.helper((s * F / 2, 0), (s * F / 2, 1.65))
        c.caption = cap
    pts = [(-2.6 + i / 100, sum(copies(1.5, -2.6 + i / 100))) for i in range(521)]
    right.polyline(pts, color="ink", width=1.0, dash="dashed")
