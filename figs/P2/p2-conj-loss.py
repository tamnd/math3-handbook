"""P2, Chapter 7, fig:conj-loss (05-conj-decision.md). Posterior expected losses for Beta(3, 11).

The squared loss has E(p - a)^2 = Var p + (E p - a)^2. The absolute loss has E|p - a| = E p - a + 2 E(a - p)^+, with
E(a - p)^+ = a F(a; 3, 11) - (3/14) F(a; 4, 11). The program asserts the values of ex:conj-loss: 0.01122 at the mean
and 0.01142 at the median for the squared loss; 0.08428 at the median and 0.08497 at the mean for the absolute loss.
"""

from conjkit import beta_cdf, beta_q, graph

from mhb.figlib import FULL, figure, style

A, B = 3, 11
MEAN = A / (A + B)
VAR = A * B / ((A + B) ** 2 * (A + B + 1))
MED = beta_q(0.5, A, B)


def sq(a):
    return VAR + (MEAN - a) ** 2


def ab(a):
    return MEAN - a + 2 * (a * beta_cdf(a, A, B) - MEAN * beta_cdf(a, A + 1, B))


assert round(MEAN, 3) == 0.214 and round(MED, 3) == 0.200
assert round(sq(MEAN), 5) == 0.01122 and round(sq(MED), 5) == 0.01142
assert round(ab(MED), 5) == 0.08428 and round(ab(MEAN), 5) == 0.08497
assert all(ab(MED) <= ab(MED + d) for d in (-0.01, -0.001, 0.001, 0.01))

ALT = ("Two convex curves over the guess a from 0 to 0.5. Left, a parabola with its lowest point at 0.214 and a dot "
       "slightly higher at 0.200. Right, a curve with its lowest point at 0.200 and a dot slightly higher at 0.214.")


@figure("p2-conj-loss", size=(FULL, 1.9), panels=2, share=False, aspect="auto", alt=ALT)
def loss(a, b):
    a.axes(0, 0.5, 0, 0.1, xlabel="a", ylabel="", xticks=[0, 0.214, 0.5], yticks=[0.05, 0.1], origin=(0, 0),
           zero="", over=0.02)
    a.curve(graph(sq, 0, 0.5), color="accent", width=style.CURVE)
    a.segment((MEAN, 0), (MEAN, sq(MEAN)), color="muted", width=style.CONSTR, dash="dashed")
    a.point((MED, sq(MED)), color="ink", r=1.5)
    a.caption = "squared loss"
    b.axes(0, 0.5, 0, 0.32, xlabel="a", ylabel="", xticks=[0, 0.2, 0.5], yticks=[0.1, 0.2, 0.3], origin=(0, 0),
           zero="", over=0.02)
    b.curve(graph(ab, 0, 0.5), color="accent", width=style.CURVE)
    b.segment((MED, 0), (MED, ab(MED)), color="muted", width=style.CONSTR, dash="dashed")
    b.point((MEAN, ab(MEAN)), color="ink", r=1.5)
    b.caption = "absolute loss"
