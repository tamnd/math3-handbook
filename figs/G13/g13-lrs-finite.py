"""G13, Chapter 1, fig:lrs-finite. The glued space with three points, and a circle with four points and the twisted sheaf.

The program checks that the sets U_x are open for the arrows, and it finds the dimension of the global sections of the
right sheaf for the primes 3, 5 and 2: 0, 0 and 1.
"""

import itertools

from mhb.figlib import FULL, figure

RES = {("a", "c"): 1, ("a", "d"): 1, ("b", "c"): 1, ("b", "d"): -1}


def sections(p):
    pts = "abcd"
    fits = [s for s in itertools.product(range(p), repeat=4)
            if all((r * s[pts.index(x)] - s[pts.index(y)]) % p == 0 for (x, y), r in RES.items())]
    return len(fits)


assert [sections(p) for p in (3, 5, 2)] == [1, 1, 2]        # p to the power of the dimension
LEFT = {("s_1", r"\eta"), ("s_2", r"\eta")}
opens = [W for n in range(4) for W in map(set, itertools.combinations(("s_1", "s_2", r"\eta"), n))
         if all(y in W for x, y in LEFT if x in W)]
assert len(opens) == 5 and {r"\eta"} in opens and {"s_1"} not in opens

ALT = ("Left: three points. Arrows go from s_1 and from s_2 up to eta. The rings R_1, R_2 and K stand next to them. Right: four "
       "points, a on the left, b on the right, c above and d below. Arrows go from a to c and to d and from b to c and to d. Each "
       "point has the value F_p. The arrows carry the factor 1, and only the one from b to d carries -1.")


@figure("g13-lrs-finite", size=(FULL, 2.5), panels=2, ratios=(1.0, 1.1), alt=ALT)
def finite(c, d):
    def go(k, p, q, name=None, pos=None, color="ink", t=0.13):
        a = tuple(u + t * (v - u) for u, v in zip(p, q))
        b = tuple(v + t * (u - v) for u, v in zip(p, q))
        k.arrow(a, b, color=color, width=0.9 if color == "ink" else 1.3)
        if name:
            k.label(((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), name, pos=pos, size="footnotesize", gap=3, color=color)

    S1, S2, E = (-1.0, 0.0), (1.0, 0.0), (0.0, 1.3)
    go(c, S1, E)
    go(c, S2, E)
    for p, name, val, pos, vpos in ((S1, "s_1", "R_1", "left", "below"), (S2, "s_2", "R_2", "right", "below"),
                                    (E, r"\eta", "K", "left", "above")):
        c.point(p, name, pos=pos, color="ink", r=2.2, hollow=name == r"\eta")
        c.label(p, val, pos=vpos, color="accent", gap=5)

    P = {"a": (-1.15, 0.0), "b": (1.15, 0.0), "c": (0.0, 1.0), "d": (0.0, -1.0)}
    LAB = {("a", "c"): "above left", ("a", "d"): "below left", ("b", "c"): "above right", ("b", "d"): "below right"}
    for (x, y), r in RES.items():
        go(d, P[x], P[y], str(r), LAB[x, y], "accent" if r < 0 else "ink")
    for x, pos, vpos in (("a", "above", "left"), ("b", "above", "right"), ("c", "left", "above"), ("d", "left", "below")):
        d.point(P[x], x, pos=pos, color="ink", r=2.2, hollow=x in "cd", gap=4)
        d.label(P[x], r"\mathbb{F}_p", pos=vpos, color="accent", gap=5)
