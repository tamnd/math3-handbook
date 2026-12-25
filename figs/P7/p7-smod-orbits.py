"""P7, Chapter 1, fig:smod-orbits. Sets on which a statistic is constant: the number of heads, and the sum of squares.

Panel (a) has the four results of two tosses. Panel (b) has circles x_1^2 + x_2^2 = t. The program checks that the
normal density is constant on each drawn circle, and that the two results with one head have equal chances.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, tint

RESULTS = [(0, 0), (1, 0), (0, 1), (1, 1)]
for p in (0.2, 0.5, 0.9):
    w = {r: p ** sum(r) * (1 - p) ** (2 - sum(r)) for r in RESULTS}
    assert abs(w[(1, 0)] / (w[(1, 0)] + w[(0, 1)]) - 0.5) < 1e-12
RADII = [0.5, 1.0, 1.5, 2.0]
ANGLES = np.linspace(0, 2 * math.pi, 48, endpoint=False)
for r in RADII:
    for sigma in (0.5, 1.0, 2.0):
        x = r * np.stack([np.cos(ANGLES), np.sin(ANGLES)])
        dens = np.exp(-(x ** 2).sum(axis=0) / (2 * sigma ** 2)) / (2 * math.pi * sigma ** 2)
        assert np.ptp(dens) < 1e-12
DOTS = [(1.5 * math.cos(t), 1.5 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 24, endpoint=False)]

ALT = ("(a) The four points (0,0), (1,0), (0,1) and (1,1) in a square. Three slanted bands hold the points with no head, "
       "one head and two heads, and the middle band holds two points, each with the label one half. (b) Four circles about "
       "the origin. One circle is thick and holds 24 dots at equal distances.")


def band(s, half):
    """The four corners of a slanted band about the line x + y = s, near the unit square."""
    n, d = np.array([1, 1]) / math.sqrt(2), np.array([1, -1]) / math.sqrt(2)
    m, length = np.array([s / 2, s / 2]), (0.95 if s == 1 else 0.26)
    return [tuple(map(float, m + i * half * n + j * length * d)) for i, j in ((-1, -1), (-1, 1), (1, 1), (1, -1))]


@figure("p7-smod-orbits", size=(0.85 * FULL, 2.0), panels=2, share=False, alt=ALT)
def orbits(a, b):
    a.view(-0.5, 1.75, -0.5, 1.6)
    for s in (0, 1, 2):
        a.polygon(band(s, 0.17), fill=tint("accent", 0.8 if s == 1 else 0.92), color="accent" if s == 1 else "muted",
                  width=0.8)
    for r in RESULTS:
        a.point(r, color="ink", r=2.0)
    a.label((0, 0), "(0,0)", pos="below", size="footnotesize", gap=8)
    a.label((1, 1), "(1,1)", pos="above", size="footnotesize", gap=8)
    a.label((1, 0), "(1,0)", pos="right", size="footnotesize", gap=11)
    a.label((0, 1), "(0,1)", pos="left", size="footnotesize", gap=11)
    a.label((0.93, 0.07), "\\tfrac12", pos="above right", size="footnotesize", gap=5)
    a.label((0.07, 0.93), "\\tfrac12", pos="above right", size="footnotesize", gap=5)
    a.caption = "two tosses"
    w = 2.35
    b.view(-w, w, -w, w)
    b.arrow((-w, 0), (w, 0), color="muted", width=0.5)
    b.arrow((0, -w), (0, w), color="muted", width=0.5)
    for r in RADII:
        hot = r == 1.5
        b.circle((0, 0), r, color="accent" if hot else "muted", width=1.2 if hot else 0.7)
    b.scatter(DOTS, color="ink", r=1.3)
    b.label((w, 0), "x_1", pos="above left", size="footnotesize")
    b.label((0, w), "x_2", pos="below right", size="footnotesize")
    b.caption = "two normal values"
