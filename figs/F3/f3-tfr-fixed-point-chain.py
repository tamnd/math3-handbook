"""F3, Chapter 4, fig:tfr-fixed-point-chain. The iterates alpha, f(alpha), f(f(alpha)) and so on of a function f with
f(x) >= x, drawn as a staircase between the graph and the diagonal. The iterates increase, and their supremum beta is
a fixed point. For a normal function f on the ordinals this is the proof of the fixed point theorem.

The model on the real line is f(x) = 4 - (4 - x)(0.5 + 0.04 (4 - x)) for x <= 4 and f(x) = 4 + 1.6 (x - 4) above 4:
increasing, continuous and at least x. The program iterates from alpha = 0.3, checks that the iterates increase,
stay below 4 and come within 0.01 of 4, and that f(4) = 4.
"""

from mhb.figlib import FULL, figure, tint

B = 4.0


def f(x):
    if x <= B:
        return B - (B - x) * (0.5 + 0.04 * (B - x))
    return B + 1.6 * (x - B)


XS = [i * 4.6 / 400 for i in range(401)]
assert all(f(a) < f(b) for a, b in zip(XS, XS[1:])) and all(f(x) >= x for x in XS)
IT = [0.3]
for _ in range(12):
    IT.append(f(IT[-1]))
assert all(a < b < B for a, b in zip(IT, IT[1:]))
assert f(B) == B and B - IT[-1] < 0.01

ALT = ("Axes with a dashed diagonal and, in the accent colour, a rising curve above it that touches it at the point "
       "beta. A staircase starts at alpha on the horizontal axis, goes up to the curve, across to the diagonal, up "
       "to the curve again, and so on. The steps get shorter and crowd toward beta. Marks on the horizontal axis "
       "show alpha, f(alpha), f(f(alpha)) and beta.")


@figure("f3-tfr-fixed-point-chain", size=(FULL * 0.62, 2.2), alt=ALT)
def chain(c):
    c.axes(0, 4.8, 0, 4.8, xlabel="", ylabel="", xticks=(), yticks=(), zero="")
    c.path([(0.0, 0.0), (4.8, 4.8)], color="ink", width=0.5, dash="dashed")
    c.function(f, 0.0, 4.5, n=400, color="accent")
    pts = [(IT[0], 0.0)]
    for a, b in zip(IT, IT[1:]):
        pts += [(a, b), (b, b)]
    c.path(pts, color="ink", width=0.6)
    names = [r"\alpha", r"f(\alpha)", r"f(f(\alpha))"]
    for a, name in zip(IT, names):
        c.tick((a, 0.0), (0, 1))
        c.label((a, 0.0), name, pos="below", size="footnotesize")
    for a in IT[1:3]:
        c.path([(a, 0.0), (a, a)], color="light", width=0.4, dash="dotted")
    c.tick((B, 0.0), (0, 1))
    c.label((B, 0.0), r"\beta", pos="below", size="footnotesize")
    c.point((B, B), r"f(\beta) = \beta", pos="above left", color="accent", r=2.0)
