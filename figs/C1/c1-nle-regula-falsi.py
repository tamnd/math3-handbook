"""C1, Chapter 2, fig:nle-regula-falsi. Regula falsi and the Illinois method on x^3 - 2x - 5 from [2, 3].

The function is convex on the bracket, so regula falsi keeps the right end (3, 16) and every chord starts there. The
program computes the points as the Go functions RegulaFalsi of examples/C1/roots do and checks the numbers of the
text: x1 = 2.0588235294117645, x2 = 2.0812636598450229, the ratio of the errors e21/e20 = 0.3684 against the rate
1 - f'(p)(3 - p)/f(3) = 0.3684, and the Illinois point 2.0978634305076689 from the halved value f(3)/2 = 8, which
lies to the right of the root.
"""

from mhb.figlib import FULL, figure, style

P = 2.0945514815423265


def f(x):
    return x * x * x - 2 * x - 5


def chord(a, fa, b, fb):
    return b - fb * (b - a) / (fb - fa)


xs, a, fa = [], 2.0, f(2.0)
for _ in range(25):
    a = chord(a, fa, 3.0, 16.0)
    fa = f(a)
    xs.append(a)
assert xs[0] == 2.0588235294117645 and xs[1] == 2.0812636598450229
RATE = 1 - (3 * P * P - 2) * (3 - P) / 16
assert round((xs[20] - P) / (xs[19] - P), 4) == round(RATE, 4) == 0.3684
ILL = chord(xs[1], f(xs[1]), 3.0, 8.0)
assert ILL == 2.0978634305076689 and ILL > P

ALT = ("The graph of y = x^3 - 2x - 5 from x = 1.95 to 3.05. Three chords in ink go from the point (3, 16) to the "
       "points of the graph above 2, 2.059 and 2.081, and cut the x-axis at 2.059, 2.081 and 2.090, all left of the "
       "root 2.0946. A dashed chord from (3, 8), half of 16, to the point above 2.081 cuts the axis at 2.098, right "
       "of the root.")


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("c1-nle-regula-falsi", size=(FULL, 2.4), aspect="auto", alt=ALT)
def regula(c):
    halo_axes(c, 1.95, 3.05, -2, 17, xlabel="x", ylabel="y", xticks=[2, 2.5, 3], yticks=[0, 8, 16], origin=(1.95, 0),
              zero="", over=0.05)
    c.function(f, 1.95, 3.05, color="accent", width=style.CURVE)
    pts = [2.0] + xs[:2]
    for x in pts:
        c.segment((x, f(x)), (3, 16), color="ink", width=style.VECTOR)
        c.point((x, f(x)), r=1.2)
    for x in xs[:3]:
        c.point((x, 0), r=1.2)
    c.segment((xs[1], f(xs[1])), (3, 8), color="ink", width=style.VECTOR, dash="dashed")
    c.point((3, 16), label=r"(3, 16)", pos="above left", r=1.5)
    c.point((3, 8), label=r"(3, 8)", pos="right", r=1.5, hollow=True)
    c.point((ILL, 0), r=1.4, hollow=True)
    c.label((ILL, 0), r"\text{Illinois}", pos="below right", size="footnotesize")
