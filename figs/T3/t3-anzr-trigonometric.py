"""T3, Chapter 6, fig:anzr-trigonometric. The sum 3 + 4 cos x + cos 2x and its three parts.

The program checks the identity eq:anzr-angle, and that the sum is 0 only at pi."""

from math import cos, pi

from mhb.figlib import FULL, figure

X = [2 * pi * k / 240 for k in range(241)]
S = [3 + 4 * cos(x) + cos(2 * x) for x in X]
assert all(abs(s - 2 * (1 + cos(x)) ** 2) < 1e-12 for s, x in zip(S, X, strict=True))
assert [k for k, s in enumerate(S) if s < 1e-9] == [120] and max(S) == S[0] == 8
ALT = ("Four graphs over one period from 0 to 2 pi. The solid one is the sum. It falls from 8 to 0 at pi, where it "
       "touches the axis, and rises to 8 again. The constant 3 is dotted. The dashed graph of 4 cos theta goes from 4 "
       "to -4 at pi and back. The dash-dotted graph of cos 2 theta goes between 1 and -1, and it is 1 at 0, at pi and "
       "at 2 pi.")


@figure("t3-anzr-trigonometric", size=(FULL * 0.8, 2.5), aspect="auto", alt=ALT)
def trigonometric(c):
    c.axes(0, 2 * pi, -4, 8, xlabel=r"\theta", ylabel="", xticks=[pi / 2, pi, 3 * pi / 2, 2 * pi],
           xticklabels=["", r"\pi", "", r"2\pi"], yticks=[-4, 4, 8], over=0.6, zero="0")
    c.label((pi / 2, 0), r"\frac{\pi}{2}", pos="above right", size="footnotesize", gap=3)
    c.label((3 * pi / 2, 0), r"\frac{3\pi}{2}", pos="above left", size="footnotesize", gap=3)
    c.curve([(0, 3), (2 * pi, 3)], color="series3", dash="dotted", width=1.2)
    c.curve([(x, 4 * cos(x)) for x in X], color="series2", dash="dashed", width=1.0)
    c.curve([(x, cos(2 * x)) for x in X], color="series4", dash="dash dot", width=1.0)
    c.curve(list(zip(X, S, strict=True)), color="series1", width=1.4)
