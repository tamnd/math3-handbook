"""F12, Chapter 8, fig:ancl-signs. Descartes' quartic x^4 - 4x^3 - 19x^2 + 106x - 120 = (x - 2)(x - 3)(x - 4)(x + 5)
(Smith and Latham 1925, p. 159). Left: the graph on [-5.4, 5], with its four roots. Right:
the part between 1.6 and 4.3 drawn taller, where the three positive roots 2, 3 and 4 lie close together. The program
checks the factored form, the three changes of sign in the coefficients, the one change in those of f(-x), and the
extreme values that fix the windows."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure, style  # noqa: E402

COEF = [1, -4, -19, 106, -120]  # highest power first


def f(x):
    return x ** 4 - 4 * x ** 3 - 19 * x ** 2 + 106 * x - 120


for x in (-6.0, -1.3, 0.0, 2.5, 3.7, 7.0):
    assert math.isclose(f(x), (x - 2) * (x - 3) * (x - 4) * (x + 5), abs_tol=1e-9)
signs = [c > 0 for c in COEF]
assert sum(a != b for a, b in zip(signs, signs[1:])) == 3
neg = [c * (-1) ** (4 - i) for i, c in enumerate(COEF)]
nsigns = [c > 0 for c in neg]
assert sum(a != b for a, b in zip(nsigns, nsigns[1:])) == 1

# The windows: on [-6, 5] the least value is about -420 near x = -3.03, and the curve starts at x = -5.4, where f is about 234.
lo = min(f(-6 + k * 0.001) for k in range(11001))
assert -421 < lo < -419 and 233 < f(-5.4) < 234
# On [1.6, 4.3] the values stay between -10 and 10; f(4.4) is about 12.6, so the curve stops at 4.3.
vals = [f(1.6 + k * 0.001) for k in range(2701)]
assert -10 < min(vals) and max(vals) < 10 and math.isclose(f(2.5), 2.8125) and math.isclose(f(3.5), -3.1875)

ALT = ("Two panels. Left: the graph of the quartic for x from -5.4 to 5. It comes down from above, crosses the x axis "
       "at -5, falls to about -420 near x = -3, rises, and meets the axis three times close together at 2, 3 and 4. "
       "Right: the part from x = 1.6 to 4.3 with a taller vertical scale: the curve rises through 2 to a small hump "
       "of height about 3, falls through 3 to a dip of depth about 3, and rises through 4.")


@figure("f12-ancl-signs", size=(5.3, 2.4), panels=2, aspect="auto", share=False, alt=ALT)
def draw(c1, c2):
    c1.axes(-6.3, 5.3, -480, 260, xlabel="x", ylabel="", xticks=[-4, -2, 2, 4], yticks=[-400, 200],
            xticklabels=["-4", "-2", "", ""], zero="")
    c1.function(f, -5.4, 5.0, n=400, color="series1", width=style.CURVE)
    c1.point((-5.0, 0.0), "-5", pos="above right", size="footnotesize", r=1.4)

    c2.axes(1.5, 4.5, -10, 10, xlabel="x", ylabel="", xticks=[2, 3, 4], yticks=[-5, 5], origin=(1.5, 0.0),
            xticklabels=["", "", ""], zero="")
    c2.function(f, 1.6, 4.3, color="series1", width=style.CURVE)
    for r, pos in ((2.0, "below right"), (3.0, "below left"), (4.0, "below right")):
        c2.point((r, 0.0), f"{r:.0f}", pos=pos, size="footnotesize", r=1.4)
