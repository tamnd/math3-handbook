"""N1, Chapter 16, fig:elem-power-family. The functions a^x = exp(x ln a) for a = 1/2, 1, 2, e and 10.

Every graph passes through (0, 1). For a > 1 the graph rises, for a < 1 it falls, and for a = 1 it is flat; the
graphs of 2^x and (1/2)^x are mirror images in the y-axis. The method: the program computes a^x as exp(x ln a),
checks it against Python's a ** x, and checks (1/2)^x = 2^(-x).
"""

import math

from mhb.figlib import WIDE, figure, style

BASES = [(0.5, r"(\tfrac12)^x"), (1.0, "1^x"), (2.0, "2^x"), (math.e, "e^x"), (10.0, "10^x")]


def power(a):
    return lambda x: math.exp(x * math.log(a))


for a, _ in BASES:
    for x in (-2.5, -1, 0, 0.5, 1, 1.7):
        assert abs(power(a)(x) - a ** x) < 1e-12 * max(1, a ** x)
for x in (-2, -0.3, 1.1):
    assert abs(power(0.5)(x) - power(2)(-x)) < 1e-12

ALT = ("Five graphs through the point (0, 1): the falling curve (1/2)^x, the flat line 1^x, and the rising "
       "curves 2^x, e^x and 10^x, steeper in that order on the right of the y-axis and lower on the left of it.")


@figure("n1-power-family", size=(WIDE, 2.8), aspect="auto", alt=ALT)
def power_family(c):
    x0, x1, y0, y1 = -2.5, 2.5, 0, 6
    c.axes(x0, x1, y0, y1, xlabel="x", ylabel="", xticks=[-2, -1, 1, 2], yticks=[1, 2, 3, 4, 5, 6], origin=(x0, 0))
    dashes = {0.5: "dashed", 1.0: "dotted", 2.0: "solid", math.e: "solid", 10.0: "solid"}
    for a, name in BASES:
        f = power(a)
        hi = x1 if f(x1) <= y1 else math.log(y1) / math.log(a)
        lo = x0 if f(x0) <= y1 else math.log(y1) / math.log(a)
        col = "accent" if a == math.e else "ink"
        c.function(f, lo, hi, color=col, width=style.CURVE if a == math.e else style.VECTOR, dash=dashes[a])
        if a > 1:
            c.label((hi, f(hi)), name, pos="above", color=col, size="footnotesize")
        elif a == 1:
            c.label((x1, 1), name, pos="above left", size="footnotesize")
        else:
            c.label((lo, f(lo)), name, pos="above right", size="footnotesize")
    c.point((0, 1), r=1.6)
