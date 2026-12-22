"""N11, Chapter 1, fig:esb-truncation. The positive part of a function and its cut at a height.

u(x) = 1.3 sin x + 0.5 sin 2x on (-pi, pi), k = 0.8. The program checks that the energy of u is the sum of the energies of
min(u, k) and (u - k)_+.
"""

import math

from mhb.figlib import FULL, figure

K = 0.8


def u(x):
    return 1.3 * math.sin(x) + 0.5 * math.sin(2 * x)


def du(x):
    return 1.3 * math.cos(x) + math.cos(2 * x)


N = 20000
H = 2 * math.pi / N
XS = [-math.pi + (i + 0.5) * H for i in range(N)]
low = sum(du(x) ** 2 for x in XS if u(x) <= K) * H
high = sum(du(x) ** 2 for x in XS if u(x) > K) * H
assert abs(low + high - math.pi * (1.3 ** 2 + 1)) < 1e-6 and low > 1 and high > 1
assert 0.5 < high / low

PTS = [-math.pi + 2 * math.pi * i / 400 for i in range(401)]
ALT = ("Three panels over the same interval. (a) A wave: a valley left of 0 and a hill right of 0. (b) The hill alone; "
       "left of 0 the graph is flat at height 0, with a corner at 0. (c) The wave in two pieces. A dashed line at the "
       "height k cuts the hill. One graph is the wave with a flat top at k. The other is the part of the hill above k, "
       "moved down to the axis.")


@figure("n11-esb-truncation", size=(FULL * 0.95, 1.9), panels=3, share=False, aspect="auto", alt=ALT)
def draw(one, two, three):
    for c in (one, two, three):
        c.axes(-3.3, 3.3, -1.75, 1.85, xlabel="x", ylabel="", xticks=[], yticks=[], over=0.25)
    one.path([(x, u(x)) for x in PTS], color="ink", width=1.4)
    one.label((2.0, u(2.0)), "u", pos="above right", gap=2)
    two.path([(x, u(x)) for x in PTS if x <= 0], color="muted", width=0.6, dash="dashed")
    two.path([(x, max(u(x), 0)) for x in PTS], color="accent", width=1.4)
    two.label((2.0, u(2.0)), "u_+", pos="above right", color="accent", gap=2)
    three.segment((-3.1, K), (3.1, K), color="muted", width=0.5, dash="dashed")
    three.path([(x, u(x)) for x in PTS if u(x) >= K], color="muted", width=0.6, dash="dashed")
    three.path([(x, min(u(x), K)) for x in PTS], color="ink", width=1.4)
    three.path([(x, max(u(x) - K, 0)) for x in PTS if x > 0], color="accent", width=1.4)
    three.label((-3.0, K), "k", pos="above", size="footnotesize", gap=2)
    three.label((-1.4, u(-1.4)), r"\min(u, k)", pos="below right", size="scriptsize", gap=3)
    three.label((1.3, 0), "(u - k)_+", pos="below right", color="accent", size="scriptsize", gap=3)
