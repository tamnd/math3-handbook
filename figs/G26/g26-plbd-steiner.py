"""G26, Chapter 10, fig:plbd-steiner. Step 3 of the proof of prop:plbd-steiner-step for the half-disc.

H = {x in B : x_2 >= 0} and u = e_2. For z = (0, c), the polar L = (H - z)° is the set of y with h_H(y) - c y_2 <= 1,
where h_H(y) = |y| for y_2 >= 0 and |y_1| for y_2 < 0. So L is the triangle |y_1| <= 1 + c y_2 below the axis and the
part of the ellipse |y| <= 1 + c y_2 above it. The program finds c with equal areas above and below by bisection,
computes the sections L(1) and L(-1/2), their combination with the weights 1/3 and 2/3 at the height tau = 2/3, and
the section of the ellipse L' = {y_1^2 + y_2^2/4 <= 1}, the polar of St_u H = {x_1^2 + 4 x_2^2 <= 1}. It prints the
half-lengths for the caption and checks that the combination lies in L'(tau).
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def area_up(c):
    """Area of {y_2 >= 0, y_1^2 + y_2^2 <= (1 + c y_2)^2}, by the half-widths on a fine grid (Simpson)."""
    top = 1 / (1 - c)
    y = np.linspace(0, top, 20001)
    w = np.sqrt(np.maximum((1 + c * y) ** 2 - y ** 2, 0))
    h = y[1] - y[0]
    return 2 * h / 3 * (w[0] + 4 * w[1:-1:2].sum() + 2 * w[2:-1:2].sum() + w[-1])


def area_down(c):
    return 1 / c                      # the triangle with the half-width 1 at the axis and the apex at -1/c


lo, hi = 0.2, 0.6
assert area_up(lo) < area_down(lo) and area_up(hi) > area_down(hi)
for _ in range(60):
    mid = (lo + hi) / 2
    if area_up(mid) < area_down(mid):
        lo = mid
    else:
        hi = mid
C = (lo + hi) / 2
assert abs(C - 0.358245) < 2e-6, C

T1, T2 = 1.0, 0.5
LAM, MU = T2 / (T1 + T2), T1 / (T1 + T2)
TAU = 2 * T1 * T2 / (T1 + T2)
assert np.allclose([LAM, MU, TAU], [1 / 3, 2 / 3, 2 / 3])
W1 = math.sqrt((1 + C * T1) ** 2 - T1 ** 2)     # half-length of L(t1): sqrt(y1^2 + t1^2) <= 1 + c t1
W2 = 1 - C * T2                                 # half-length of L(-t2): |y1| <= 1 - c t2
WC = LAM * W1 + MU * W2                         # the sections are centred, so the combination has this half-length
WP = math.sqrt(1 - TAU ** 2 / 4)                # half-length of L'(tau)
assert WC <= WP
# the direct conditions of Step 3: p + t u in L iff p x_1 + t b(x) <= 1 on [-1, 1], b = sqrt(1 - x^2) - c, a = -c
x = np.linspace(-1, 1, 200001)
assert abs(np.max(W1 * x + T1 * (np.sqrt(1 - x * x) - C)) - 1) < 1e-9
assert abs(np.max(WC * np.abs(x) + TAU / 2 * np.sqrt(1 - x * x))) <= 1 + 1e-12
print(f"c = {C:.6f}  L(t1) {W1:.4f}  L(-t2) {W2:.4f}  combination {WC:.4f}  L'(tau) {WP:.4f}")


def boundary_L(n=400):
    top = 1 / (1 - C)
    # upper part: the ellipse y1^2 + (1 - c^2) y2^2 - 2 c y2 = 1 for y2 >= 0, parametrized by y2
    ys = top * np.sin(np.linspace(0, math.pi / 2, n))
    ws = np.sqrt(np.maximum((1 + C * ys) ** 2 - ys ** 2, 0))
    right = np.column_stack([ws, ys])
    left = np.column_stack([-ws[::-1], ys[::-1]])
    apex = np.array([[0.0, -1 / C]])
    return np.vstack([np.array([[1.0, 0.0]]), right, left, np.array([[-1.0, 0.0]]), apex])


BL = boundary_L()
t = np.linspace(0, 2 * math.pi, 241)
LP = np.column_stack([np.cos(t), 2 * np.sin(t)])

ALT = ("A convex region L shaped like a rounded cap above a long triangle that points down. A dashed ellipse with "
       "half-axes 1 across and 2 up, centred at the origin. Three horizontal segments in L: one at the height 1, one "
       "at the height minus one half, and a third at the height two thirds, which lies inside the dashed ellipse.")


@figure("g26-plbd-steiner", size=(FULL, 3.2), alt=ALT)
def steiner(c):
    c.view(-2.9, 2.9, -2.95, 2.15)
    c.region(BL, color="accent")
    c.polygon(BL, color="accent", width=1.0)
    c.path(LP, color="ink", dash="dashed", width=0.8)
    c.segment((-2.0, 0), (2.0, 0), color="muted", width=0.4)
    c.label((2.0, 0), "x_2 = 0", pos="right", size="footnotesize", gap=3)
    c.segment((-W1, T1), (W1, T1), width=1.4)
    c.segment((-W2, -T2), (W2, -T2), width=1.4)
    c.segment((-WC, TAU), (WC, TAU), width=1.4)
    c.point((-WP, TAU), hollow=True, r=1.5)
    c.point((WP, TAU), hollow=True, r=1.5)
    c.point((0, 0), r=1.1)
    c.label((1.1, T1), "L(t_1)", pos="right", size="footnotesize", gap=0)
    c.label((1.15, TAU), r"\tfrac13 L(t_1) + \tfrac23 L(-t_2)", pos="right", size="footnotesize", gap=0)
    c.label((1.1, -T2), "L(-t_2)", pos="right", size="footnotesize", gap=0)
    c.label((-0.35, -1.35), "L", pos="center")
    c.label((-0.62, 1.78), "L'", pos="left", gap=2)
    c.arrow((-2.3, -2.6), (-2.3, -1.9), width=0.6, label="u", pos="right")
