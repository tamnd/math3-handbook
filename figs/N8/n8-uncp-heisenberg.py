"""N8, Chapter 11, fig:uncp-heisenberg. The spreads as boxes in the time-frequency plane.

The box of f is [-D(f), D(f)] x [-D(f^), D(f^)]. For exp(-pi a x^2) the spreads are 1/(2 sqrt(pi a)) and
sqrt(a)/(2 sqrt(pi)); for exp(-|x|) they are 1/sqrt 2 and 1/(2 pi). The program computes the spreads by Simpson's
rule from f and f', and checks 0.2821, 0.5642, 0.1410, 0.7071, 0.1592 and the areas 0.3183 and 0.4502.
"""

import math

from mhb.figlib import FULL, figure

PI = math.pi


def simpson(h, a, b, m):
    d = (b - a) / m
    return (h(a) + h(b) + sum((4 if j % 2 else 2) * h(a + j * d) for j in range(1, m))) * d / 3


def spreads(f, df):
    """The spreads of an even f and of its transform, with |xi f^| = |f'|/(2 pi)."""
    n = simpson(lambda x: f(x) ** 2, 0, 20, 20000)
    return (math.sqrt(simpson(lambda x: (x * f(x)) ** 2, 0, 20, 20000) / n),
            math.sqrt(simpson(lambda x: df(x) ** 2, 0, 20, 20000) / n) / (2 * PI))


def gauss(a):
    return spreads(lambda x: math.exp(-PI * a * x * x), lambda x: -2 * PI * a * x * math.exp(-PI * a * x * x))


G1, G4 = gauss(1), gauss(0.25)
E = spreads(lambda x: math.exp(-x), lambda x: -math.exp(-x))
assert [round(s, 4) for s in G1 + G4 + E] == [0.2821, 0.2821, 0.5642, 0.141, 0.7071, 0.1592]
assert round(4 * G1[0] * G1[1], 4) == round(4 * G4[0] * G4[1], 4) == 0.3183
assert round(4 * E[0] * E[1], 4) == 0.4502

ALT = ("Two panels with the axes x and xi. Left: a filled square with half-sides 0.2821 for exp(-pi x^2), and a "
       "dashed box with half-sides 0.5642 and 0.1410 for exp(-pi x^2/4); both have the area 0.3183. Right: a filled "
       "box with half-sides 0.7071 and 0.1592 for exp(-|x|), of area 0.4502. Its corner lies outside the curve x xi "
       "= 1/(4 pi), on which the corners of the two boxes on the left lie.")


def box(c, s, dash, fill):
    pts = [(-s[0], -s[1]), (s[0], -s[1]), (s[0], s[1]), (-s[0], s[1])]
    if fill:
        c.region(pts, color="accent")
    c.polygon(pts, color="accent" if fill else "ink", width=1.0, dash=dash)


@figure("n8-uncp-heisenberg", size=(FULL * 0.9, 1.9), panels=2, share=True, alt=ALT)
def heisenberg(left, right):
    for c in (left, right):
        c.axes(-0.85, 0.85, -0.4, 0.4, xlabel="x", ylabel=r"\xi", xticks=[-0.5, 0, 0.5], yticks=[-0.25, 0, 0.25],
               xticklabels=[r"-\tfrac12", "0", r"\tfrac12"], yticklabels=[r"-\tfrac14", "0", r"\tfrac14"], over=0.08,
               origin=(-0.85, -0.4))
        c.segment((-0.85, 0), (0.85, 0), color="muted", width=0.4)
        c.segment((0, -0.4), (0, 0.4), color="muted", width=0.4)
    box(left, G1, "solid", True)
    box(left, G4, "dashed", False)
    box(right, E, "solid", True)
    for s in (G1, G4):
        left.point(s, r=1.5)
    left.label(G1, r"e^{-\pi x^2}", pos="above right", size="scriptsize", gap=2)
    left.label((0.6, 0.141), r"e^{-\pi x^2/4}", pos="above", size="scriptsize", gap=3)
    right.function(lambda x: 1 / (4 * PI * x), 0.2, 0.85, n=120, color="ink", width=0.8, dash="densely dashed")
    right.point(E, r=1.5)
    right.label((-0.42, E[1]), r"e^{-|x|}", pos="above", size="scriptsize", gap=3)
    right.label((0.27, 1 / (4 * PI * 0.27)), r"x \xi = \frac{1}{4\pi}", pos="right", size="scriptsize", gap=6)
