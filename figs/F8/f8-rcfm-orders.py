"""F8 Chapter 6, fig:rcfm-orders. Six elements of Q(sqrt 2) in the two orders of the field.

In the first order u + v sqrt 2 stands at u + 1.414 v, in the second at u - 1.414 v. The program checks that the
two orders put the six elements in different sequences, and that 1 - sqrt 2 changes its sign.
"""

from mhb.figlib import FULL, figure

R2 = 2 ** 0.5
ELEMS = [((0, 0), "0"), ((1, 0), "1"), ((-1, 0), "-1"), ((0, 1), r"\sqrt{2}"), ((1, -1), r"1 - \sqrt{2}"),
         ((1, 1), r"1 + \sqrt{2}")]


def at(e, s):
    (u, v), _ = e
    return u + s * R2 * v


FIRST = sorted(ELEMS, key=lambda e: at(e, 1))
SECOND = sorted(ELEMS, key=lambda e: at(e, -1))
assert [t for _, t in FIRST] != [t for _, t in SECOND]
assert at(ELEMS[4], 1) < 0 < at(ELEMS[4], -1)

ALT = ("Two horizontal number lines, one above the other, from -2.5 to 2.8. On the upper line, for the first order, "
       "the points are -1, 1 - sqrt 2 near -0.41, 0, 1, sqrt 2 near 1.41 and 1 + sqrt 2 near 2.41. On the lower "
       "line, for the second order, sqrt 2 stands near -1.41, 1 + sqrt 2 near -0.41, and 1 - sqrt 2 near 2.41. The "
       "element 1 - sqrt 2 is marked in the accent colour on both lines.")


@figure("f8-rcfm-orders", size=(FULL * 0.9, 1.5), alt=ALT)
def orders(c):
    for s, y, name in ((1, 1.15, "first order"), (-1, 0.0, "second order")):
        c.number_line(-2, 2, step=1, y=y, over=0.6, size="scriptsize")
        c.text((3.0, y), name, pos="right", size="footnotesize")
        for e in ELEMS:
            hot = e[1].startswith("1 -")
            c.point((at(e, s), y), r=2.2 if hot else 1.8, color="accent" if hot else "ink")
            c.label((at(e, s), y), e[1], pos="above", size="footnotesize", gap=5,
                    color="accent" if hot else "ink")
