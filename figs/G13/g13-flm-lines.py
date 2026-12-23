"""G13, Chapter 11, fig:flm-lines. Two skew lines, and their flat limit: two crossing lines with an embedded point."""

from mhb.figlib import figure

R, T = 1.6, 1.6
on_l = lambda y: (0.0, y, 0.0)
on_t = lambda x, t: (x, 0.0, t)


def forms(t, x, y, z):
    return x * y, x * (z - t), y * z, z * (z - t)


for t in (T, 0.0):
    assert all(f == 0 for v in (-1.3, 0.4, 1.6) for p in (on_l(v), on_t(v, t)) for f in forms(t, *p))
assert forms(0.0, 0.0, 0.0, 1e-9)[:3] == (0, 0, 0)            # the direction z is tangent at the origin
ALT = ("Two pictures in space, each with a horizontal plane. Left, the line L in the plane and a second line at the height t over "
       "the plane. A dashed vertical segment joins them. Right, both lines lie in the plane and cross, and an arrow at the "
       "crossing point stands on the plane.")


@figure("g13-flm-lines", size=(4.6, 2.2), panels=2, view=(-60.0, 38.0), alt=ALT)
def lines(a, b):
    for c, t in ((a, T), (b, 0.0)):
        c.polygon3([(-R, -R, 0), (R, -R, 0), (R, R, 0), (-R, R, 0)], fill="muted", k=0.85, opacity=0.85)
        c.path([on_l(-R), on_l(R)], color="ink", width=1.6)
        c.label(on_l(-R), "L", pos="below left", gap=4)
        if t:
            c.path([(0, 0, 0), (0, 0, t)], color="muted", width=0.7, dash="dashed")
            c.label((0, 0, t / 2), "t", pos="left", gap=4, size="footnotesize")
            c.point((0, 0, 0), color="muted", r=1.8)
            c.point((0, 0, t), color="muted", r=1.8)
        c.path([on_t(-R, t), on_t(R, t)], color="accent", width=1.6)
        c.label(on_t(R, t), "L_t" if t else "L_0", pos="right", gap=4, color="accent")
        if not t:
            c.path([(0, 0, 0), (0, 0, 0.7)], color="ink", width=1.4, arrow="->")
            c.point((0, 0, 0), color="ink", r=2.6)
            c.label((0, 0, 0.7), "z", pos="above", gap=3, size="footnotesize")
