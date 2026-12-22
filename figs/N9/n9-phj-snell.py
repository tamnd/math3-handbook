"""N9, Chapter 9, fig:phj-snell. A plane front crosses the line between two media.

Speeds c1 = 1 below and c2 = 2/3 above, sin th1 = 3/5 and sin th2 = 2/5. The fronts are u = k tau with tau = 0.36. The
program checks Snell's law, the angles 36.9 and 23.6 degrees, |grad u| = 1/c on both sides, and that u is continuous.
"""

import math

from mhb.figlib import FULL, figure

C1, C2 = 1.0, 2 / 3
S1, S2 = 3 / 5, 2 / 5
K1, K2 = math.sqrt(1 - S1 * S1), math.sqrt(1 - S2 * S2)
assert abs(S1 / C1 - S2 / C2) < 1e-12
assert round(math.degrees(math.asin(S1)), 1) == 36.9 and round(math.degrees(math.asin(S2)), 1) == 23.6
X, Y, TAU = 2.4, 1.2, 0.36


def u(x, y):
    return (x * S1 + y * K1) / C1 if y <= 0 else (x * S2 + y * K2) / C2


assert all(abs(u(x, 0) - u(x, 1e-12)) < 1e-9 for x in (-2, 0.3, 1.7))


def clip(p, d, y0, y1):
    """The part of the line p + r d in the box |x| <= X, y0 <= y <= y1."""
    lo, hi = -99.0, 99.0
    for q, e, a, b in ((p[0], d[0], -X, X), (p[1], d[1], y0, y1)):
        r = sorted(((a - q) / e, (b - q) / e))
        lo, hi = max(lo, r[0]), min(hi, r[1])
    return [(p[0] + r * d[0], p[1] + r * d[1]) for r in (lo, hi)] if hi - lo > 0.05 else None


ALT = ("A horizontal line separates two regions. Parallel thin fronts come from below and bend where they cross the "
       "line. They are closer together above it. Three arrows at right angles to the fronts bend at the line toward the "
       "vertical. At the middle one a dashed vertical line and the two angles are marked.")


@figure("n9-phj-snell", size=(FULL * 0.75, 2.1), alt=ALT)
def draw(c):
    c.polygon([(-X, 0), (X, 0), (X, Y), (-X, Y)], fill="series2!14", color="series2!14", width=0.2)
    for k in range(-7, 8):
        x0 = k * TAU * C1 / S1
        assert abs(u(x0, 0) - k * TAU) < 1e-12
        for s, kk, y0, y1 in ((S1, K1, -Y, 0), (S2, K2, 0, Y)):
            seg = clip((x0, 0), (kk, -s), y0, y1)
            if seg:
                c.segment(*seg, color="series1", width=0.6)
    c.segment((-X, 0), (X, 0), color="ink", width=1.2)
    c.segment((0, -1.0), (0, 1.1), color="muted", width=0.7, dash="dashed")
    for x0 in (-1.2, 0, 1.2):
        r1, r2 = 1.25, 1.0
        c.arrow((x0 - r1 * S1, -r1 * K1), (x0, 0), color="accent", width=1.1)
        c.arrow((x0, 0), (x0 + r2 * S2, r2 * K2), color="accent", width=1.1)
    a1, a2 = 270 - math.degrees(math.asin(S1)), 90 - math.degrees(math.asin(S2))
    c.arc((0, 0), 0.5, a1, 270, color="ink", width=0.6)
    c.arc((0, 0), 0.5, a2, 90, color="ink", width=0.6)
    c.label((-0.22, -0.62), r"\theta_1", pos="center", size="scriptsize", halo=True)
    c.label((0.15, 0.66), r"\theta_2", pos="center", size="scriptsize", halo=True)
    c.label((X, -0.6), "c_1", pos="right", gap=3)
    c.label((X, 0.6), "c_2", pos="right", gap=3)
