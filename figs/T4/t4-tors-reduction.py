"""T4, Chapter 3, fig:tors-reduction.

The curve y^2 = x^3 + 1 over F_5 and over F_7, each as a grid of residues. Over F_5 it has six points: O and the
five points (0, 1), (0, 4), (2, 2), (2, 3), (4, 0). Over F_7 it has twelve: O and eleven points of the 7 by 7 grid.
The six points of finite order of E(Q), O, (2, 3), (0, 1), (-1, 0), (0, -1), (2, -3), reduce to distinct points in
both cases, drawn filled; over F_5 they fill the whole group, and over F_7 they form a subgroup of order 6 of the
group of order 12. The other points over F_7 are drawn hollow.

The method: for each p the program lists the points over F_p, reduces the six rational points modulo p, and checks
that the reductions are distinct points of the curve, closed under the group law modulo p.
"""

from mhb.figlib import FULL, figure

RAT = [(2, 3), (0, 1), (-1, 0), (0, -1), (2, -3)]


def points(p):
    return [(x, y) for x in range(p) for y in range(p) if (y * y - x ** 3 - 1) % p == 0]


def add(a, b, p):
    if a is None:
        return b
    if b is None:
        return a
    (x1, y1), (x2, y2) = a, b
    if x1 == x2 and (y1 + y2) % p == 0:
        return None
    lam = (3 * x1 * x1) * pow(2 * y1, -1, p) if a == b else (y2 - y1) * pow(x2 - x1, -1, p)
    x3 = (lam * lam - x1 - x2) % p
    return (x3, (lam * (x1 - x3) - y1) % p)


DATA = {}
for p, n in ((5, 6), (7, 12)):
    pts = points(p)
    assert len(pts) + 1 == n
    tors = [(x % p, y % p) for x, y in RAT]
    assert len(set(tors)) == 5 and all(t in pts for t in tors)
    assert all(add(s, t, p) is None or add(s, t, p) in tors for s in tors for t in tors)
    DATA[p] = (pts, tors)
assert sorted(DATA[5][0]) == sorted(DATA[5][1])

ALT = ("Two grids of dots. Left: a five by five grid for the residues 0 to 4 with five filled points of the curve "
       "at (0, 1), (0, 4), (2, 2), (2, 3) and (4, 0), and O drawn above the grid. Right: a seven by seven grid for the "
       "residues 0 to 6 with eleven points of the curve: five filled, at (0, 1), (0, 6), (2, 3), (2, 4) and (6, 0), "
       "and six hollow, at the other points; O is drawn above the grid.")


def grid(c, p):
    pts, tors = DATA[p]
    c.view(-1.7, 7.0, -1.4, 7.6)
    for x in range(p):
        c.label((x, -0.9), str(x), pos="center", size="footnotesize")
        c.label((-0.9, x), str(x), pos="center", size="footnotesize")
        for y in range(p):
            c.point((x, y), r=0.8, color="muted")
    c.label(((p - 1) / 2, -1.35), "x", pos="center")
    c.label((-1.55, (p - 1) / 2), "y", pos="center")
    c.polygon([(-0.5, -0.5), (p - 0.5, -0.5), (p - 0.5, p - 0.5), (-0.5, p - 0.5)], color="muted", width=0.4)
    for q in pts:
        if q in tors:
            c.point(q, r=2.6, color="accent")
        else:
            c.point(q, r=2.4, color="muted", hollow=True)
    c.point(((p - 1) / 2, p + 0.2), "O", pos="right", r=2.6, color="accent")


@figure("t4-tors-reduction", size=(FULL, 2.9), panels=2, share=True, alt=ALT)
def red(a, b):
    grid(a, 5)
    a.caption = r"$\mathbb{F}_5$, 6 points"
    grid(b, 7)
    b.caption = r"$\mathbb{F}_7$, 12 points"
