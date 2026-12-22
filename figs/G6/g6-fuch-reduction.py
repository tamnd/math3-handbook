"""G6, Chapter 10, fig:fuch-reduction. The reduction of z = 0.3 + 0.1i to the modular domain.

S(z) = -1/z = -3 + i, and T^3 moves this point to i. The program checks both steps. The thin lines bound F and its images under
T^-1, ..., T^-4 and T, cut at the height 1.9.
"""

from mhb.figlib import FULL, figure

from fuchkit import ONE, S, T, act, image, power, xy

Z = 0.3 + 0.1j
W = act(S, Z)
assert abs(W - (-3 + 1j)) < 1e-12 and abs(act(power(T, 3), W) - 1j) < 1e-12


def bend(p, q, m, s, e, n=60):
    """The part s <= t <= e of the curve of degree 2 from p to q with the control point m."""
    f = lambda t: (1 - t) ** 2 * p + 2 * t * (1 - t) * m + t * t * q
    return xy([f(s + (e - s) * k / n) for k in range(n + 1)])


ALT = ("The upper half-plane with the strips of F and its translates. F is shaded. A solid arrow goes from the point z = 0.3 + 0.1i "
       "near the real line to the point -3 + i on the left. A dashed arrow goes from there to the point i at the bottom of F.")


@figure("g6-fuch-reduction", size=(FULL * 0.9, 2.2), alt=ALT)
def plot(c):
    c.view(-3.75, 1.05, -0.22, 1.95)
    c.region(xy(image(ONE, 1.95, 16)), color="accent", k=0.72)
    for k in range(-4, 2):
        c.path(xy(image(power(T, k), 1.95, 16)), color="muted", width=0.45)
    c.path(xy(image(ONE, 1.95, 16)), color="accent", width=0.9)
    c.segment((-3.75, 0), (1.05, 0), color="ink", width=1.0)
    for x in range(-3, 2):
        c.tick((x, 0), (0, 1))
        c.label((x, 0), str(x), pos="below", size="footnotesize", gap=4)
    c.path(bend(Z, W, -1.4 + 0.05j, 0.03, 0.965), color="accent", width=1.2, arrow="->")
    c.path(bend(W, 1j, -1.5 + 2.05j, 0.03, 0.965), color="ink", width=1.2, dash="dashed", arrow="->")
    c.point((Z.real, Z.imag), "z", pos="right", size="footnotesize")
    c.point((-3, 1), "-3 + i", pos=125, size="footnotesize", gap=4)
    c.point((0, 1), "i", pos=30, size="footnotesize", gap=4)
    c.label((-1.55, 0.38), "S", pos="above", color="accent", gap=4)
    c.label((-2, 1.27), "T^3", pos="center", color="ink")
    c.label((0.18, 1.62), "F", pos="center")
