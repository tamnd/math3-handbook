"""A9, Chapter 10, fig:pbw-filtration. The pieces U_0, ..., U_3 of the filtration of U(sl_2), one inside the next.

The program lists the monomials that are new in each piece and checks 1, 3, 6, 10 with the sums 1, 4, 10, 20.
"""

from itertools import accumulate, combinations_with_replacement

from mhb.figlib import FULL, figure, tint


def tex(w):
    if not w:
        return "1"
    return "".join(s + (f"^{w.count(s)}" if w.count(s) > 1 else "") for s in "fhe" if s in w)


NEW = [[tex(w) for w in combinations_with_replacement("fhe", p)] for p in range(4)]
assert [len(r) for r in NEW] == [1, 3, 6, 10]
assert list(accumulate(len(r) for r in NEW)) == [1, 4, 10, 20]

ALT = ("Four nested boxes named U_0, U_1, U_2 and U_3. The inner one holds 1. The next ring adds f, h, e. The next adds "
       "the six ordered monomials of degree 2, and the outer ring adds the ten of degree 3.")

HALF = [(0.36, 0.22), (1.0, 0.6), (1.72, 0.98), (2.55, 1.36)]


@figure("a9-pbw-filtration", size=(FULL, 2.9), alt=ALT)
def filtration(c):
    for p in (3, 2, 1, 0):
        a, b = HALF[p]
        c.rounded_rect(-a, -b, a, b, 0.08, fill=tint("accent", 0.95 - 0.09 * (3 - p)), color="accent", width=0.6)
        c.label((-a + 0.05, b - 0.13) if p else (-a + 0.03, 0.09), f"U_{p}", pos="right", size="footnotesize", color="accent")
    c.label((0.16, -0.04), "1", pos="center", size="footnotesize")
    for x, t in zip((-0.68, 0, 0.68), NEW[1]):
        c.label((x, -0.41), t, pos="center", size="footnotesize")
    for i, t in enumerate(NEW[2]):
        c.label((-1.4 + 0.56 * i, -0.79), t, pos="center", size="footnotesize")
    for i, t in enumerate(NEW[3]):
        c.label((-2.25 + 0.5 * i, -1.17), t, pos="center", size="footnotesize")
