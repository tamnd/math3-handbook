"""N11, Chapter 2, fig:esm-dumbbell. Two rooms joined by a corridor, and a function that is constant in each room.

The rooms are unit squares, the corridor has the length 1 and the width w = 1/8. u is -1 in the left room, 1 in the right
room and linear in the corridor. The program checks the energy 4w = 0.5, the integral 2 + w/3 = 2.0417 of u^2, the quotient
0.245 and the bound 2.02 for the constant.
"""

import math

from mhb.figlib import FULL, figure

W = 1 / 8


def u(x):
    return max(-1.0, min(1.0, 2 * x - 3))


M = 4000
mid = [1 + (i + 0.5) / M for i in range(M)]
energy = W * 4
square = 2 + W * sum(u(x) ** 2 for x in mid) / M
assert energy == 0.5 and abs(square - (2 + W / 3)) < 1e-7 and abs(square - 2.0417) < 1e-4
assert abs(energy / square - 0.245) < 1e-3 and 2.02 < math.sqrt(square / energy) < 2.021

A, B = 0.5 - W / 2, 0.5 + W / 2
OUTLINE = [(0, 0), (1, 0), (1, A), (2, A), (2, 0), (3, 0), (3, 1), (2, 1), (2, B), (1, B), (1, 1), (0, 1)]
ALT = ("Two panels. (a) Two squares joined by a thin horizontal corridor. The left square is gray and the right one has the "
       "accent color; along the corridor one color changes into the other. (b) A graph that is constant at -1, rises along a "
       "line from -1 to 1 over the corridor, and is constant at 1.")


@figure("n11-esm-dumbbell", size=(FULL * 0.95, 1.7), panels=2, share=False, aspect="auto", alt=ALT)
def draw(one, two):
    one.view(-0.05, 3.05, -0.35, 1.35)
    one.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], fill="ink!22", color="ink!22", width=0.1)
    one.polygon([(2, 0), (3, 0), (3, 1), (2, 1)], fill="accent!40", color="accent!40", width=0.1)
    steps = 12
    for i in range(steps):
        t = (i + 0.5) / steps
        tint = f"ink!{round(22 * (1 - 2 * t))}" if t < 0.5 else f"accent!{round(40 * (2 * t - 1))}"
        a, b = 1 + i / steps, 1 + (i + 1) / steps
        one.polygon([(a, A), (b, A), (b, B), (a, B)], fill=tint, color=tint, width=0.1)
    one.polygon(OUTLINE, color="ink", width=1.0)
    one.label((0.5, 0.5), "u = -1", pos="center", size="footnotesize")
    one.label((2.5, 0.5), "u = 1", pos="center", size="footnotesize")
    one.label((1.5, B), "w", pos="above", size="footnotesize", gap=3)
    two.axes(0, 3.4, -1.2, 1.3, xlabel="x_1", ylabel="u", xticks=[1, 2, 3], yticks=[-1, 1], over=0.12)
    two.path([(0, -1), (1, -1), (2, 1), (3, 1)], color="accent", width=1.4)
