"""N11, Chapter 6, fig:esc-spaces. Nested spaces of functions on the unit ball, with a function between each pair.

The program checks the quotients that decide two of the examples: 1/log(r/3) against r^gamma, and the gradient of
x_1/log(r/3) against the same power.
"""

import math

from mhb.figlib import FULL, figure

G = 0.5
Q = [abs(1 / math.log(10.0 ** -k / 3)) / 10 ** (-k * G) for k in range(2, 12)]
assert all(b > a for a, b in zip(Q, Q[1:])) and Q[-1] > 1e3       # not Hölder continuous at 0
D = [abs(1 / math.log(r / 3) - 1 / math.log(r / 3) ** 2) for r in (10.0 ** -k for k in range(2, 60))]
assert D[-1] < 0.01 and D[8] / 10 ** (-10 * G) > 1e3              # the gradient goes to 0, slower than a power

RINGS = [(r"C(\bar B_1)", r"\frac{1}{\log (|x|/3)}"), (r"C^{0,\gamma}(\bar B_1)", r"|x|^\gamma"),
         (r"C^{0,1}(\bar B_1)", "|x|"), (r"C^1(\bar B_1)", r"\frac{x_1}{\log (|x|/3)}"),
         (r"C^{1,\gamma}(\bar B_1)", r"|x|^{1+\gamma}"), (r"C^2(\bar B_1)", "")]

ALT = ("Six nested frames with names of spaces. From the outside to the inside: continuous functions, Hölder "
       "continuous functions, Lipschitz functions, functions of class C^1, of class C^(1,gamma), and of class C^2. "
       "Between two frames stands one function each.")


@figure("n11-esc-spaces", size=(FULL * 0.8, 2.7), aspect="auto", alt=ALT)
def draw(c):
    c.view(-0.1, 10.1, -0.1, 7.1)
    for k, (space, example) in enumerate(RINGS):
        x0, x1, y0, y1 = 0.35 * k, 10 - 0.35 * k, 0.14 * k, 7 - 1.07 * k
        c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="ink" if k in (0, 5) else "muted", width=0.8, closed=True)
        c.label((x0 + 1.25, y1 - 0.5), space, pos="center", size="footnotesize")
        if example:
            c.label((x1 - 1.35, y1 - 0.5), example, pos="center", size="footnotesize", color="accent")
