"""N1, Chapter 13, fig:num-newton-failures. Three ways in which Newton's method fails.

(a) A cycle: f(x) = x^3 - 2x + 2 from x_0 = 0 gives x_1 = 1 and x_2 = 0, and the steps repeat; the root -1.769 is
far away. (b) A nearly flat tangent: f(x) = x^3 - x - 1 from x_0 = 0.5, where f'(0.5) = -0.25, sends x_1 to -5.
(c) A runaway: f(x) = x^(1/3), the real cube root, gives x_{n+1} = -2 x_n, so 1, -2, 4 move away from the root 0.
The program computes the steps with x - f(x)/f'(x) and checks the values of the caption.
"""

import math

from mhb.figlib import FULL, figure, style


def cbrt(x):
    return math.copysign(abs(x) ** (1 / 3), x)


CASES = [
    (lambda x: x ** 3 - 2 * x + 2, lambda x: 3 * x * x - 2, 0.0, 2, (-2.1, 1.7, -1.6, 4.2)),
    (lambda x: x ** 3 - x - 1, lambda x: 3 * x * x - 1, 0.5, 1, (-5.6, 2.0, -2.2, 1.9)),
    (cbrt, lambda x: abs(x) ** (-2 / 3) / 3, 1.0, 2, (-2.6, 4.6, -1.8, 1.9)),
]
STEPS = []
for f, df, x, n, _ in CASES:
    xs = [x]
    for _ in range(n):
        xs.append(xs[-1] - f(xs[-1]) / df(xs[-1]))
    STEPS.append(xs)
assert STEPS[0] == [0.0, 1.0, 0.0]
assert abs(STEPS[1][1] + 5) < 1e-12
assert all(abs(a - b) < 1e-12 for a, b in zip(STEPS[2], [1.0, -2.0, 4.0]))
ROOTS = [-1.7692923542386314, 1.324717957244746, 0.0]
assert abs(CASES[0][0](ROOTS[0])) < 1e-12

ALT = ("Three panels. Left: a cubic curve, with two tangent lines that send 0 to 1 and 1 back to 0, a closed "
       "loop. Middle: a cubic curve with a nearly flat tangent at 0.5 that meets the axis far to the left, at -5. "
       "Right: the cube root curve, with tangents that send 1 to -2 and -2 to 4, farther from 0 at each step.")
NAMES = ["a cycle", "a flat tangent", "a runaway"]


@figure("n1-newton-failures", size=(FULL, 2.1), panels=3, share=True, aspect="auto", alt=ALT)
def failures(*cs):
    for k, c in enumerate(cs):
        f, df, _, _, (x0, x1, y0, y1) = CASES[k]

        def T(x, y):
            return ((x - x0) / (x1 - x0), (y - y0) / (y1 - y0))

        c.path([T(x0, 0), (1.06, T(x0, 0)[1])], color="ink", width=style.AXIS, arrow="->")
        c.label((1.06, T(x0, 0)[1]), "x", pos="below left", gap=2)
        xs = [x0 + (x1 - x0) * j / 300 for j in range(301)]
        c.curve([T(x, f(x)) for x in xs if y0 <= f(x) <= y1], color="ink")
        s0 = STEPS[k][0]
        c.helper(T(s0, 0), T(s0, f(s0)))
        for j, (a, b) in enumerate(zip(STEPS[k], STEPS[k][1:])):
            c.segment(T(a, f(a)), T(b, 0), color="accent", width=style.VECTOR)
            if y0 <= f(b) <= y1:
                c.helper(T(b, 0), T(b, f(b)))
            c.point(T(a, f(a)), color="accent", r=1.3)
        for j, x in enumerate(STEPS[k][:2] if k == 0 else STEPS[k]):
            c.point(T(x, 0), r=1.3, label=f"x_{j}", pos="below" if f(x) >= 0 else "above", size="footnotesize")
        c.point(T(ROOTS[k], 0), hollow=True, r=1.7)
        c.view(-0.03, 1.1, -0.04, 1.04)
        c.caption = NAMES[k]
