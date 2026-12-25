"""A10, Chapter 3, fig:resl-skyscrapers. A section of the constant sheaf Z, and a section of a product of skyscrapers.

Left: a locally constant function on an open interval has one integer value. Right: a section of the product of the
sheaves x_* Q has a rational value at each point, with no condition between the points. The program draws the values at
the multiples of 1/9 and checks that they are rational, not all integers, and not constant.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure

N = 9
VALUES = {Fraction(k, N): Fraction((7 * k * k + 3 * k) % 31, 10) for k in range(1, N * 3) if k % 1 == 0}
assert all(0 <= v <= 3 for v in VALUES.values())
assert len(set(VALUES.values())) > 10 and any(v.denominator > 1 for v in VALUES.values())
CONSTANT = 2

ALT = ("Two panels over an open interval U. On the left the stalk at a point x is a column of dots at the integers, and "
       "a colored horizontal segment at the height 2 is a section. On the right the stalk at x is a whole vertical "
       "line, and the section is a cloud of colored dots, one over each point, at heights with no pattern.")

H = 0.55
W = 3.0


@figure("a10-resl-skyscrapers", size=(FULL, 2.3), alt=ALT)
def skyscrapers(c):
    x = Fraction(15, N)
    for x0, title in ((0.0, r"\text{a section of }\mathbb{Z}"),
                      (4.2, r"\text{a section of }\textstyle\prod_x x_\ast\mathbb{Q}")):
        c.segment((x0 - 0.35, -0.45), (x0 + W + 0.35, -0.45), color="muted", width=0.5)
        c.segment((x0, -0.45), (x0 + W, -0.45), width=1.1)
        for e in (x0, x0 + W):
            c.point((e, -0.45), hollow=True, r=2.0)
        c.label((x0 + 0.45, -0.45), "U", pos="below")
        c.label((x0 + float(x), -0.45), "x", pos="below")
        c.tick((x0 + float(x), -0.45), length=2.5)
        c.label((x0 + W / 2, 3 * H + 0.5), title, pos="center")
    p = float(x)
    for m in range(4):
        c.point((p, m * H), r=1.5, color="muted")
        c.label((-0.3, m * H), str(m), pos="center", color="muted", size="footnotesize")
    c.segment((0.0, CONSTANT * H), (W, CONSTANT * H), color="accent", width=1.4)
    for e in (0.0, W):
        c.point((e, CONSTANT * H), hollow=True, r=2.0, color="accent")
    c.point((p, CONSTANT * H), r=2.2, color="accent")
    c.segment((4.2 + p, -0.12), (4.2 + p, 3 * H + 0.12), color="muted", width=0.6)
    for q, v in VALUES.items():
        c.point((4.2 + float(q), float(v) * H), r=1.5 if q != x else 2.2, color="accent")
