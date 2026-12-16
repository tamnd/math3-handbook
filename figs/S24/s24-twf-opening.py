"""S24, Chapter 1, fig:twf-opening (index.md).

Twelve small graphs without names, in a 4 x 3 grid with the letters (a) to (l). They are the graphs of the twelve
basic functions of the chapter in a mixed order: (a) sin x, (b) x^3, (c) ln x, (d) |x|, (e) 1/x, (f) the logistic
function, (g) x^2, (h) floor x, (i) e^x, (j) sqrt x, (k) cos x, (l) x. The answer is in 05-twf-features.md
(ex:twf-opening). All panels show the window -4 <= x <= 4, -2.5 <= y <= 2.5 at one scale; the ticks are at 2.
"""
import math

from mhb.figlib import FULL, figure

X0, X1, Y0, Y1 = -4.0, 4.0, -2.5, 2.5
ORDER = ["sin", "cube", "ln", "abs", "recip", "logistic", "square", "floor", "exp", "sqrt", "cos", "id"]
F = {
    "id": (lambda x: x, X0, X1),
    "square": (lambda x: x * x, X0, X1),
    "cube": (lambda x: x ** 3, X0, X1),
    "recip": (lambda x: 1 / x, X0, X1),
    "sqrt": (lambda x: math.sqrt(x), 0.0, X1),
    "exp": (math.exp, X0, X1),
    "ln": (math.log, 0.02, X1),
    "sin": (math.sin, X0, X1),
    "cos": (math.cos, X0, X1),
    "abs": (abs, X0, X1),
    "logistic": (lambda x: 1 / (1 + math.exp(-x)), X0, X1),
}
assert len(set(ORDER)) == 12 and set(ORDER) == set(F) | {"floor"}
assert abs(F["logistic"][0](0) - 0.5) < 1e-12 and F["ln"][0](1) == 0 and F["exp"][0](0) == 1

ALT = ("Twelve small graphs in three rows of four, labelled (a) to (l), each on the same small axes. (a) is a wave through "
       "the origin. (b) is an S-shaped cubic through the origin. (c) rises slowly from far down near the y-axis and "
       "crosses the x-axis at 1. (d) is a V with its corner at the origin. (e) has two branches, one in the first "
       "quadrant and one in the third. (f) is an S-shaped curve that rises from near 0 to near 1 and crosses the "
       "y-axis at one half. (g) is a parabola with its vertex at the origin. (h) is a staircase of horizontal steps. "
       "(i) rises from near 0 on the left and crosses the y-axis at 1. (j) starts at the origin and rises slowly to the "
       "right. (k) is a wave with its top on the y-axis. (l) is a straight line through the origin.")


@figure("s24-twf-opening", size=(FULL, 3.5), panels=12, cols=4, aspect="auto", alt=ALT)
def opening(cs):
    for c, name in zip(cs, ORDER):
        c.view(X0 - 0.2, X1 + 0.5, Y0 - 0.1, Y1 + 0.5)
        c.axes(X0, X1, Y0, Y1, xlabel="", ylabel="", xticks=[-2, 2], yticks=[-2, 2], zero="",
               xticklabels=["", ""], yticklabels=["", ""], over=0.3)
        if name == "floor":
            for n in range(-2, 3):
                c.segment((n, n), (n + 1, n), color="accent", width=1.2)
                c.point((n, n), color="accent", r=1.2)
                c.point((n + 1, n), color="accent", r=1.2, hollow=True)
        elif name == "recip":
            c.function(F[name][0], X0, -0.4, n=200, color="accent")
            c.function(F[name][0], 0.4, X1, n=200, color="accent")
        else:
            f, a, b = F[name]
            c.function(f, a, b, n=240, ymax=Y1, color="accent")
