"""A14, Chapter 1, fig:ltc-compact. Left: the subgroups nZ of Z for the divisors n of 12, with {0} below, ordered by
inclusion. Right: the unit interval as a chain, with the points 1/2 - 1/(2n). Checked: nZ lies in mZ exactly when m
divides n, so the lines are the covers of inclusion; the points rise strictly and stay below 1/2, and 1/2 - x_n < 1/n,
so their supremum is 1/2 and no finite set of them reaches it."""

from fractions import Fraction

from mhb.figlib import figure

DIV = [n for n in range(1, 13) if 12 % n == 0]
assert DIV == [1, 2, 3, 4, 6, 12]


def sub(n, m):
    """nZ lies in mZ (n = 0 stands for {0})."""
    return n == 0 or (m != 0 and n % m == 0)


NODES = DIV + [0]
COVERS = [(n, m) for n in NODES for m in NODES if n != m and sub(n, m)
          and not any(k not in (n, m) and sub(n, k) and sub(k, m) for k in NODES)]
assert sorted(COVERS) == sorted([(0, 12), (12, 4), (12, 6), (4, 2), (6, 2), (6, 3), (2, 1), (3, 1)])
AT = {1: (0, 4), 2: (-0.6, 3), 3: (0.6, 3), 4: (-0.6, 2), 6: (0.6, 2), 12: (0, 1), 0: (0, 0)}


def name(n):
    return {0: r"\{0\}", 1: r"\mathbb{Z}"}.get(n, rf"{n}\mathbb{{Z}}")


XS = [Fraction(1, 2) - Fraction(1, 2 * n) for n in range(1, 13)]
assert all(a < b < Fraction(1, 2) for a, b in zip(XS, XS[1:]))
assert all(Fraction(1, 2) - XS[n - 1] < Fraction(1, n) for n in range(1, 13))
H = 4.0   # the height of the chain [0, 1] in the units of the canvas

ALT = ("Two pictures. On the left, a Hasse diagram of subgroups of the integers: Z at the top, 2Z and 3Z below it, "
       "4Z below 2Z and 6Z below both 2Z and 3Z, 12Z below 4Z and 6Z, and the zero subgroup at the bottom. On the "
       "right, a vertical segment from 0 to 1 with dots that crowd together as they rise toward the point 1/2, "
       "which is drawn as an empty circle in color.")


@figure("a14-ltc-compact", size=(3.6, 2.4), panels=2, ratios=(1.3, 1.0), alt=ALT)
def compact(c1, c2):
    for n, m in COVERS:
        c1.segment(AT[n], AT[m], color="ink", width=0.6)
    for n, p in AT.items():
        c1.point(p, label=name(n), pos="left" if p[0] < 0 else "right", r=2.0, size="scriptsize", halo=True)
    c2.segment((0, 0), (0, H), color="ink", width=0.6)
    for x in XS:
        c2.point((0, float(x) * H), r=1.3, color="ink")
    c2.point((0, H / 2), r=2.2, color="accent", hollow=True)
    c2.label((0, H / 2), r"\tfrac{1}{2}", pos="right", size="scriptsize", color="accent")
    c2.point((0, 0), label="0", pos="right", r=2.0, size="scriptsize")
    c2.point((0, H), label="1", pos="right", r=2.0, size="scriptsize")
    c2.label((0, float(XS[1]) * H), r"\tfrac{1}{4}", pos="left", size="scriptsize")
    c2.label((0, float(XS[2]) * H), r"\tfrac{1}{3}", pos="right", size="scriptsize")
