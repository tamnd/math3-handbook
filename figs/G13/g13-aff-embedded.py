"""G13, Chapter 2, fig:aff-embedded. The line x = 0 with three ideals: (x), (x^2, xy) and (x^2).

An arrow at a point of the line means that x is not 0 in the stalk there. The program decides this with monomials: at
the point (0, b) with b not 0 the function y is a unit, and x is 0 in the stalk when the ideal contains x y^n for some n.
"""

from mhb.figlib import FULL, figure, tint

IDEALS = {"(x)": [(1, 0)], "(x^2, xy)": [(2, 0), (1, 1)], "(x^2)": [(2, 0)]}


def contains(gens, m):
    return any(g[0] <= m[0] and g[1] <= m[1] for g in gens)


AT_ORIGIN = {name: not contains(g, (1, 0)) for name, g in IDEALS.items()}             # is x not 0 at the origin
ELSEWHERE = {name: not any(contains(g, (1, n)) for n in range(5)) for name, g in IDEALS.items()}
assert AT_ORIGIN == {"(x)": False, "(x^2, xy)": True, "(x^2)": True}
assert ELSEWHERE == {"(x)": False, "(x^2, xy)": False, "(x^2)": True}

ALT = ("Three copies of a vertical line in the plane. The first, with the ideal (x), is a bare line. The second, with the "
       "ideal (x^2, xy), has a short double arrow across the line at the origin only. The third, with the ideal (x^2), "
       "has such double arrows at every marked point, and a shaded band around the line.")


@figure("g13-aff-embedded", size=(FULL, 2.2), panels=3, alt=ALT)
def embedded(*cs):
    for c, name in zip(cs, IDEALS):
        c.polygon([(-1.3, -1.6), (1.3, -1.6), (1.3, 1.6), (-1.3, 1.6)], color="muted", width=0.4)
        if ELSEWHERE[name]:
            c.polygon([(-0.4, -1.6), (0.4, -1.6), (0.4, 1.6), (-0.4, 1.6)], color=None, fill=tint("accent", 0.85))
        c.segment((0, -1.6), (0, 1.6), color="accent", width=1.4)
        for y in (-1.1, -0.55, 0, 0.55, 1.1):
            if AT_ORIGIN[name] if y == 0 else ELSEWHERE[name]:
                c.arrow((-0.4, y), (0.4, y), color="ink", width=1.0, both=True)
        c.point((0, 0), color="ink")
        c.label((0, -1.6), name, pos="below", size="small", gap=5)
