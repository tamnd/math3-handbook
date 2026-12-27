"""A15, Chapter 1, fig:prim-lattice. The subgroups of D_6 above a point stabilizer, and the blocks that belong to them.

The program finds all subgroups of D_6 that contain the stabilizer of the corner 0, their orbits of 0, and the numbers at the
lines."""

from itertools import combinations

from mhb.figlib import FULL, figure


def elem(s, k):
    return tuple((s * t + k) % 6 for t in range(6))


GROUP = {elem(s, k) for s in (1, -1) for k in range(6)}


def close(gens):
    out, todo = {elem(1, 0)}, [elem(1, 0)]
    while todo:
        g = todo.pop()
        for h in gens:
            x = tuple(h[i] for i in g)
            if x not in out:
                out.add(x)
                todo.append(x)
    return frozenset(out)


SIGMA = elem(-1, 0)
STAB = close([SIGMA])
assert STAB == {g for g in GROUP if g[0] == 0}
ABOVE = {close([SIGMA, *e]) for r in range(3) for e in combinations(sorted(GROUP), r)}
SUB = {"s": STAB, "p": close([elem(1, 3), SIGMA]), "t": close([elem(1, 2), SIGMA]), "g": frozenset(GROUP)}
assert ABOVE == set(SUB.values()) and len(ABOVE) == 4
ORBIT = {k: sorted({g[0] for g in h}) for k, h in SUB.items()}
assert ORBIT == {"s": [0], "p": [0, 3], "t": [0, 2, 4], "g": [0, 1, 2, 3, 4, 5]}
LINES = ["sp", "st", "pg", "tg"]
INDEX = {ln: len(SUB[ln[1]]) // len(SUB[ln[0]]) for ln in LINES}
assert INDEX == {"sp": 2, "st": 3, "pg": 3, "tg": 2}
assert all(len(ORBIT[ln[1]]) == INDEX[ln] * len(ORBIT[ln[0]]) for ln in LINES)
assert not SUB["p"] <= SUB["t"] and not SUB["t"] <= SUB["p"]

POS = {"s": (0, 0), "p": (-1.5, 1.25), "t": (1.5, 1.9), "g": (0, 3.1)}
GROUPS = {"s": r"\langle \sigma \rangle", "p": r"\langle \rho^3, \sigma \rangle", "t": r"\langle \rho^2, \sigma \rangle",
          "g": "D_6"}
SETS = {"s": r"\{0\}", "p": r"\{0, 3\}", "t": r"\{0, 2, 4\}", "g": r"X"}
SIDE = {"s": "below", "p": "left", "t": "right", "g": "above"}
ALT = ("Two diagrams of the same form, each with four points and four lines. Left: at the bottom the subgroup of sigma, above it "
       "the subgroup of rho cubed and sigma and the one of rho squared and sigma, at the top D6. The indices at the lines are 2 "
       "and 3 for the lower lines and 3 and 2 for the upper ones. Right: the sets with 0, with 0 and 3, with 0, 2 and 4, and at "
       "the top X, with the same numbers at the lines.")


def diagram(c, names):
    for ln in LINES:
        p, q = POS[ln[0]], POS[ln[1]]
        c.segment(p, q, width=0.9)
        left = (p[0] + q[0]) < 0
        low = ln[0] == "s"
        c.label(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), str(INDEX[ln]), color="accent", size="footnotesize",
                pos=("below " if low else "above ") + ("left" if left else "right"), gap=1.5)
    for k, p in POS.items():
        c.point(p, names[k], pos=SIDE[k], r=2.2)


@figure("a15-prim-lattice", size=(FULL, 2.3), panels=2, alt=ALT)
def lattice(a, b):
    diagram(a, GROUPS)
    a.caption = "subgroups"
    diagram(b, SETS)
    b.caption = "blocks that contain 0"
