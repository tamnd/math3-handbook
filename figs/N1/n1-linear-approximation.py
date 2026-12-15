"""N1, Chapter 7, fig:der-linear-approximation. The tangent line of the square root at 4 and the error.

The graph of sqrt(x) on [0, 9.5] and its tangent line y = 2 + (x - 4)/4 at a = 4. For x = 4 + h with h in [0, 4] the
error |E(h)| between the line and the graph is shaded. The program checks that the graph lies below the line, and
that |E(h)| <= h^2/64 with |E(h)|/(h^2/64) -> 1 as h -> 0.
"""

from math import sqrt

from mhb.figlib import WIDE, figure, style


def t(x):
    return 2 + (x - 4) / 4


def err(h):
    return t(4 + h) - sqrt(4 + h)


assert all(err(k / 10) >= 0 for k in range(-40, 56))
assert all(err(k / 10) <= (k / 10) ** 2 / 64 + 1e-15 for k in range(0, 56))
assert abs(err(1e-3) / (1e-6 / 64) - 1) < 1e-3
H = 4.0
assert abs(err(H) - (3 - sqrt(8))) < 1e-12


@figure("n1-linear-approximation", size=(WIDE, 2.4), alt="The curve of the square root, rising and bending down, with a straight line touching it at x = 4. To the right of 4 the line lies above the curve, and the thin gap between them is shaded. A brace marks the step h from 4 to 8.")
def linear_approximation(c):
    c.axes(0, 9.6, 0, 3.6, xticks=[4, 8], xticklabels=["4", "4 + h"], yticks=[1, 2, 3])
    xs = [4 + H * k / 60 for k in range(61)]
    c.region([(x, sqrt(x)) for x in xs] + [(x, t(x)) for x in reversed(xs)], color="accent")
    c.function(sqrt, 0, 9.5, color="ink", width=style.CURVE)
    c.function(t, 0, 9.5, color="accent", width=style.VECTOR)
    c.segment((4, 0), (4, 2), color="muted", width=style.CONSTR, dash="dashed")
    c.segment((8, 0), (8, sqrt(8)), color="muted", width=style.CONSTR, dash="dashed")
    c.brace((4, 0.35), (8, 0.35), "h", size="footnotesize")
    c.point((4, 2), "(4, 2)", pos="above left", size="footnotesize")
    c.arrow((8.9, 2.15), (8.05, (t(8) + sqrt(8)) / 2), color="muted", width=style.CONSTR)
    c.label((8.9, 2.15), "|E(h)|", pos="below", size="footnotesize")
    c.label((9.3, sqrt(9.3)), r"\sqrt{x}", pos="below", size="footnotesize")
