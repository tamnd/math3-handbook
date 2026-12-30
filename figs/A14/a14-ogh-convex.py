"""A14, Chapter 5, fig:ogh-convex. Four convex subgroups of Z^3 with the lexicographic order, drawn as a chain from
the left to the right, with the quotient Z under each step. Checked by the asserts: on the box [-2, 2]^3, each of the
four subgroups C_k (the vectors whose first 3 - k coordinates vanish) is convex in the sense that 0 <= g <= b with b
in C_k gives g in C_k, and the subgroup Z x 0 x 0 is not."""

import itertools

from mhb.figlib import figure

BOX = list(itertools.product(range(-2, 3), repeat=3))
ZERO = (0, 0, 0)


def convex(member):
    return all(member(g) for b in BOX if member(b) for g in BOX if ZERO <= g <= b)


SUBS = [lambda v: v == ZERO, lambda v: v[0] == v[1] == 0, lambda v: v[0] == 0, lambda v: True]
assert all(convex(m) for m in SUBS)
assert not convex(lambda v: v[1] == v[2] == 0)

NAMES = [r"\{(0, 0, 0)\}", r"\{0\} \times \{0\} \times \mathbb{Z}", r"\{0\} \times \mathbb{Z} \times \mathbb{Z}",
         r"\mathbb{Z}^3"]

ALT = ("A horizontal chain of four labels joined by arrows of inclusion: the zero subgroup {(0, 0, 0)} on the left, then "
       "0 x 0 x Z, then 0 x Z x Z, then Z^3 on the right. Under each arrow, in color, the quotient is a copy of Z.")


@figure("a14-ogh-convex", size=(4.85, 0.9), alt=ALT)
def convexfig(c):
    xs = [0, 1.6, 3.5, 4.85]
    half = [0.42, 0.6, 0.6, 0.22]
    for k in range(3):
        a, b = xs[k] + half[k] + 0.08, xs[k + 1] - half[k + 1] - 0.08
        c.arrow((a, 0), (b, 0), width=0.5)
        c.label(((a + b) / 2, 0), r"\cong \mathbb{Z}", pos="below", color="accent", size="scriptsize", gap=5)
    for x, t in zip(xs, NAMES):
        c.label((x, 0), t, pos="center", size="scriptsize", halo=True)
