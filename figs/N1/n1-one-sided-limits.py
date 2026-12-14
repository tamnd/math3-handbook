"""N1, Chapter 5, fig:cont-one-sided. A function with different limits from the left and from the right.

f(x) = 1 + x^2/2 for x < 1 and f(x) = x - 1/2 for x >= 1. The limit from the left at 1 is 3/2 (hollow dot), the limit
from the right is 1/2, which is also the value f(1) (full dot). The program checks both one-sided limits on points
close to 1.
"""

from mhb.figlib import WIDE, figure, style


def f(x):
    return 1 + x * x / 2 if x < 1 else x - 0.5


assert abs(f(1 - 1e-6) - 1.5) < 1e-5 and abs(f(1 + 1e-6) - 0.5) < 1e-5 and f(1) == 0.5


@figure("n1-one-sided-limits", size=(WIDE, 2.2), aspect="auto", alt="A curve that rises to a hollow dot at height three halves, and a line that starts at a full dot at height one half, both above x = 1.")
def one_sided(c):
    c.axes(-0.2, 2.2, 0, 2.0, xlabel="x", ylabel="y", xticks=[1], yticks=[0.5, 1.5],
           yticklabels=[r"$\tfrac12$", r"$\tfrac32$"], origin=(0, 0))
    c.function(f, -0.2, 0.999, color="accent")
    c.function(f, 1.0, 2.2, color="accent")
    c.segment((0, 1.5), (1, 1.5), color="muted", width=style.CONSTR, dash="dashed")
    c.segment((1, 0), (1, 1.5), color="muted", width=style.CONSTR, dash="dashed")
    c.point((1, 1.5), color="accent", hollow=True, r=1.8)
    c.point((1, 0.5), color="accent", r=1.8)
    c.label((0.4, 1.75), r"\lim_{x \to 1^-} f(x) = \tfrac32", pos="above", size="footnotesize")
    c.label((1.6, 1.1), r"\lim_{x \to 1^+} f(x) = \tfrac12", pos="below right", size="footnotesize")
