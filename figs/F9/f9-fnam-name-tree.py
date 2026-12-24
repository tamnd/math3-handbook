"""F9, Chapter 5, fig:fnam-name-tree. A name of level 2 as a tree, with the conditions at the edges."""

from mhb.figlib import FULL, figure, tint

EMPTY = frozenset()
SIGMA = frozenset({(EMPTY, "a")})
NU = frozenset({(EMPTY, "1")})
RHO = frozenset({(SIGMA, "1"), (EMPTY, "a"), (NU, "b")})


def level(name):
    return max((level(n) + 1 for n, _ in name), default=0)


assert [level(n) for n in (EMPTY, SIGMA, NU, RHO)] == [0, 1, 1, 2]

ALT = ("A tree with the name rho at the top, on level 2. Three edges go down from rho: with the condition 1 to sigma on "
       "level 1, with the condition a to the empty name on level 0, and with the condition b to nu on level 1. From "
       "sigma an edge with the condition a goes to the empty name, and from nu an edge with the condition 1.")


@figure("f9-fnam-name-tree", size=(FULL * 0.8, 1.9), alt=ALT)
def tree(c):
    height = 1.35
    for k in range(3):
        c.segment((-4.0, k * height), (3.1, k * height), color="light", width=0.6, dash="dashed")
        c.text((-4.6, k * height), f"level {k}", size="scriptsize")
    top, s, n, e = (0, 2 * height), (-2.4, height), (2.4, height), (0, 0)
    for p, q, cond, side in ((top, s, r"\mathbb{1}", "left"), (top, e, "a", "right"), (top, n, "b", "right"),
                             (s, (-2.4, 0), "a", "left"), (n, (2.4, 0), r"\mathbb{1}", "right")):
        c.segment(p, q, color="ink", width=0.8)
        t = 0.5 if q != e else 0.35
        m = (p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1]))
        c.label(m, cond, pos=side if p != top or q == e else "above " + side, size="footnotesize", color="accent", gap=4)
    for (x, y), s in ((top, r"\rho"), (s, r"\sigma"), (n, r"\nu"), (e, r"\emptyset"), ((-2.4, 0), r"\emptyset"),
                      ((2.4, 0), r"\emptyset")):
        c.circle((x, y), 0.25, color="ink", width=0.8, fill=tint("accent", 0.9))
        c.label((x, y), s, pos="center", size="footnotesize")
