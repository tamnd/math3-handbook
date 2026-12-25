"""N11, Chapter 8, fig:eei-profile. The profile tanh(s / sqrt 2), its energy density, and level lines in the plane."""

import math

from mhb.figlib import FULL, figure

R2 = math.sqrt(2)


def g(s):
    return math.tanh(s / R2)


def density(s):
    """(1/2) g'^2 + (1/4) (1 - g^2)^2 = (1/2) (1 - g^2)^2"""
    return (1 - g(s) ** 2) ** 2 / 2


assert abs(sum(density(-20 + i / 100) for i in range(4001)) / 100 - 2 * R2 / 3) < 1e-6
S, HH = 0.7, 1e-4
assert abs(-(g(S + HH) - 2 * g(S) + g(S - HH)) / HH ** 2 - g(S) + g(S) ** 3) < 1e-5
E = (1 / math.sqrt(5), 2 / math.sqrt(5))
assert abs(g(E[0] * 0.3 + E[1] * 0.4) - math.tanh((0.3 + 2 * 0.4) / math.sqrt(10))) < 1e-12

ALT = ("(a) A curve that rises from -1 to 1 between two dashed horizontal lines, and a dashed bump of the height 1/2 "
       "around 0. (b) Five parallel lines that fall to the right, with the values from -0.9 to 0.9, and an arrow "
       "orthogonal to them.")


@figure("n11-eei-profile", size=(FULL * 0.95, 2.1), panels=2, share=False, aspect="auto", ratios=(1.4, 1), alt=ALT)
def draw(one, two):
    one.axes(-5, 5, -1, 1.1, xlabel="s", ylabel="", xticks=[-4, -2, 2, 4], yticks=[-1, 1], over=0.3, zero="")
    one.label((0, 0), "0", pos="below right", size="footnotesize")
    for y, s0, s1 in ((-1, -5, -0.85), (1, 0.15, 5)):
        one.segment((s0, y), (s1, y), color="muted", width=0.8, dash="dashed")
    ss = [-5 + i / 20 for i in range(201)]
    one.path([(s, density(s)) for s in ss], color="ink", width=1.0, dash="dashed")
    one.path([(s, g(s)) for s in ss], color="accent", width=1.3)
    two.aspect = "equal"
    b = 3.0
    two.polygon([(-b, -b), (b, -b), (b, b), (-b, b)], color="muted", width=0.8)
    for v in (-0.9, -0.5, 0, 0.5, 0.9):
        s = math.sqrt(10) * math.atanh(v)          # x + 2y = s
        x0, x1 = max(-b, s - 2 * b), min(b, s + 2 * b)
        two.segment((x0, (s - x0) / 2), (x1, (s - x1) / 2), color="accent", width=1.4 if v == 0 else 0.9)
        two.label((x1, (s - x1) / 2), f"{v:g}", pos="right" if x1 == b else "below", size="footnotesize")
    two.arrow((0, 0), (1.3 * E[0], 1.3 * E[1]), "ink", 1.1)
    two.label((1.3 * E[0], 1.3 * E[1]), "e", pos="right")
