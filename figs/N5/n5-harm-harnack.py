"""N5, Chapter 8, fig:harm-harnack.

The Harnack bounds (1 - |x|)/(1 + |x|) and (1 + |x|)/(1 - |x|) on -0.8 <= x <= 0.8 for positive harmonic u on the
unit disc with u(0) = 1, and the functions 1 + x/2 and Re((1 + z)/(1 - z)) = (1 + x)/(1 - x) on the real axis.

The method: the program checks that both functions lie between the bounds, and that the second meets the upper bound
for x > 0 and the lower bound for x < 0.
"""

from mhb.figlib import HALF, figure

XS = [-0.8 + 1.6 * k / 400 for k in range(401)]


def lo(x):
    return (1 - abs(x)) / (1 + abs(x))


def hi(x):
    return (1 + abs(x)) / (1 - abs(x))


def f1(x):
    return 1 + x / 2


def f2(x):
    return (1 + x) / (1 - x)


for x in XS:
    assert lo(x) - 1e-12 <= f1(x) <= hi(x) + 1e-12
    assert lo(x) - 1e-12 <= f2(x) <= hi(x) + 1e-12
    assert abs(f2(x) - (hi(x) if x >= 0 else lo(x))) < 1e-12
assert abs(hi(0.8) - 9) < 1e-12
ALT = ("A graph over x from -0.8 to 0.8. Two solid curves meet at height 1 at x = 0: the upper one rises to 9 at both "
       "ends, the lower one falls to one ninth. A dotted line 1 + x/2 lies between them, and a dashed curve follows "
       "the lower bound on the left and the upper bound on the right.")


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("n5-harm-harnack", size=(HALF, 2.1), aspect="auto", alt=ALT)
def harnack(a):
    a.view(-1.0, 1.05, -0.9, 10.0)
    halo_axes(a, -0.9, 0.9, 0, 9.4, xlabel="x", ylabel="", xticks=[-0.8, 0.8], yticks=[5, 9], over=0.06)
    a.function(lo, -0.8, 0.8, n=400, color="series1", width=0.9)
    a.function(hi, -0.8, 0.8, n=400, color="series1", width=0.9)
    a.function(f1, -0.8, 0.8, n=50, color="series2", width=0.9, dash="dotted")
    a.function(f2, -0.8, 0.8, n=400, color="series3", width=0.9, dash="dashed")
    a.label((-0.55, hi(-0.55)), r"\frac{1 + |x|}{1 - |x|}", pos="above right", size="scriptsize",
            color="series1")
    # The dotted line runs through this label, so it gets a halo.
    a.label((0.65, lo(0.65)), r"\frac{1 - |x|}{1 + |x|}", pos="above", size="scriptsize", color="series1",
            halo=True)
