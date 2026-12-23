"""G13, Chapter 11, fig:flm-cubic. The twisted cubics (s^2 - 1, s^3 - s, as) and their flat limit for a = 0."""

from mhb.figlib import FULL, figure

END, N = 1.3, 48
SS = [-END + 2 * END * i / N for i in range(N + 1)]


def point(a, s):
    return s * s - 1, s ** 3 - s, a * s


def forms(a, x, y, z):
    return z * z - a * a * (x + 1), x * z - a * y, y * z - a * x * (x + 1), y * y - x * x * (x + 1)


for a in (1.0, 0.5, 0.2, 0.0):
    assert all(abs(f) < 1e-9 for s in SS for f in forms(a, *point(a, s)))
    assert point(a, 1) == (0, 0, a) and point(a, -1) == (0, 0, -a)
assert forms(0.0, 0, 0, 1e-9)[1:] == (0, 0, 0) and forms(0.0, 0, 0, 1e-9)[0] < 1e-17    # z is free up to z^2 = 0
ALT = ("Four pictures in space, each with a horizontal plane. In the first three a curve winds through the plane, and its two marked "
       "points lie on a vertical line, one over the other. From picture to picture the curve becomes flatter. In the last picture "
       "the curve lies in the plane and crosses itself, and a short vertical arrow stands at the crossing point.")


@figure("g13-flm-cubic", size=(FULL, 1.9), panels=4, cols=4, view=(-68.0, 30.0), alt=ALT)
def cubic(*panels):
    for c, a, name in zip(panels, (1.0, 0.5, 0.2, 0.0), ("a = 1", "a = 1/2", "a = 1/5", "a = 0"), strict=True):
        c.polygon3([(-1.25, -1.6, 0), (1.25, -1.6, 0), (1.25, 1.6, 0), (-1.25, 1.6, 0)], fill="muted", k=0.85, opacity=0.8)
        c.path([(0, 0, -1.45), (0, 0, 1.45)], color=None)
        pts = [point(a, s) for s in SS]
        if a:
            c.path([point(0.0, s) for s in SS], color="muted", width=0.5)
            for p, q in zip(pts, pts[1:], strict=False):
                c.segment3(p, q, color="accent", width=1.3)
            c.path([point(a, -1), point(a, 1)], color="ink", width=0.5, dash="dashed")
            for s in (1, -1):
                c.point(point(a, s), color="ink", r=2.0)
        else:
            c.path(pts, color="accent", width=1.3)
            c.path([(0, 0, 0), (0, 0, 0.6)], color="ink", width=1.4, arrow="->")
            c.point((0, 0, 0), color="ink", r=2.4)
            c.label((0, 0, 0.6), "z", pos="right", gap=3, size="footnotesize")
        c.label((0, -1.95), name, pos="center", size="footnotesize")
