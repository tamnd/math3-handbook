"""F8 Chapter 7, fig:mtyp-space. The space S_1(K) for an algebraically closed field K.

The points a_1, a_2, ... of K stand at x_n = 6 (1 - (3/4)^(n - 1)) for n <= 10, and the generic type at x = 6, the limit
of the x_n. The program checks that the x_n go up to 6, that the shaded basic open set [x != a_1 and x != a_2]
contains the generic type and the points a_n with n >= 3 and not a_1 or a_2, and that the small circle around a_1,
the open set [x = a_1], contains a_1 and no other point.
"""

from mhb.figlib import FULL, figure, tint

N = 10
XS = [6 * (1 - 0.75 ** (n - 1)) for n in range(1, N + 1)]
GEN = 6.0
OPEN = (2.0, 6.45)  # the x-range of the shaded set
RAD = 0.42  # the radius of the circle around a_1

assert all(a < b < GEN for a, b in zip(XS, XS[1:])) and abs(6 * (1 - 0.75 ** 199) - GEN) < 1e-20 + 1e-12
inside = [n for n, x in enumerate(XS, 1) if OPEN[0] < x < OPEN[1]]
assert inside == list(range(3, N + 1)) and OPEN[0] < GEN < OPEN[1]
assert [n for n, x in enumerate(XS, 1) if abs(x - XS[0]) < RAD] == [1]
assert min(b - a for a, b in zip(XS, XS[1:])) > 0.14

ALT = ("A row of dots a_1, a_2, a_3 and more, closer and closer together, that run toward a larger colored dot on "
       "the right, the generic type. A shaded rounded box contains the generic type and all dots except a_1 and "
       "a_2; it is the set of x not equal to a_1 and a_2. A small dashed circle around a_1 is the set x = a_1.")


@figure("f8-mtyp-space", size=(FULL * 0.85, 1.5), alt=ALT)
def space(c):
    c.rounded_rect(OPEN[0], -0.42, OPEN[1], 0.42, 0.25, fill=tint("accent", 0.85), color=tint("accent", 0.5),
                   width=0.6)
    c.label(((OPEN[0] + OPEN[1]) / 2, 0.42), r"[x \neq a_1 \wedge x \neq a_2]", pos="above", size="footnotesize",
            gap=3)
    c.circle((XS[0], 0), RAD, color="muted", width=0.6, dash="dashed")
    c.label((XS[0], RAD), r"[x = a_1]", pos="above", size="footnotesize", gap=3)
    for n, x in enumerate(XS, 1):
        c.point((x, 0), r=1.8)
        if n <= 3:
            c.label((x, 0), f"a_{n}", pos="below", size="footnotesize", gap=4)
    c.point((GEN, 0), r=2.6, color="accent")
    c.label((GEN, 0), r"p_{\mathrm{gen}}", pos="right", size="footnotesize", gap=12)
