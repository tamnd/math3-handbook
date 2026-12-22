"""D1, Chapter 6, fig:rec-roots. The roots of three characteristic polynomials, drawn as points of the plane.

Left: x^2 - x - 1 for the Fibonacci numbers, with the real roots phi and psi. Middle: x^2 - 4x + 4, with the double
root 2, drawn as a dot in a ring. Right: x^2 - x + 1 for the rule a_n = a_{n-1} - a_{n-2}, with the two complex
roots (1 +- i sqrt 3)/2 on the dashed unit circle. The method: the program finds the roots with the quadratic
formula over the complex numbers, checks that each is a root, and checks that the roots of the third polynomial
have sixth power 1, so that every solution of its rule repeats after six steps.
"""

import cmath
import math

from mhb.figlib import WIDE, figure, style

POLYS = [(1, -1, -1), (1, -4, 4), (1, -1, 1)]


def roots(a, b, c):
    d = cmath.sqrt(b * b - 4 * a * c)
    return [(-b + d) / (2 * a), (-b - d) / (2 * a)]


ROOTS = [roots(*p) for p in POLYS]
for (a, b, c), rs in zip(POLYS, ROOTS):
    for r in rs:
        assert abs(a * r * r + b * r + c) < 1e-12
assert abs(ROOTS[1][0] - ROOTS[1][1]) < 1e-12
for r in ROOTS[2]:
    assert abs(r ** 6 - 1) < 1e-12 and abs(abs(r) - 1) < 1e-12
seq = [1, 1]
for n in range(2, 20):
    seq.append(seq[-1] - seq[-2])
assert all(seq[n + 6] == seq[n] for n in range(14))

GAP = 4.3
NAMES = [r"x^2 - x - 1", r"x^2 - 4x + 4", r"x^2 - x + 1"]

ALT = ("Three small coordinate planes. The first has two dots on the horizontal axis near 1.6 and -0.6. The second "
       "has one dot in a ring at 2 on the horizontal axis. The third has a dashed unit circle with two dots on it, "
       "at one half plus and minus about 0.87 times i.")


@figure("d1-characteristic-roots", size=(WIDE, 1.5), aspect="equal", alt=ALT)
def roots_fig(c):
    for k, rs in enumerate(ROOTS):
        ox = k * GAP
        c.axes(ox - 1.3, ox + 2.5, -1.2, 1.2, xlabel="", ylabel="", xticks=[ox - 1, ox + 1, ox + 2],
               xticklabels=["-1", "1", "2"], yticks=[-1, 1], yticklabels=["-i", "i"] if k == 0 else ["", ""],
               origin=(ox, 0), zero="", over=0.2, halo=True)
        if k == 2:
            c.circle((ox, 0), 1.0, color="muted", width=style.CTRL, dash="dashed")
        for r in rs:
            c.point((ox + r.real, r.imag), r=2.0, color="accent")
        if k == 1:
            c.circle((ox + 2, 0), 0.16, color="accent", width=style.CTRL)
        c.label((ox + 0.6, -1.55), NAMES[k], pos="center", size="footnotesize")
    c.label((ROOTS[0][0].real, 0), r"\phi", pos="above", size="footnotesize")
    c.label((ROOTS[0][1].real, 0), r"\psi", pos="above", size="footnotesize")
