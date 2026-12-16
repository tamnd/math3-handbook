"""S22, Chapter 9, fig:cfi-t (05-cfi-mean.md).

The density of Student's t distribution with 2 and with 9 degrees of freedom, against the standard normal curve.
The t density is Gamma((d+1)/2) / (sqrt(d pi) Gamma(d/2)) (1 + x^2/d)^(-(d+1)/2). The bounds t* for 95% are found by
integrating the density with Simpson's rule and bisecting: 4.303 for d = 2 and 2.262 for d = 9, against 1.960
for the normal curve. The table of the text (d = 4, 9, 19, 29) is checked here too.
"""
import math

from mhb.figlib import FULL, figure
from s22_infer_draw import npdf


def tpdf(x, d):
    return math.gamma((d + 1) / 2) / (math.sqrt(d * math.pi) * math.gamma(d / 2)) * (1 + x * x / d) ** (-(d + 1) / 2)


def tcdf(x, d, n=4000):
    """The area to the left of x > 0, by Simpson's rule on [0, x]."""
    h = x / n
    s = tpdf(0, d) + tpdf(x, d) + sum((4 if i % 2 else 2) * tpdf(i * h, d) for i in range(1, n))
    return 0.5 + s * h / 3


def tstar(level, d):
    lo, hi = 0.0, 20.0
    for _ in range(50):
        mid = (lo + hi) / 2
        if 2 * tcdf(mid, d) - 1 < level:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


TABLE = {d: [round(tstar(c, d), 3) for c in (0.90, 0.95, 0.99)] for d in (4, 9, 19, 29)}
assert TABLE == {4: [2.132, 2.776, 4.604], 9: [1.833, 2.262, 3.25], 19: [1.729, 2.093, 2.861],
                 29: [1.699, 2.045, 2.756]}
assert round(tstar(0.95, 2), 3) == 4.303


@figure("s22-cfi-t", size=(FULL, 2.0), aspect="auto", alt="Three bell-shaped curves centred at 0 on a scale from -5 to 5. The standard normal curve is the highest at the centre and has the thinnest tails. The dashed t curve with 9 degrees of freedom lies close to it. The solid coloured t curve with 2 degrees of freedom is lower at the centre and has much thicker tails.")
def tcurves(c):
    c.axes(-5, 5, 0, 0.45, xticks=[-4, -2, 0, 2, 4], yticks=(), xlabel="t", ylabel="", origin=(-5, 0), zero="",
           over=0.3)
    c.function(npdf, -5, 5, n=300, color="ink", width=0.9)
    c.function(lambda x: tpdf(x, 9), -5, 5, n=300, color="accent", width=0.9, dash="dashed")
    c.function(lambda x: tpdf(x, 2), -5, 5, n=300, color="accent", width=1.3)
    c.label((0, npdf(0)), "normal", pos="above", size="footnotesize", math=False)
    c.label((3.2, tpdf(3.2, 2)), "2 degrees of freedom", pos="above right", size="footnotesize", math=False)
