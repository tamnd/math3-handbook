"""G8, Chapter 10, fig:scc-clifford.

The torus |z_1| = |z_2| in S^3 as the unit square with the coordinates arg z_1 / 2 pi and arg z_2 / 2 pi. The orbit of the
corner under T_q(z_1, z_2) = (zeta z_1, zeta^q z_2) is the set of the points (j/5, qj/5) modulo 1.
The distance in S^3 from the corner to such a point is arccos((cos(2 pi j/5) + cos(2 pi q j/5))/2).
"""

import math

from mhb.figlib import FULL, figure


def dist(u, v):
    return math.acos((math.cos(2 * math.pi * u) + math.cos(2 * math.pi * v)) / 2)


assert abs(dist(0.2, 0.2) - 1.2566) < 1e-4
assert abs(dist(0.2, 0.4) - 1.8235) < 1e-4 and abs(dist(0.4, -0.2) - 1.8235) < 1e-4
ALT = ("Two squares. In the left one five steps of dots lie on the diagonal. In the right one the dots form a tilted square "
       "pattern, and thin lines join the neighbours.")


def clip(p, d):
    """The part in the unit square of the line through p with the direction d."""
    lo, hi = -9.0, 9.0
    for x, v in zip(p, d):
        s = sorted((-x / v, (1 - x) / v))
        lo, hi = max(lo, s[0]), min(hi, s[1])
    return None if hi - lo < 1e-9 else [tuple(x + t * v for x, v in zip(p, d)) for t in (lo, hi)]


@figure("g8-scc-clifford", size=(FULL, 2.6), panels=2, share=True, alt=ALT)
def picture(a, b):
    for ax, q in ((a, 1), (b, 2)):
        dots = {(j % 5, q * j % 5) for j in range(5)}
        if q == 1:
            ax.path([(0, 0), (1, 1)], color="series1", width=0.9)
        else:
            lines = {}
            for x in range(-1, 7):
                for y in range(-1, 7):
                    if (y - 2 * x) % 5 == 0:
                        for d in ((1, 2), (2, -1)):
                            ln = clip((x / 5, y / 5), d)
                            if ln:
                                lines[tuple(round(v, 6) for p in ln for v in p)] = ln
            for ln in lines.values():
                ax.path(ln, color="series2", width=0.5)
        ax.path([(0, 0), (1, 0), (1, 1), (0, 1)], closed=True, color="ink", width=1.1)
        for x in range(6):
            for y in range(6):
                if (x % 5, y % 5) in dots:
                    ax.point((x / 5, y / 5), r=2.2, color="series1" if q == 1 else "series2")
        for j in range(1, 5):
            ax.tick((j / 5, 0), (0, 1))
            ax.tick((0, j / 5), (1, 0))
        for x, t in ((0, "0"), (0.2, r"\frac15"), (0.4, r"\frac25"), (1, "1")):
            ax.label((x, 0), t, pos="below", size="footnotesize", gap=5)
            if x:
                ax.label((0, x), t, pos="left", size="footnotesize", gap=5)
        ax.label((0.7, 0), r"\arg z_1", pos="below", gap=6)
        ax.label((0, 0.7), r"\arg z_2", pos="left", gap=6)
        end = (0.2, 0.2) if q == 1 else (0.2, 0.4)
        ax.arrow((0, 0), end, color="ink", width=1.4)
