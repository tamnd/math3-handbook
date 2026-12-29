"""D9, Chapter 4, fig:nstb-circle. Three voters with the rankings a > b > c, b > c > a and c > a > b, and the three
pair results of the majority, which go round in a circle.

The program counts, for each pair, the voters that put one candidate above the other, and checks that a beats b,
b beats c and c beats a, each by 2 : 1.
"""

from mhb.figlib import figure, style

RANKS = (("a", "b", "c"), ("b", "c", "a"), ("c", "a", "b"))


def above(r, u, w):
    return r.index(u) < r.index(w)


WINS = {}
for u, w in (("a", "b"), ("b", "c"), ("c", "a")):
    k = sum(above(r, u, w) for r in RANKS)
    WINS[(u, w)] = (k, 3 - k)
assert all(v == (2, 1) for v in WINS.values())

COLS = (0.0, 0.85, 1.7)
VTX = {"a": (3.55, 1.3), "b": (4.25, 0.1), "c": (2.85, 0.1)}

ALT = ("Left: three columns headed voter 1, voter 2 and voter 3, each listing three candidates from top to bottom: "
       "a, b, c; then b, c, a; then c, a, b. Right: a triangle with the candidates a at the top, b at the lower "
       "right and c at the lower left. Arrows go from a to b, from b to c and from c to a, each labelled 2 : 1.")


@figure("d9-nstb-circle", size=(4.25, 1.75), alt=ALT)
def circle(c):
    for j, (x, r) in enumerate(zip(COLS, RANKS)):
        c.text((x, 1.55), f"voter {j + 1}", pos="center")
        for k, name in enumerate(r):
            c.label((x, 1.1 - 0.45 * k), name, pos="center")
        for k in range(2):
            c.label((x, 0.875 - 0.45 * k), ">", pos="center", size="footnotesize")
    for name, p in VTX.items():
        c.label(p, name, pos="center")
    for (u, w), (k, l) in WINS.items():
        p, q = VTX[u], VTX[w]
        dx, dy = q[0] - p[0], q[1] - p[1]
        d = (dx * dx + dy * dy) ** 0.5
        s, e = (p[0] + 0.2 * dx / d, p[1] + 0.2 * dy / d), (q[0] - 0.2 * dx / d, q[1] - 0.2 * dy / d)
        c.arrow(s, e, color="accent", width=style.VECTOR)
        mid = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
        out = {("a", "b"): 30, ("b", "c"): 270, ("c", "a"): 150}[(u, w)]
        c.label(mid, f"{k} : {l}", pos=out, size="footnotesize", gap=3.0)
