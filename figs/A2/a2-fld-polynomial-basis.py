"""A2, Chapter 1, fig:fld-polynomial-basis. Finite support: a polynomial as a bar chart over the monomials.

Panel (a): p(x) = 3 - x + 2 x^4 has the coefficients (3, -1, 0, 0, 2, 0, 0, ...): only three bars are not zero, so p
is a finite combination of the basis 1, x, x^2, .... Panel (b): the sequence (1, 1, 1, ...) of F^N has every term
nonzero, so it is not a finite combination of the unit sequences e_0, e_1, ...; it lies outside their span. The
program checks the coefficients of p by evaluating at several points.
"""

from mhb.figlib import FULL, figure, style

N = 10
P = [3, -1, 0, 0, 2] + [0] * (N - 5)
for x in (-2, -1, 0, 1, 2, 3):
    assert sum(c * x ** k for k, c in enumerate(P)) == 3 - x + 2 * x ** 4
ONES = [1] * N
assert sum(1 for c in P if c) == 3 and all(ONES)

ALT = ("Two bar charts over the positions 0 to 9. Left: the coefficients of 3 - x + 2x^4, with bars 3, -1 and 2 at "
       "the positions 0, 1 and 4 and no bars elsewhere. Right: the sequence 1, 1, 1, and so on, with a bar of "
       "height 1 at every position and dots after the last one.")


def bars(c, vals, col, names):
    c.segment((-0.6, 0), (N - 0.2, 0), color="muted", width=style.AXIS)
    for k, v in enumerate(vals):
        if v:
            c.path([(k - 0.3, 0), (k + 0.3, 0), (k + 0.3, v), (k - 0.3, v)], closed=True, color=col,
                   width=0.5, fill=col + "!35")
        else:
            c.point((k, 0), r=1.0, color="muted")
        if names and k in names:
            c.label((k, -1.75 if min(vals) < 0 else -0.2), names[k], pos="below", size="footnotesize")


@figure("a2-fld-polynomial-basis", size=(FULL, 1.9), panels=2, alt=ALT)
def poly_basis(a, b):
    bars(a, P, "series1", {0: "1", 1: "x", 2: "x^2", 4: "x^4", 9: "x^9"})
    for k in (0, 1, 4):
        a.label((k, P[k]), str(P[k]), pos="above" if P[k] > 0 else "below", size="footnotesize")
    a.caption = r"$3 - x + 2x^4$"
    bars(b, [1.5 * v for v in ONES], "series2", {0: "e_0", 1: "e_1", 2: "e_2", 9: "e_9"})
    b.label((N - 0.1, 0.75), r"\cdots", pos="right")
    b.caption = r"$(1, 1, 1, \dots)$"
