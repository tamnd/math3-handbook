"""D2, Chapter 1, fig:invol-toggle. The toggle of the least property, for one element x with 0, 2 and 3 properties.

In the proof of inclusion-exclusion as an involution, an element x with the set P(x) of properties gives one pair
(x, T) for each subset T of P(x), with the sign (-1)^|T|. The involution adds the least property of x to T or removes
it. Each panel draws the subsets of P(x) as a Hasse diagram, with the toggle as coloured edges. The method: for each
of P(x) = {}, {2, 3} and {1, 2, 3} the program lists the subsets, applies the toggle, checks that it pairs them off
with opposite signs when P(x) is not empty, and that the empty set is the only pair left when P(x) is empty.
"""

from itertools import combinations

from mhb.figlib import FULL, figure, style

CASES = [(), (2, 3), (1, 2, 3)]


def subsets(p):
    return [frozenset(s) for k in range(len(p) + 1) for s in combinations(p, k)]


def toggle(p, t):
    return t ^ {min(p)} if p else t


for p in CASES:
    sub = subsets(p)
    assert all(toggle(p, toggle(p, t)) == t for t in sub)
    fixed = [t for t in sub if toggle(p, t) == t]
    assert fixed == ([frozenset()] if not p else [])
    assert sum((-1) ** len(t) for t in sub) == (1 if not p else 0)

ALT = ("Three small diagrams of sets ordered by inclusion. Left: the empty set alone, circled. Middle: the four subsets "
       "of {2,3}, as a diamond; the two edges that add or remove 2 are coloured. Right: the eight subsets of {1,2,3}, "
       "as a cube drawn in the plane; the four edges that add or remove 1 are coloured.")

POS3 = {(): (0, 0), (1,): (-1, 1), (2,): (0, 1), (3,): (1, 1), (1, 2): (-1, 2), (1, 3): (0, 2), (2, 3): (1, 2),
        (1, 2, 3): (0, 3)}
POS2 = {(): (0, 0.5), (2,): (-0.7, 1.5), (3,): (0.7, 1.5), (2, 3): (0, 2.5)}


def name(t):
    return r"\varnothing" if not t else r"\{" + ",".join(map(str, sorted(t))) + r"\}"


def draw(c, p, pos, x0, sx, sy):
    def at(t):
        u, v = pos[tuple(sorted(t))]
        return (x0 + sx * u, sy * v)

    sub = subsets(p)
    for a in sub:
        for b in sub:
            if a < b and len(b) == len(a) + 1:
                hot = p and toggle(p, a) == b
                c.segment(at(a), at(b), color="accent" if hot else "light",
                          width=style.CURVE if hot else style.VECTOR)
    for t in sub:
        c.label(at(t), name(t), pos="center", halo=True, size="footnotesize")


@figure("d2-invol-toggle", size=(FULL, 1.75), alt=ALT)
def toggle_fig(c):
    s = 0.48
    c.label((0, 1.5 * s), r"\varnothing", pos="center", size="footnotesize")
    c.circle((0, 1.5 * s), 0.16, color="ink", width=style.CTRL)
    c.text((0, -0.2), r"$P(x) = \varnothing$", pos="center", size="footnotesize")
    draw(c, (2, 3), POS2, 1.6, 0.55, s)
    c.text((1.6, -0.2), r"$P(x) = \{2,3\}$", pos="center", size="footnotesize")
    draw(c, (1, 2, 3), POS3, 3.6, 0.62, s)
    c.text((3.6, -0.2), r"$P(x) = \{1,2,3\}$", pos="center", size="footnotesize")
