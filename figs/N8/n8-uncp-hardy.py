"""N8, Chapter 11, fig:uncp-hardy. The two Gaussian bounds of Hardy's theorem for a = 1.

|f| <= K exp(-pi x^2) is the solid curve (K = 1). The transform of the dashed curve exp(-pi x^2/b) is
sqrt(b) exp(-pi b xi^2), the bound on the side of xi. A Gaussian exp(-pi a' x^2) satisfies both bounds, up to
constants, exactly when 1 <= a' <= 1/b. The program checks the transform by Simpson's rule for b = 1/2, 1, 2, and
that the exponents a' on a grid that satisfy both bounds are those of [1, 2], of {1} and of the empty set.
"""

import math

from mhb.figlib import FULL, figure

PI = math.pi


def simpson(h, a, b, m):
    d = (b - a) / m
    return (h(a) + h(b) + sum((4 if j % 2 else 2) * h(a + j * d) for j in range(1, m))) * d / 3


def g(b, x):
    return math.exp(-PI * x * x / b)


BS = (0.5, 1, 2)
for b in BS:
    for xi in (0, 0.4, 0.8):
        t = simpson(lambda x: g(b, x) * math.cos(2 * PI * x * xi), -7, 7, 3000)
        assert abs(t - math.sqrt(b) * math.exp(-PI * b * xi * xi)) < 1e-9
    # exp(-pi a' x^2) <= exp(-pi x^2) needs a' >= 1; the transform decays like exp(-pi xi^2/a'), which needs 1/a' >= b
    good = [k / 100 for k in range(1, 401) if k / 100 >= 1 and 100 / k >= b]
    assert good == ([k / 100 for k in range(100, 201)] if b == 0.5 else [1.0] if b == 1 else [])

ALT = ("Three panels, each with the solid curve exp(-pi x^2) and the dashed curve exp(-pi x^2/b). For b = 1/2 the "
       "dashed curve lies below the solid one, and the region between them is shaded. For b = 1 the curves are "
       "equal. For b = 2 the dashed curve lies above the solid one, and nothing is shaded.")


@figure("n8-uncp-hardy", size=(FULL, 1.65), panels=3, share=False, aspect="auto", alt=ALT)
def hardy(*cs):
    for c, b in zip(cs, BS):
        c.axes(-1.6, 1.6, 0, 1.1, xlabel="x", ylabel="", xticks=[-1, 0, 1], yticks=[1], over=0.15, origin=(-1.6, 0),
               bare=() if b == 0.5 else ("y1",))
        xs = [-1.6 + 3.2 * i / 200 for i in range(201)]
        if b == 0.5:
            c.region([(x, g(1, x)) for x in xs] + [(x, g(b, x)) for x in reversed(xs)], color="accent")
        c.function(lambda x: g(1, x), -1.6, 1.6, n=200, color="accent", width=1.2)
        c.function(lambda x, b=b: g(b, x), -1.6, 1.6, n=200, color="ink", width=0.9, dash="dashed")
    cs[0].caption = r"$b = \frac12$, $ab < 1$"
    cs[1].caption = r"$b = 1$, $ab = 1$"
    cs[2].caption = r"$b = 2$, $ab > 1$"
