"""A10, Chapter 11, fig:tria-triangle. A distinguished triangle, and the same objects on a helix.

The program turns a triangle by TR2 and checks that three steps add 1 to all shifts and change the three signs.
"""

from math import cos, pi, sin

from mhb.figlib import FULL, figure


def turn(t):
    """(u, v, w) -> (v, w, -u[1]), where a morphism is (sign, name, shift)."""
    u, v, w = t
    return (v, w, (-u[0], u[1], u[2] + 1))


T = ((1, "u", 0), (1, "v", 0), (1, "w", 0))
assert turn(turn(turn(T))) == tuple((-s, m, k + 1) for s, m, k in T)

ALT = ("On the left a triangle with the corners X, Y and Z and the arrows u, v and w. The arrow w from Z to X has a "
       "small cross stroke. On the right a helix with a horizontal axis goes through the points X, Y, Z, X[1], Y[1], "
       "Z[1] and X[2]. The points X, X[1] and X[2] are at the top of its turns.")
A, STEPS = 1.35, 6


def on(t):
    a = 2 * pi * t / 3
    return (5.0 + A * t - 0.42 * sin(a), 0.35 + 1.15 * cos(a))


@figure("a10-tria-triangle", size=(0.95 * FULL, 1.95), alt=ALT)
def triangle(c):
    pts = {"X": (0, 1.5), "Y": (2.6, 1.5), "Z": (1.3, -0.5)}
    for name, p in pts.items():
        c.label(p, name, pos="center")
    for p, q, name, side in (("X", "Y", "u", "above"), ("Y", "Z", "v", "right"), ("Z", "X", "w", "left")):
        (x0, y0), (x1, y1) = pts[p], pts[q]
        n = ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5
        f = 0.3 / n
        a, b = (x0 + f * (x1 - x0), y0 + f * (y1 - y0)), (x1 - f * (x1 - x0), y1 - f * (y1 - y0))
        c.arrow(a, b, color="accent" if name == "w" else "ink", width=1.0)
        if name == "w":
            c.equal_marks(a, b, n=1, color="accent")
        c.label(((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), name, pos=side, gap=6, color="accent" if name == "w" else "ink")
    n = 40
    for k in range(STEPS):
        ts = [k + 0.07 + 0.86 * i / n for i in range(n + 1)]
        back = k % 3 == 1
        color = "accent" if k % 3 == 2 else "ink"
        c.path([on(t) for t in ts], color=color, width=0.7 if back else 1.1, arrow="->")
    names = ("X", "Y", "Z")
    for k in range(STEPS + 1):
        s = k // 3
        c.point(on(k), names[k % 3] + (f"[{s}]" if s else ""), pos="above" if k % 3 == 0 else "below", r=1.8,
                size="small")
