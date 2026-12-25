"""C8, Chapter 3, fig:varp-variation. A curve q, a variation q_s = q + s h with fixed ends, and its field h.

q(t) = 1 + 0.55 t - 0.09 t^2 + 0.25 sin(1.3 t) on [0, 4] and h(t) = 0.055 t (4 - t)(1.6 + sin 2t). The program
asserts h(0) = h(4) = 0 and h > 0 between the ends, and that the difference quotient of q_s in s is h.
"""

import math

from mhb.figlib import figure, style


def q(t):
    return 1 + 0.55 * t - 0.09 * t * t + 0.25 * math.sin(1.3 * t)


def h(t):
    return 0.055 * t * (4 - t) * (1.6 + math.sin(2 * t))


def qs(s, t):
    return q(t) + s * h(t)


assert h(0) == 0 and h(4) == 0 and all(h(k / 50) > 0 for k in range(1, 200))
assert all(abs((qs(1e-3, k / 9) - qs(-1e-3, k / 9)) / 2e-3 - h(k / 9)) < 1e-9 for k in range(36))

TS = [k / 50 for k in range(201)]
ALT = ("A thick curve goes from a point on the left to a higher point on the right. Thin curves with the same two ends "
       "run above and below it. Vertical arrows from the thick curve to the highest thin curve show the variation "
       "field, which shrinks to zero at the ends.")


@figure("c8-varp-variation", size=(4.8, 2.7), aspect="auto", alt=ALT)
def variation(c):
    c.axes(0, 4.3, 0, 2.8, xlabel="t", ylabel="", xticks=(0, 4), xticklabels=("a", "b"), yticks=(), over=0.15, zero="")
    for t in (0, 4):
        c.helper((t, 0), (t, q(t)))
    for s in (-1.0, -0.5, 0.5, 1.0):
        c.path([(t, qs(s, t)) for t in TS], color="muted", width=style.CONSTR)
    c.curve([(t, q(t)) for t in TS], width=1.8)
    for t in (0.6, 1.1, 1.6, 2.1, 2.6, 3.1, 3.6):
        c.arrow((t, q(t)), (t, qs(1.0, t)), color="ink", width=style.VECTOR)
    c.label((1.1, qs(1, 1.1)), "h(t)", pos="above left", size="footnotesize", gap=4)
    c.point((0, q(0)), "q(a)", pos="left", color="ink", size="footnotesize")
    c.point((4, q(4)), "q(b)", pos="right", color="ink", size="footnotesize")
    c.label((3.3, q(3.3)), "q", pos="below", gap=16, color="accent")
