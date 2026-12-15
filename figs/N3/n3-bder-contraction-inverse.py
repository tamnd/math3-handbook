"""N3, Chapter 11, fig:bder-contraction-inverse.

The proof of the inverse function theorem for f(x) = x^3 + x near a = 1, with A = f'(1) = 4. To solve f(x) = y for
y = 2.3, it iterates phi(x) = x + (y - f(x))/4. (a) The graph of f with the box [0.6, 1.4] x [f(0.6), f(1.4)] and the
level y = 2.3. (b) The graph of phi on [0.6, 1.4], which maps the interval into itself with |phi'| <= 0.72, and the
iterates from x_0 = 0.6 as a staircase. They converge to the solution x = 1.0712.

The method: the program checks that phi maps [0.6, 1.4] into itself, bounds |phi'| on samples, and runs the
iteration until the steps fall below 1e-12.
"""

from mhb.figlib import FULL, figure

Y = 2.3


def f(x):
    return x ** 3 + x


def phi(x):
    return x + (Y - f(x)) / 4


X = [0.6 + 0.8 * i / 200 for i in range(201)]
assert all(0.6 <= phi(x) <= 1.4 for x in X)
assert max(abs(1 - (3 * x * x + 1) / 4) for x in X) <= 0.72 + 1e-12
IT = [0.6]
while len(IT) < 2 or abs(IT[-1] - IT[-2]) > 1e-12:
    IT.append(phi(IT[-1]))
P = IT[-1]
assert abs(P - 1.0712) < 1e-4 and abs(f(P) - Y) < 1e-12
STAIR = [(IT[0], 0.6)]
for x, nx in zip(IT[:6], IT[1:7]):
    STAIR += [(x, nx), (nx, nx)]
ALT = ("Two panels. Left: an increasing cubic graph over 0.4 to 1.6, a shaded box around the point (1, 2), and a "
       "horizontal line at height 2.3 that meets the graph inside the box. Right: a square with the diagonal and the "
       "graph of a map that stays inside the square, with a staircase of iterates from 0.6 that closes in on the "
       "crossing at 1.071.")


@figure("n3-bder-contraction-inverse", size=(FULL * 0.9, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def contraction(a, b):
    a.view(0.3, 1.75, 0.3, 4.6)
    a.region([(0.6, f(0.6)), (1.4, f(0.6)), (1.4, f(1.4)), (0.6, f(1.4))], color="accent")
    a.axes(0.4, 1.6, 0.4, 4.3, xlabel="x", ylabel="", xticks=[0.6, 1, 1.4], yticks=[2, 2.3],
           yticklabels=["2", ""], origin=(0.4, 0.4), zero="", over=0.08)
    a.curve([(0.4 + 1.2 * i / 200, f(0.4 + 1.2 * i / 200)) for i in range(201)], color="ink", width=0.9)
    a.segment((0.4, Y), (1.6, Y), color="accent", width=0.6, dash="dashed")
    a.label((1.6, Y), r"y = 2.3", pos="below left", size="scriptsize", color="accent")
    a.point((1, 2), r"(a, f(a))", pos="below right", size="scriptsize")
    a.point((P, Y), color="accent")
    a.label((0.8, f(0.8)), r"f", pos="above left", size="scriptsize")
    a.caption = r"$f(x) = x^3 + x$ near $a = 1$"
    b.view(0.5, 1.5, 0.5, 1.47)
    b.polygon([(0.6, 0.6), (1.4, 0.6), (1.4, 1.4), (0.6, 1.4)], color="muted", width=0.4)
    b.segment((0.6, 0.6), (1.4, 1.4), color="muted", width=0.5)
    b.curve([(x, phi(x)) for x in X], color="ink", width=1.0)
    b.path(STAIR, color="accent", width=0.6)
    b.label((0.6, 0.6), "0.6", pos="below", size="scriptsize")
    b.label((1.4, 0.6), "1.4", pos="below", size="scriptsize")
    b.label((1.25, phi(1.25)), r"\varphi", pos="above right", size="scriptsize")
    b.point((P, P), color="accent")
    b.caption = r"$\varphi(x) = x + \tfrac14 (2.3 - f(x))$"
