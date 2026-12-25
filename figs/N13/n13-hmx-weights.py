"""N13, Chapter 1, fig:hmx-weights. A weight and its centred maximal function.

The weight w is 1 on [0, 1], 2 on [2, 2.5] and 0 elsewhere. The mean over (x - r, x + r) is monotone in r between two
radii at which an end point meets a jump of w, so Mw(x) is the largest mean over these radii and the limit w(x) for
r -> 0. In the gap at x = 1.75 the best radius is 3/4: the interval (1, 2.5) has the mass 1 and the mean 2/3.
"""

from fractions import Fraction as Fr

from mhb.figlib import FULL, figure

BLOCKS = ((Fr(0), Fr(1), 1), (Fr(2), Fr(5, 2), 2))


def mass(a, b):
    return sum(v * max(0, min(b, q) - max(a, p)) for p, q, v in BLOCKS)


def best(x):
    radii = [abs(x - e) for p, q, _ in BLOCKS for e in (p, q) if x != e]
    out = max((mass(x - r, x + r) / (2 * r), r) for r in radii)
    return max(out, (next((v for p, q, v in BLOCKS if p < x < q), 0), 0))


assert best(Fr(7, 4)) == (Fr(2, 3), Fr(3, 4)) and mass(Fr(1), Fr(5, 2)) == 1
for x in (Fr(-7, 5), Fr(3, 10), Fr(13, 10), Fr(9, 4), Fr(33, 10)):
    num = max(mass(x - r, x + r) / (2 * r) for r in (Fr(k, 500) for k in range(1, 3000)))
    assert num <= best(x)[0] <= num + Fr(1, 50)

ALT = ("A weight with a block of height 1 over the interval from 0 to 1 and a block of height 2 over the interval from 2 to "
       "2.5, shaded, and its maximal function. The maximal function equals the weight on the higher block, is at least "
       "the weight on the lower one, and is positive everywhere. In the gap at 1.75 it is 2/3, and a thick interval "
       "from 1 to 2.5 on the axis shows the best mean.")


@figure("n13-hmx-weights", size=(FULL * 0.95, 1.9), aspect="auto", alt=ALT)
def weights(c):
    for p, q, v in BLOCKS:
        c.region([(float(p), 0), (float(q), 0), (float(q), v), (float(p), v)], color="muted", k=0.3)
    c.axes(-2, 5, 0, 2.2, xlabel="x", ylabel="", xticks=[0, 1, 1.75, 2.5], xticklabels=["0", "1", "1.75", "2.5"],
           yticks=[1, 2], over=0.2, zero="", origin=(-2, 0))
    cuts = [Fr(-2), Fr(0), Fr(1), Fr(2), Fr(5, 2), Fr(5)]
    for a, b in zip(cuts, cuts[1:]):
        n = 200
        xs = [a + (b - a) * Fr(2 * k + 1, 2 * n) for k in range(n)]
        xs = [a + Fr(1, 10 ** 6), *xs, b - Fr(1, 10 ** 6)]
        c.curve([(float(x), float(best(x)[0])) for x in xs], color="accent", width=1.2)
    c.segment((1, 0), (2.5, 0), color="accent", width=2.4)
    c.helper((1.75, 0), (1.75, 2 / 3))
    c.point((1.75, 2 / 3), r"\tfrac23", pos="above", color="accent", size="scriptsize")
    c.label((0.5, 0.5), "w", pos="center", size="scriptsize")
    c.label((2.25, 1), "w", pos="center", size="scriptsize")
    c.label((3.1, float(best(Fr(31, 10))[0])), "Mw", pos="above right", size="scriptsize", color="accent", gap=2)
