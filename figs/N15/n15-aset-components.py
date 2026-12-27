"""N15, Chapter 8, fig:aset-components. The curve w^2 = z^2 + z^3 in balls of radius 0.8 and 1.2, and the t-plane.

With z = t^2 - 1 and w = t(t^2 - 1) the point of t is in the ball of radius R if |t^2 - 1|^2 (1 + |t|^2) < R^2.
"""

import numpy as np

from mhb.figlib import FULL, figure, tint

SMALL, LARGE = 0.8, 1.2
T = np.linspace(-1.42, 1.42, 241)
CURVE = np.column_stack([T**2 - 1, T * (T**2 - 1)])
assert np.allclose(CURVE[:, 1] ** 2, CURVE[:, 0] ** 2 + CURVE[:, 0] ** 3)


def phi(t):
    return abs(t * t - 1) ** 2 * (1 + abs(t) ** 2)


def boundary(center, radius, n=180):
    """The boundary of the part of phi < radius^2 around the center. On each ray there is one change of sign."""
    out = []
    for w in np.exp(2j * np.pi * np.arange(n) / n):
        r = np.linspace(0, 2, 4001)
        inside = phi(center + r * w) < radius**2
        first = np.argmin(inside)
        assert inside[0]
        if center == 0:
            assert not inside[first:].any()
        lo, hi = r[first - 1], r[first]
        for _ in range(40):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if phi(center + mid * w) < radius**2 else (lo, mid)
        out.append(center + lo * w)
    return np.column_stack([np.real(out), np.imag(out)])


BIG, PLUS, MINUS = boundary(0, LARGE), boundary(1, SMALL), boundary(-1, SMALL)
assert min(PLUS[:, 0]) > 0 > max(MINUS[:, 0])
ALT = ("On the left, a curve with a loop crosses itself at 0. A small circle around 0 cuts the end of the loop off, "
       "and a larger circle contains the whole loop. On the right, two separate small regions around 1 and minus 1 "
       "lie in one larger region that has a narrow waist at 0.")


@figure("n15-aset-components", size=(FULL, 2.5), panels=2, share=False, alt=ALT)
def draw(a, b):
    a.axes(-1.35, 1.35, -1.35, 1.35, xlabel="z", ylabel="w", xticks=[], yticks=[], over=0.15, zero="")
    a.curve(CURVE, width=1.4)
    a.circle((0, 0), SMALL, color="ink", width=0.8)
    a.circle((0, 0), LARGE, color="ink", width=0.8, dash="dashed")
    b.axes(-1.5, 1.5, -1.0, 1.0, xlabel=r"\operatorname{Re} t", ylabel=r"\operatorname{Im} t", xticks=[], yticks=[],
           over=0.2, zero="")
    b.polygon(BIG, color="ink", width=0.8, dash="dashed", fill=tint("accent", 0.88))
    for part, x in ((PLUS, 1), (MINUS, -1)):
        b.polygon(part, color="ink", width=0.8, fill=tint("accent", 0.6))
        b.point((x, 0), color="ink", r=1.8)
        b.label((x, 0), str(x), pos="below", size="footnotesize", gap=4)
    a.caption = "the curve and two spheres"
    b.caption = "the $t$-plane"
