"""P3, Chapter 1, fig:pspace-three-laws. The mixed law of Section 1.5 and its three parts.

With probability 0.3 the value 1, with probability 0.4 a uniform point of [0, 2], with probability 0.3 the point
2 + C for C with the Cantor law. (a) The discrete part 0.3 1{x >= 1}. (b) The absolutely continuous part, 0.4 times
the uniform distribution function, with density 0.2 on [0, 2]. (c) The singular part, 0.3 times the Cantor function
moved to [2, 3]. (d) The sum F. The program checks F(1-) = 0.2, F(1) = 0.5, F(2) = 0.7, F(2.25) = 0.8 and F(3) = 1.
"""

from mhb.figlib import FULL, figure

DEPTH = 8


def cantor_graph(a, b, fa, fb, d):
    """The points of the Cantor function over [a, b], where it goes from fa to fb."""
    if d == 0:
        return [(a, fa), (b, fb)]
    m, t = (fa + fb) / 2, (b - a) / 3
    return cantor_graph(a, a + t, fa, m, d - 1) + cantor_graph(a + 2 * t, b, m, fb, d - 1)


def cantor(x, n=40):
    if x <= 0:
        return 0.0
    if x >= 1:
        return 1.0
    f, w = 0.0, 0.5
    for _ in range(n):
        x *= 3
        d = int(x)
        x -= d
        if d == 1:
            return f + w
        f += w * (d == 2)
        w /= 2
    return f


def F(x):
    return 0.3 * (x >= 1) + 0.4 * min(max(x / 2, 0), 1) + 0.3 * cantor(x - 2)


for x, want in [(1 - 1e-9, 0.2), (1, 0.5), (2, 0.7), (2.25, 0.8), (3, 1.0)]:
    assert abs(F(x) - want) < 1e-6, (x, F(x))

CG = cantor_graph(0.0, 1.0, 0.0, 1.0, DEPTH)
ALT = ("Four small graphs of distribution functions on the same axes from -0.3 to 3.3. (a) A single step of "
       "height 0.3 at x = 1. (b) A ramp from 0 at x = 0 to 0.4 at x = 2. (c) A Cantor staircase from 0 at x = 2 to "
       "0.3 at x = 3. (d) Their sum: a ramp to 0.2, a jump to 0.5 at x = 1, a ramp to 0.7 at x = 2, and a "
       "staircase to 1 at x = 3. The jump is in the accent.")


def frame(c, top, yticks):
    c.axes(-0.3, 3.3, 0, top, xlabel="x", ylabel="", xticks=[1, 2, 3], yticks=yticks, origin=(0, 0), over=0.15)


@figure("p3-pspace-three-laws", size=(FULL, 3.3), panels=4, cols=2, share=False, aspect="auto", alt=ALT)
def three(a, b, c, d):
    frame(a, 1, [0.3, 1])
    a.curve([(-0.3, 0), (1, 0)], color="ink")
    a.curve([(1, 0.3), (3.3, 0.3)], color="ink")
    a.segment((1, 0), (1, 0.3), color="accent", dash="dashed", width=0.8)
    a.point((1, 0), hollow=True, color="accent")
    a.point((1, 0.3), color="accent")
    a.caption = r"discrete part, mass $0.3$"
    frame(b, 1, [0.4, 1])
    b.curve([(-0.3, 0), (0, 0), (2, 0.4), (3.3, 0.4)], color="ink")
    b.caption = r"density part, mass $0.4$"
    frame(c, 1, [0.3, 1])
    c.curve([(-0.3, 0), (2, 0)] + [(2 + x, 0.3 * y) for x, y in CG] + [(3.3, 0.3)], color="ink")
    c.caption = r"singular part, mass $0.3$"
    frame(d, 1, [0.2, 0.5, 0.7, 1])
    d.curve([(-0.3, 0), (0, 0), (1, 0.2)], color="ink")
    d.curve([(1, 0.5), (2, 0.7)] + [(2 + x, 0.7 + 0.3 * y) for x, y in CG] + [(3.3, 1)], color="ink")
    d.segment((1, 0.2), (1, 0.5), color="accent", dash="dashed", width=0.8)
    d.point((1, 0.2), hollow=True, color="accent")
    d.point((1, 0.5), color="accent")
    d.caption = r"the sum $F$"
