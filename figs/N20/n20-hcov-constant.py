"""N20, Chapter 1, fig:hcov-constant. The constant omega_s 2^(-s) for 0 <= s <= 6.

The program checks the values at whole numbers against the volumes of balls of diameter 1, and the maximum between 0
and 1.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def constant(s):
    return math.pi ** (s / 2) / math.gamma(s / 2 + 1) / 2 ** s


BALLS = {0: 1, 1: 1, 2: math.pi / 4, 3: math.pi / 6, 4: math.pi ** 2 / 32, 5: math.pi ** 2 / 60, 6: math.pi ** 3 / 384}
assert all(math.isclose(constant(n), v) for n, v in BALLS.items())
T = np.linspace(0, 6, 6001)
V = [constant(t) for t in T]
TOP = int(np.argmax(V))
assert math.isclose(V[TOP], 1.039, abs_tol=5e-4) and math.isclose(T[TOP], 0.477, abs_tol=2e-3)
assert all(a > b for a, b in zip(V[TOP:], V[TOP + 1:]))

ALT = ("A curve over the numbers s from 0 to 6. It begins at height 1, rises a little, is at height 1 again for s = 1 "
       "and then falls to 0.79 at 2, 0.52 at 3, 0.31 at 4, 0.16 at 5 and 0.08 at 6. Dots mark these points.")


@figure("n20-hcov-constant", size=(FULL * 0.8, 2.1), aspect="auto", alt=ALT)
def draw(c):
    c.axes(0, 6, 0, 1.1, xlabel="s", ylabel=r"\omega_s 2^{-s}", xticks=[0, 1, 2, 3, 4, 5, 6], yticks=[0.5, 1],
           over=0.06)
    c.helper((0, 1), (1, 1))
    c.curve([(t, constant(t)) for t in np.linspace(0, 6, 181)], color="accent")
    for n, v in BALLS.items():
        c.point((n, v), color="ink", r=1.7)
    c.label((2, BALLS[2]), r"\frac{\pi}{4}", pos="above right", gap=3)
    c.label((3, BALLS[3]), r"\frac{\pi}{6}", pos="above right", gap=3)
