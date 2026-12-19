"""N1, Chapter 17, fig:ode-exponential-family. The solutions y = C e^(x/2) of y' = y/2.

Seven solutions, for C = -2, -1, -1/2, 0, 1/2, 1, 2, on [-3, 4]. By thm:exp-ode-unique these are all the
solutions, and no two of them meet, since C e^(x/2) = D e^(x/2) at one x forces C = D. On the curve with C = 1
the points (0, 1), (T, 2) and (2T, 4) are marked, where T = 2 ln 2 is the doubling time. The method: the program
checks T = 1.386 to three places, checks y' = y/2 with a central difference, and checks the values at the marks.
"""

import math

from mhb.figlib import WIDE, figure, style

CS = (-2, -1, -0.5, 0, 0.5, 1, 2)
T = 2 * math.log(2)
assert round(T, 3) == 1.386
for c in CS:
    for k in range(-30, 41):
        x, d = k / 10, 1e-5
        y = lambda t: c * math.exp(t / 2)
        assert abs((y(x + d) - y(x - d)) / (2 * d) - y(x) / 2) < 1e-6
assert abs(math.exp(T / 2) - 2) < 1e-12 and abs(math.exp(T) - 4) < 1e-12

ALT = ("Seven curves y = C e^(x/2). The line y = 0 is the curve with C = 0. Above it three curves rise faster and "
       "faster to the right and fall to the axis to the left; below it three mirror curves fall. Points at "
       "(0, 1), (1.386, 2) and (2.773, 4) on the curve with C = 1 show that the value doubles in each step of 1.386.")


@figure("n1-exponential-family", size=(WIDE, 2.2), aspect="auto", alt=ALT)
def exponential_family(c):
    x0, x1, y0, y1 = -3, 4, -8, 8
    c.view(x0 - 0.5, x1 + 0.4, y0 - 1.2, y1 + 0.5)
    c.axes(x0, x1, y0, y1, xlabel="x", ylabel="y", xticks=[1, 2, 3], yticks=[-6, -4, -2, 2, 4, 6], zero="",
           origin=(x0, y0))
    for cc in CS:
        if cc == 0:
            continue
        col = "accent" if cc == 1 else "ink"
        w = style.CURVE if cc == 1 else style.VECTOR
        xe = x1 if cc > 0 else min(x1, 2 * math.log(y0 / cc))
        c.function(lambda x, cc=cc: cc * math.exp(x / 2), x0, xe, n=200, color=col, width=w)
    c.segment((x0, 0), (x1, 0), color="ink", width=style.VECTOR)
    for k, lab in ((0, ""), (1, "(T, 2)"), (2, "(2T, 4)")):
        p = (k * T, 2 ** k)
        c.point(p, r=1.8, color="accent")
        c.helper((k * T, 0), p)
        if lab:
            c.label(p, lab, pos="above" if k == 1 else "above left", size="footnotesize")
