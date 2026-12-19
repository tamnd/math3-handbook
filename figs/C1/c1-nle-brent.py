"""C1, Chapter 2, fig:nle-brent. One step of inverse quadratic interpolation for x^3 - 2x - 5 = 0.

Through the points (x_i, f(x_i)) for x_i = 1.5, 2.5 and 3 the program fits the quadratic x = q(y), the sideways
parabola, by Lagrange's formula, and takes q(0). It checks the numbers of the caption: q(0) = 2.013, the secant
through the two points next to the root gives 1.951, and the root is 2.0946, so the new point is 1.8 times closer
than the secant point. It also checks that q passes through the three points.
"""

from mhb.figlib import FULL, figure, style

P = 2.0945514815423265
XS = [1.5, 2.5, 3.0]


def f(x):
    return x * x * x - 2 * x - 5


YS = [f(x) for x in XS]


def q(y):
    s = 0.0
    for i in range(3):
        w = XS[i]
        for j in range(3):
            if j != i:
                w *= (y - YS[j]) / (YS[i] - YS[j])
        s += w
    return s


Q0 = q(0.0)
SEC = XS[0] - YS[0] * (XS[1] - XS[0]) / (YS[1] - YS[0])
assert all(abs(q(y) - x) < 1e-14 for x, y in zip(XS, YS))
assert round(Q0, 3) == 2.013 and round(SEC, 3) == 1.951 and round(abs(SEC - P) / abs(Q0 - P), 1) == 1.8

ALT = ("The graph of y = x^3 - 2x - 5 for x from 1.4 to 3.05, with three marked points at x = 1.5, 2.5 and 3. A "
       "dashed sideways parabola, a quadratic in y, passes through the three points and cuts the x-axis at 2.013, "
       "near the root 2.095. A thin straight line through the first two points cuts the axis further away, at "
       "1.951.")


@figure("c1-nle-brent", size=(FULL, 2.3), aspect="auto", alt=ALT)
def iqi(c):
    c.axes(1.4, 3.05, -6, 17, xlabel="x", ylabel="y", xticks=[1.5, 2.5, 3], yticks=[-5, 0, 5, 10, 15],
           origin=(1.4, 0), zero="", over=0.05)
    c.function(f, 1.4, 3.05, color="accent", width=style.CURVE)
    ys = [-6 + 23 * k / 200 for k in range(201)]
    c.polyline([(q(y), y) for y in ys if 1.4 <= q(y) <= 3.05], color="ink", width=style.VECTOR, dash="dashed")
    c.segment((1.4, YS[0] + (1.4 - XS[0]) * (YS[1] - YS[0])), (2.55, YS[0] + 1.05 * (YS[1] - YS[0])),
              color="muted", width=style.CONSTR)
    for x, y in zip(XS, YS):
        c.point((x, y), r=1.5)
    c.point((Q0, 0), r=1.5, hollow=True)
    c.label((Q0, 0), "q(0)", pos="below right", size="footnotesize", halo=True)
    c.point((SEC, 0), r=1.3, color="muted")
    c.label((SEC, 0), r"\text{secant}", pos="above left", size="footnotesize", color="muted")
    c.point((P, 0), r=1.5, color="accent")
