"""G13, Chapter 11, fig:flm-dimension. The blow-up over the plane, and the numbers dim O_X, dim O_S and dim of the fibre."""

from math import cos, pi, sin

from mhb.figlib import FULL, figure

R, TURNS, RINGS = 1.25, 20, 2
LOW = -2.0                                            # the height of the plane under the surface
SOURCE, BASE, FIBRE = 2, 2, 1                         # dim O_{X,x}, dim O_{S,s}, dim O_{X_s,x} at a closed point x of E
assert SOURCE != BASE + FIBRE and SOURCE <= BASE + FIBRE


def blow(r, a):
    """The point over (r cos a, r sin a) for the line with the angle a; the height is the line."""
    return r * cos(a), r * sin(a), 1.5 * (a / pi - 0.5)


for a in (0.3, 1.1, 2.0):
    p, q = blow(-R, a), blow(R, a)
    assert abs(p[0] * q[1] - p[1] * q[0]) < 1e-12 and p[2] == q[2]       # the points of one line have one height
ALT = ("Left, a surface like a spiral staircase over a plane. A vertical line E in the middle of the surface lies over the origin of "
       "the plane. Right, two columns of dots. The first column has 2 steps. The second one has 2 steps for the base and 1 more step "
       "for the fibre, so it is higher.")


@figure("g13-flm-dimension", size=(FULL, 2.7), panels=2, share=False, ratios=(1.25, 1.0), view=(-58.0, 20.0), alt=ALT)
def dimension(a, b):
    for i in range(TURNS):
        u, v = pi * i / TURNS, pi * (i + 1) / TURNS
        for j in range(-RINGS, RINGS):
            r, s = R * j / RINGS, R * (j + 1) / RINGS
            for tri in ((blow(r, u), blow(s, u), blow(s, v)), (blow(r, u), blow(s, v), blow(r, v))):
                a.polygon3(tri, fill="accent", k=0.8, opacity=0.75, edge=None)
        for s in (R, -R):
            a.segment3(blow(s, u), blow(s, v), color="muted", width=0.6)
    for i in range(0, TURNS + 1, 5):
        a.segment3(blow(-R, pi * i / TURNS), blow(R, pi * i / TURNS), color="muted", width=0.6)
    a.path([blow(0, 0), blow(0, pi)], color="ink", width=2.2)
    a.label(blow(0, pi), "E", pos="above", gap=5)
    a.polygon3([(-1.4, -1.4, LOW), (1.4, -1.4, LOW), (1.4, 1.4, LOW), (-1.4, 1.4, LOW)], fill="muted", k=0.88, opacity=1.0)
    a.path([(0, 0, -0.85), (0, 0, LOW + 0.1)], color="muted", width=0.6, dash="dashed", arrow="->")
    for i in range(0, 6):
        x, y, _ = blow(R, pi * i / 6)
        a.path([(-x, -y, LOW), (x, y, LOW)], color="muted", width=0.5)
    a.point((0, 0, LOW), color="ink", r=2.4)
    a.label((1.4, 1.4, LOW), r"\mathbb{A}^2", pos="above", gap=5)
    for x, parts in ((0.0, [(SOURCE, "accent")]), (1.5, [(BASE, "ink"), (FIBRE, "accent")])):
        h = 0
        for n, color in parts:
            for _ in range(n):
                b.segment((x, h), (x, h + 1), color=color, width=1.8, dash="solid")
                h += 1
        for y in range(h + 1):
            b.point((x, y), color="ink", r=2.4)
    b.segment((0, SOURCE), (1.5, SOURCE), color="muted", width=0.5, dash="dashed")
    b.label((0, 1.0), r"\dim\mathcal{O}_{X,x} = 2", pos="left", gap=6, size="footnotesize")
    b.label((1.5, 1.0), r"\dim\mathcal{O}_{S,s} = 2", pos="right", gap=6, size="footnotesize")
    b.label((1.5, 2.5), r"\dim\mathcal{O}_{X_s,x} = 1", pos="right", gap=6, size="footnotesize")
