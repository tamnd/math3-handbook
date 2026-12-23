"""G8, Chapter 10, fig:scc-lens.

The cell |arg z_1| <= pi/5 of L(5, 2) in S^3, in the stereographic projection (x_1, x_2, x_3, x_4) -> (x_3, x_4, x_2)/(1 + x_1)
from the point (-1, 0), with z_1 = x_1 + i x_2 and z_2 = x_3 + i x_4. (a) The solid in a parallel projection, with the lines
where arg z_2 is a multiple of 72 degrees on both caps. (b), (c) The upper and the lower cap from above. The map T_2 takes the
sector n of the lower cap to the sector n of the upper cap, 144 degrees further.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

H = math.pi / 5


def cap(r, t, sign):
    """The point of the cap arg z_1 = sign * pi/5 with |z_1| = r and arg z_2 = t."""
    s = math.sqrt(max(0, 1 - r * r))
    w = 1 + r * math.cos(H)
    return np.array([s * math.cos(t) / w, s * math.sin(t) / w, sign * r * math.sin(H) / w])


# both caps are parts of spheres that pass through the unit circle; the centre is on the axis
Z0 = -1 / math.tan(H)          # the centre of the sphere of the upper cap is (0, 0, Z0)
RAD = 1 / math.sin(H)
for r in np.linspace(0, 1, 7):
    assert abs(np.linalg.norm(cap(r, 0.3, 1) - np.array([0, 0, Z0])) - RAD) < 1e-9
# the angle of the caps at the circle: between the tangents of the two arcs in the plane of the axis
d = (cap(1e-6, 0, 1) - cap(0, 0, 1)) / 1e-6
assert abs(2 * math.atan2(abs(d[2]), abs(d[0])) - 2 * H) < 1e-4
NUM = {n: 72 * (n - 1) + 90 for n in range(1, 6)}                # the middle of the sector n of the lower cap
UPN = {n: NUM[n] + 144 for n in NUM}
ALT = ("On the left a solid lens with five curves on each cap that go from the middle to the sharp rim. In the middle and on the "
       "right the caps from above, discs with five sectors that carry the numbers 1 to 5 in positions that differ by two steps.")


def hull(P):
    P = sorted(map(tuple, P))

    def half(Q):
        out = []
        for p in Q:
            while len(out) > 1 and (out[-1][0] - out[-2][0]) * (p[1] - out[-2][1]) - \
                    (out[-1][1] - out[-2][1]) * (p[0] - out[-2][0]) <= 0:
                out.pop()
            out.append(p)
        return out[:-1]
    return half(P) + half(P[::-1])


@figure("g8-scc-lens", size=(0.95 * FULL, 2.0), panels=3, share=False, ratios=(1.5, 1, 1), view=(-90, 16), alt=ALT)
def picture(a, b, c):
    b.camera = c.camera = None
    cam = a.camera
    pts = [cap(r, t, s) for s in (1, -1) for r in np.sin(np.linspace(0, math.pi / 2, 30)) for t in np.linspace(0, 2 * math.pi, 90)]
    out = hull([cam.project(p) for p in pts])
    a.region(out, color="series1", k=0.85)

    def draw(curve, sign, colour, width):
        """A curve on one cap, thin where the cap looks away from the eye."""
        run, state = [], None
        for p in curve:
            n = p - np.array([0, 0, sign * Z0])
            v = bool(n @ cam.eye > 0)
            if v != state and run:
                a.path(run + [p], color=colour if state else "muted", width=width if state else 0.5,
                       dash="solid" if state else "dashed")
                run = []
            state = v
            run.append(p)
        a.path(run, color=colour if state else "muted", width=width if state else 0.5, dash="solid" if state else "dashed")

    for sign, colour in ((1, "series1"), (-1, "series2")):
        for k in range(5):
            t = math.radians(NUM[1] + 36 + 72 * k)
            draw([cap(math.cos(u), t, sign) for u in np.linspace(0, math.pi / 2 - 1e-6, 50)], sign, colour, 1.0)
    a.path([np.array([math.cos(t), math.sin(t), 0]) for t in np.linspace(math.pi, 2 * math.pi, 91)], color="ink", width=1.3)
    a.path([np.array([math.cos(t), math.sin(t), 0]) for t in np.linspace(0, math.pi, 91)], color="muted", width=0.5, dash="dashed")
    a.path(out, closed=True, color="ink", width=0.9)
    a.label((1.0, 0, 0), r"\frac{2\pi}{5}", pos="right", gap=4)
    for ax, place, colour in ((b, UPN, "series1"), (c, NUM, "series2")):
        ax.circle((0, 0), 1, color="ink", width=1.2, fill=None)
        for n, m in place.items():
            e = math.radians(m + 36)
            ax.path([(0, 0), (math.cos(e), math.sin(e))], color=colour, width=1.0)
            m = math.radians(m)
            ax.label((0.6 * math.cos(m), 0.6 * math.sin(m)), str(n), pos="center", color=colour, size="normalsize")
