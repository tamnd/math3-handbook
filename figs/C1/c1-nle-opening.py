"""C1, Chapter 2, fig:nle-opening. Newton's method and bisection on x^3 - 2x - 5 = 0.

The program runs Newton's method from x0 = 3 and bisection from [2, 3] in double precision, as the Go program
examples/C1/roots does, and checks the numbers of the caption: x1 = 2.36, x3 = 2.0951 with an error below 6e-4,
and the fifth bisection interval [2.0625, 2.125] still 0.0625 long. The root 2.0945514815423265 comes from Newton's
method in Decimal arithmetic with 50 digits.
"""

from decimal import Decimal, getcontext

from mhb.figlib import FULL, figure, style

getcontext().prec = 50


def f(x):
    return x * x * x - 2 * x - 5


def df(x):
    return 3 * x * x - 2


r = Decimal(2)
for _ in range(60):
    r -= (r ** 3 - 2 * r - 5) / (3 * r * r - 2)
P = float(r)
assert P == 2.0945514815423265
NW = [3.0]
for _ in range(3):
    NW.append(NW[-1] - f(NW[-1]) / df(NW[-1]))
assert NW[1] == 2.36 and round(NW[3], 4) == 2.0951 and abs(NW[3] - P) < 6e-4
BIS = [(2.0, 3.0)]
for _ in range(4):
    a, b = BIS[-1]
    m = (a + b) / 2
    BIS.append((a, m) if f(m) > 0 else (m, b))
assert BIS[-1] == (2.0625, 2.125)

ALT = ("The graph of y = x^3 - 2x - 5 for x from 1.9 to 3.1, rising from about -2 to about 18. From the point of the "
       "graph above x = 3 a tangent goes down to the x-axis at 2.36; from there a dashed line goes up to the graph "
       "and the next tangent meets the axis at 2.127, then 2.095, next to the root 2.0946. Below the axis five bars "
       "show the bisection intervals [2, 3], [2, 2.5], [2, 2.25], [2, 2.125] and [2.0625, 2.125].")


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("c1-nle-opening", size=(FULL, 2.5), aspect="auto", alt=ALT)
def opening(c):
    halo_axes(c, 1.9, 3.1, -9, 18, xlabel="x", ylabel="y", xticks=[2, 2.5, 3], yticks=[0, 5, 10, 15], origin=(1.9, 0),
              zero="", over=0.05)
    c.function(f, 1.9, 3.1, color="accent", width=style.CURVE)
    for n in range(3):
        x, x1 = NW[n], NW[n + 1]
        c.segment((x, f(x)), (x1, 0), color="ink", width=style.VECTOR)
        c.segment((x1, 0), (x1, f(x1)), color="muted", width=style.CONSTR, dash="dashed")
        c.point((x, f(x)), r=1.3)
        c.label((x1, 0), f"x_{n + 1}", pos="above left" if n < 2 else "above left", size="footnotesize")
    c.point((P, 0), r=1.5, color="accent")
    c.label((3, f(3)), "x_0", pos="below right", size="footnotesize")
    for k, (a, b) in enumerate(BIS):
        y = -2.8 - 1.4 * k
        c.segment((a, y), (b, y), color="muted", width=style.CURVE)
        c.tick((a, y), (0, 1), length=2.0)
        c.tick((b, y), (0, 1), length=2.0)
    c.label((3.0, -2.8), r"\text{bisection}", pos="right", size="footnotesize")
