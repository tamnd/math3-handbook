"""N13, Chapter 8, fig:hhs-subharmonic. |G| and |G|^(1/2) for G(z) = z(z + 2) on two circles of the radius 0.4.

The centers are the zero a = 0 and a = 0.3. The program checks that the value at a is at most the mean over the circle, for both
functions and both centers.
"""

import cmath
import math

from mhb.figlib import FULL, figure

R, N = 0.4, 720
ALT = ("Two panels with curves over the angle from 0 to 2 pi. Left, around the zero, both curves are almost constant and their means "
       "are above the value 0 at the center. Right both curves dip near the angle pi, and their means are a little above the values "
       "at the center.")


def g(z):
    return abs(z * (z + 2))


DATA = {}
for a in (0, 0.3):
    v = [g(a + R * cmath.exp(2j * math.pi * k / N)) for k in range(N + 1)]
    w = [math.sqrt(y) for y in v]
    m = (sum(v[:-1]) / N, sum(w[:-1]) / N)
    assert g(a) < m[0] and math.sqrt(g(a)) < m[1]
    DATA[a] = (v, w, m)


@figure("n13-hhs-subharmonic", size=(FULL * 0.95, 2.2), panels=2, share=True, aspect="auto", alt=ALT)
def subharmonic(left, right):
    for c, a in ((left, 0), (right, 0.3)):
        v, w, m = DATA[a]
        c.axes(0, 2 * math.pi, 0, 2, xlabel="s", ylabel="", xticks=[math.pi, 2 * math.pi], xticklabels=[r"\pi", r"2\pi"],
               yticks=[1, 2], origin=(0, 0), zero="", over=0.15)
        for vals, mean, color, at in ((v, m[0], "ink", g(a)), (w, m[1], "accent", math.sqrt(g(a)))):
            c.path([(2 * math.pi * k / N, vals[k]) for k in range(0, N + 1, 5)], color=color, width=1.2)
            c.path([(0, mean), (2 * math.pi, mean)], color=color, width=0.8, dash="dashed")
            c.point((0, at), color=color, r=1.9)
        c.caption = "$a = 0$" if a == 0 else "$a = 0.3$"
    right.label((1.0, DATA[0.3][0][115]), "|G|", pos="above right", size="scriptsize", gap=2)
    right.label((math.pi, DATA[0.3][1][360]), "|G|^{1/2}", pos="below", size="scriptsize", gap=3)
    left.label((2.0, DATA[0][0][229]), "|G|", pos="below", size="scriptsize", gap=4)
    left.label((2.0, DATA[0][1][229]), "|G|^{1/2}", pos="above", size="scriptsize", gap=4)
