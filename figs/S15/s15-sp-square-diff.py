"""S15, Chapter 4, fig:sp-square-diff.

A square of side a = 4 with the square of side a - b = 2.7 (shaded) in its lower left corner, b = 1.3. The strip
on the right and the strip at the top have width b and length a; they overlap in the corner square b^2. Dashed lines
mark the strips.
"""
from mhb.figlib import HALF, figure, style

A, B = 4.0, 1.3
D = A - B
assert abs(D * D - (A * A - 2 * A * B + B * B)) < 1e-12


@figure("s15-sp-square-diff", size=(HALF, 2.0), alt="A square of side a. Its lower left part, a square of side a minus b, is shaded. A strip of width b on the right and a strip of width b at the top are marked with dashed lines; they overlap in a small square b squared in the upper right corner.")
def square_diff(c):
    c.region([(0, 0), (A, 0), (A, A), (0, A)], color="accent", k=0.97, edge="ink")
    c.region([(0, 0), (D, 0), (D, D), (0, D)], color="accent", k=0.75, edge="ink")
    c.region([(D, D), (A, D), (A, A), (D, A)], color="accent", k=0.88, edge="ink")
    c.segment((D, 0), (D, D), color="ink", width=style.CONSTR, dash="dashed")
    c.segment((0, D), (D, D), color="ink", width=style.CONSTR, dash="dashed")
    c.label((D / 2, D / 2), "(a-b)^2", pos="center", size="footnotesize")
    c.label((D + B / 2, D + B / 2), "b^2", pos="center", size="footnotesize")
    c.label((D + B / 2, D / 2), "b(a-b)", pos="center", size="scriptsize")
    c.label((D / 2, D + B / 2), "b(a-b)", pos="center", size="scriptsize")
    c.brace((D, -0.1), (0, -0.1), "a - b", size="footnotesize")
    c.brace((A, -0.1), (D, -0.1), "b", size="footnotesize")
    c.brace((-0.1, 0), (-0.1, D), "a - b", size="footnotesize")
    c.brace((-0.1, D), (-0.1, A), "b", size="footnotesize")
    c.brace((0, A + 0.1), (A, A + 0.1), "a", size="footnotesize")
