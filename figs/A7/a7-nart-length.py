"""A7, Chapter 3, fig:nart-length. A composition series of k[x]/(x^3).

The chain A > (x) > (x^2) > 0, with the basis of each ideal written beside it. Each step drops one basis vector, so each
factor is a copy of the residue field k and the length is 3. The program checks the dimensions 3, 2, 1, 0 and that x
times each ideal lands in the next one.
"""

from mhb.figlib import WIDE, figure, tint

STEPS = [[0, 1, 2], [1, 2], [2], []]   # exponents of the basis monomials of A, (x), (x^2), 0
assert [len(s) for s in STEPS] == [3, 2, 1, 0]
assert all({e + 1 for e in STEPS[i] if e + 1 < 3} <= set(STEPS[i + 1]) for i in range(3))   # m * step lies in next

ALT = ("A vertical chain of four boxes. From the top: A = k[x]/(x^3) with basis 1, x, x^2; the ideal (x) with basis x, "
       "x^2; the ideal (x^2) with basis x^2; and 0. Between each pair of boxes an arrow points down, marked with the "
       "factor k.")

COL = "accent"
NAMES = ["A", "(x)", "(x^2)", "0"]
MON = {0: "1", 1: "x", 2: "x^2"}


@figure("a7-nart-length", size=(WIDE * 0.7, 2.6), alt=ALT)
def length(c):
    for i, (name, basis) in enumerate(zip(NAMES, STEPS)):
        y = 2.25 - 0.72 * i
        c.rounded_rect(0.2, y - 0.2, 2.6, y + 0.2, 0.08, color=tint(COL, 0.4), width=0.6)
        c.label((0.35, y), name, pos="right", size="footnotesize")
        words = ", ".join(MON[e] for e in basis) if basis else "-"
        c.label((1.6, y), words if basis else "0", pos="center", size="footnotesize", color="muted")
        if i < 3:
            c.arrow((1.4, y - 0.22), (1.4, y - 0.5), color="ink", width=0.6)
            c.label((1.5, y - 0.36), "k", pos="right", size="footnotesize", color=COL)
