"""N15, Chapter 6, fig:lvpb-torus. The two zeros of w - z - 1 on the torus, and the winding number on circles.

The program counts the winding number from the change of the argument.
"""

import numpy as np

from mhb.figlib import WIDE, figure

T = np.linspace(0, 2 * np.pi, 721)


def curve(theta):
    return np.exp(1j * T) - np.exp(1j * theta) - 1


def winding(theta):
    h = curve(theta)
    return round(np.sum(np.angle(h[1:] / h[:-1])) / (2 * np.pi))


J = 2 * np.pi / 3
assert [winding(s * J) for s in (0.2, 0.9, 1.1, 1.5, 1.9, 2.1, 2.8)] == [0, 0, 1, 1, 1, 0, 0]
ZEROS = ((J, np.pi / 3), (2 * J, 5 * np.pi / 3))
for s, t in ZEROS:
    assert np.isclose(np.exp(1j * t), np.exp(1j * s) + 1)

ALT = ("Two pictures. Left: a square with the axes theta and t from 0 to 2 pi. Two dashed vertical lines at 2 pi/3 and "
       "4 pi/3 cut it into three strips. The middle strip is shaded and has n = 1, the other two have n = 0. There is "
       "one marked point on each dashed line, low on the first and high on the second. Right: two circles of the same "
       "size and the point 0. One circle passes the point 0 at a distance, and the other one goes around it.")


@figure("n15-lvpb-torus", size=(WIDE * 1.1, 2.5), panels=2, share=False, alt=ALT)
def torus(a, b):
    f = 3 / (2 * np.pi)
    a.view(-0.75, 3.55, -0.65, 3.45)
    a.region([(1, 0), (2, 0), (2, 3), (1, 3)], k=0.8)
    a.path([(0, 0), (3, 0), (3, 3), (0, 3)], color="ink", width=0.8, closed=True)
    for u in (1, 2):
        a.path([(u, 0), (u, 3)], color="accent", width=0.9, dash="dashed")
    for y in (0, 3):
        a.path([(1.4, y), (1.6, y)], color="ink", width=0.8, arrow="->")
    for u in (0, 3):
        a.path([(u, 1.4), (u, 1.6)], color="ink", width=0.8, arrow="->")
    for u, s in ((0, "0"), (1, r"\frac{2\pi}3"), (2, r"\frac{4\pi}3"), (3, r"2\pi")):
        a.label((u, 0), s, pos="below", size="footnotesize", gap=4)
    for y, s in ((0.5, r"\frac{\pi}3"), (2.5, r"\frac{5\pi}3"), (3, r"2\pi")):
        a.label((0, y), s, pos="left", size="footnotesize", gap=3)
    a.label((3.0, -0.0), r"\theta", pos="right", size="footnotesize", gap=5)
    a.label((0, 3), "t", pos="above", size="footnotesize", gap=4)
    for (s, t), pos in zip(ZEROS, ("left", "right")):
        a.point((f * s, f * t), r=2.4)
    for u, s in ((0.5, "0"), (1.5, "1"), (2.5, "0")):
        a.label((u, 1.95), f"n = {s}", pos="center", size="footnotesize")
    b.view(-2.45, 1.35, -2.35, 1.05)
    b.path([(-2.35, 0), (1.2, 0)], color="muted", width=0.5, arrow="->")
    b.path([(0, -2.2), (0, 0.95)], color="muted", width=0.5, arrow="->")
    for th, col, dash in ((np.pi / 2, "ink", "dashed"), (5 * np.pi / 6, "accent", "solid")):
        h = curve(th)
        m = -np.exp(1j * th) - 1
        b.circle((m.real, m.imag), 1, color=col, width=1.2, dash=dash)
        w = np.radians(210 if dash == "dashed" else 20)
        p = m + np.exp(1j * w)
        d = 1j * np.exp(1j * w)
        b.path([(p.real - 0.04 * d.real, p.imag - 0.04 * d.imag), (p.real + 0.04 * d.real, p.imag + 0.04 * d.imag)],
               color=col, width=1.2, arrow="->")
        assert np.allclose(abs(h - m), 1)
    b.point((0, 0), r=2.2)
    b.label((0, 0), "0", pos="above right", size="footnotesize")
    b.label((-1.75, -1.72), r"\theta = \frac{\pi}2", pos="below", size="footnotesize", gap=3)
    b.label((0.62, -1.18), r"\theta = \frac{5\pi}6", pos="below right", size="footnotesize", color="accent", gap=2)
    a.caption, b.caption = "the torus", "two of the curves"
