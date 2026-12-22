"""C8, Chapter 11, fig:kam-diophantine. The strips |<z, nu>| < gamma |z|^(-tau) in the unit square, n = 2.

gamma = 0.1, tau = 1.5, 0 < |z| <= 12, z up to its sign and without common factors, since for z = k w the strip
of z lies in that of w. The program asserts that the golden vector (1, a), scaled to have the first
entry 1, lies in no strip.
"""

import math

from mhb.figlib import figure, style

GAMMA, TAU, M = 0.1, 1.5, 12


def clip(poly, a, b, c):
    """The part of the convex polygon where a x + b y <= c."""
    out = []
    for i, p in enumerate(poly):
        q = poly[(i + 1) % len(poly)]
        u, v = a * p[0] + b * p[1] - c, a * q[0] + b * q[1] - c
        if u <= 0:
            out.append(p)
        if u * v < 0:
            t = u / (u - v)
            out.append((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])))
    return out


A = (math.sqrt(5) - 1) / 2
STRIPS = []
for z1 in range(0, M + 1):
    for z2 in range(-M, M + 1):
        if math.gcd(z1, z2) != 1 or (z1 == 0 and z2 < 0):
            continue
        w = GAMMA / max(z1, abs(z2)) ** TAU
        assert abs(z1 + z2 * A) >= w
        poly = clip(clip([(0, 0), (1, 0), (1, 1), (0, 1)], z1, z2, w), -z1, -z2, w)
        if len(poly) > 2:
            STRIPS.append((max(z1, abs(z2)), poly))
STRIPS.sort(key=lambda s: -s[0])

ALT = ("The unit square with many grey strips that go out from the lower left corner like rays. The strips along the two "
       "axes and the diagonal are the widest. White wedges remain between them. An accent ray runs through a white wedge "
       "and meets the right side at the height 0.618.")


@figure("c8-kam-diophantine", size=(3.4, 3.3), aspect="equal", alt=ALT)
def diophantine(c):
    c.axes(0, 1, 0, 1, xlabel=r"\nu_1", ylabel=r"\nu_2", xticks=(1,), yticks=(A, 1), yticklabels=("0.618", "1"), zero="0")
    for _, poly in STRIPS:
        c.region(poly, "ink", 0.75)
    c.path([(0, 0), (1, 0), (1, 1), (0, 1)], color="muted", closed=True, width=style.AXIS)
    c.segment((0, 0), (1, A), color="accent", width=style.CURVE)
