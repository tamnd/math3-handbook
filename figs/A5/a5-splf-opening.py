"""A5, Chapter 2, fig:splf-opening. The three roots of x^3 - 2 and the fields they generate.

Left: the roots theta, omega theta, omega^2 theta in the complex plane. Right: the three fields Q(theta),
Q(omega theta), Q(omega^2 theta), each of degree 3 over Q, under the splitting field Q(theta, omega) of degree 6. The
program checks that each point is a root and that only theta is real.
"""

import cmath
import math

from mhb.figlib import figure

T = 2 ** (1 / 3)
W = cmath.exp(2j * math.pi / 3)
ROOTS = [T, W * T, W * W * T]
assert all(abs(z ** 3 - 2) < 1e-12 for z in ROOTS)
assert [abs(z.imag) < 1e-12 for z in ROOTS] == [True, False, False]
assert 3 * 2 == 6
NAMES = [r"\theta", r"\omega\theta", r"\omega^2\theta"]

ALT = ("Two panels. Left: the complex plane with three dots on a circle of radius the cube root of 2, forming an "
       "equilateral triangle: theta on the positive real axis, omega theta upper left, omega squared theta lower left. "
       "Right: Q at the bottom, the three fields Q of theta, Q of omega theta and Q of omega squared theta above it, "
       "each joined to Q by a line marked 3, and Q of theta and omega at the top, joined to each by a line marked 2.")

NODES = {"Q": (0, 0), "a": (-1.9, 1.5), "b": (0, 1.5), "c": (1.9, 1.5), "T": (0, 3.0)}
TEXT = {"Q": r"\mathbb{Q}", "a": r"\mathbb{Q}(\theta)", "b": r"\mathbb{Q}(\omega\theta)",
        "c": r"\mathbb{Q}(\omega^2\theta)", "T": r"\mathbb{Q}(\theta, \omega)"}
HALF = {"Q": 0.32, "a": 0.55, "b": 0.62, "c": 0.68, "T": 0.75}
H = 0.27


@figure("a5-splf-opening", size=(5.3, 2.5), panels=2, ratios=(1.0, 1.45), share=False, alt=ALT)
def opening(left, right):
    left.axes(-1.6, 1.6, -1.45, 1.45, xlabel=r"\operatorname{Re}", ylabel=r"\operatorname{Im}", xticks=(),
              yticks=(), zero="")
    left.circle((0, 0), T, color="muted", width=0.5, dash="dashed")
    pts = [(z.real, z.imag) for z in ROOTS]
    left.polygon(pts, color="accent", width=0.6, fill=None)
    for p, nm, pos in zip(pts, NAMES, ("below right", "above left", "below left")):
        left.point(p, nm, pos=pos, color="accent", r=2.4, lcolor="ink")

    for m, deg in (("a", "3"), ("b", "3"), ("c", "3")):
        for lo, hi, d in (("Q", m, "3"), (m, "T", "2")):
            (x0, y0), (x1, y1) = NODES[lo], NODES[hi]
            right.segment((x0, y0 + H), (x1, y1 - H), color="ink", width=0.6)
            side = "right" if x0 + x1 > 0 else "left"
            right.label(((x0 + x1) / 2, (y0 + y1) / 2), d, pos=(side if x0 == x1 else ("above " if (side == "left") == ((y1 - y0) * (x1 - x0) > 0) else "below ") + side), size="footnotesize", color="accent")
    for k, (x, y) in NODES.items():
        w = HALF[k]
        right.rounded_rect(x - w, y - H, x + w, y + H, 0.1, color="ink", width=0.6, fill="white")
        right.label((x, y), TEXT[k], pos="center")
