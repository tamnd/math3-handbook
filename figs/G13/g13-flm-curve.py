"""G13, Chapter 11, fig:flm-curve. The surfaces xy = t and ty = 0 over the t-line, with some fibres."""

from math import cos, sin

from mhb.figlib import figure

R, N = 1.2, 12
STEP = 2 * R / N
GRID = [-R + i * STEP for i in range(N + 1)]
LEVELS = [-0.6, 0.0, 0.6]
SIDE = 2.15                                          # the place of the t-line beside the surface
TURN, Z = -0.96, 0.5                                 # the saddle is turned about the t-axis; Z is the scale of the t-axis


def put(x, y, t):
    """The place of the point (x, y, t) of the left surface."""
    return cos(TURN) * x - sin(TURN) * y, sin(TURN) * x + cos(TURN) * y, Z * t


def hyperbola(t, s, n=24):
    """The branch of xy = t in the square with x of the sign s."""
    a = abs(t) / R
    xs = [a * (R / a) ** (i / n) for i in range(n + 1)]
    out = [(s * x, t / (s * x), t) for x in xs]
    assert all(abs(x * y - z) < 1e-9 and abs(y) < R + 1e-9 for x, y, z in out)
    return out


ALT = ("Two surfaces beside a vertical line with the coordinate t. The left surface is a saddle, and its horizontal sections are "
       "hyperbolas, with two crossing lines for t = 0. The right surface consists of a vertical plane and the horizontal plane "
       "t = 0. Its sections for t different from 0 are single lines, and for t = 0 the section is the horizontal plane.")


@figure("g13-flm-curve", size=(4.6, 2.5), panels=2, view=(-62.0, 45.0), alt=ALT)
def curve(a, b):
    for i in range(N):
        for j in range(N):
            x0, x1, y0, y1 = GRID[i], GRID[i + 1], GRID[j], GRID[j + 1]
            for tri in (((x0, y0), (x1, y0), (x1, y1)), ((x0, y0), (x1, y1), (x0, y1))):
                a.polygon3([put(x, y, x * y) for x, y in tri], fill="accent", k=0.82, opacity=0.8, edge=None)
    for t in LEVELS:
        if t:
            for s in (1, -1):
                h = hyperbola(t, s)
                a.path([put(*p) for p in h], color="ink", width=1.5)
        else:
            a.path([put(-R, 0, 0), put(R, 0, 0)], color="ink", width=1.5)
            a.path([put(0, -R, 0), put(0, R, 0)], color="ink", width=1.5)
    for s in (1, -1):
        rim = [(s * R, y, s * R * y) for y in GRID]
        a.path([put(*p) for p in rim], color="muted", width=0.5)
        a.path([put(y, x, z) for x, y, z in rim], color="muted", width=0.5)
    b.polygon3([(-R, 0, -Z * R), (R, 0, -Z * R), (R, 0, Z * R), (-R, 0, Z * R)], fill="accent", k=0.82, opacity=0.8)
    b.polygon3([(-R, -R, 0), (R, -R, 0), (R, R, 0), (-R, R, 0)], fill="ink", k=0.6, opacity=0.85, edge="ink", width=1.5)
    for t in LEVELS:
        if t:
            assert t * 0 == 0
            b.segment3((-R, 0, Z * t), (R, 0, Z * t), color="ink", width=1.5)
    for c, name in ((a, "xy = t"), (b, "ty = 0")):
        c.segment((SIDE, -1.0), (SIDE, 1.0), color="ink", width=0.7, arrow="->")
        c.label((SIDE, 1.0), "t", pos="above", gap=3)
        for t in LEVELS:
            y = c.P((0, 0, Z * t))[1]
            c.point((SIDE, y), color="ink")
        c.label((SIDE, 0), "0", pos="right", gap=4, size="footnotesize")
        c.label((0, -1.85), name, pos="center")
