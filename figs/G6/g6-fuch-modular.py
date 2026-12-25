"""G6, Chapter 10, fig:fuch-modular. The modular domain F and its images under short words.

F is given by |Re z| <= 1/2 and |z| >= 1. The program draws M(F) for the words of length at most 6 in S, T, T^-1, in the window
|x| <= 1.62, 0 <= y <= 2.3. It checks that i, rho and rho + 1 are on the boundary of F and are fixed by S, ST and TS.
"""

import math

from mhb.figlib import FULL, figure

from fuchkit import ONE, RHO, S, T, act, image, inv, mul, xy

assert abs(act(S, 1j) - 1j) < 1e-12 and abs(act(mul(S, T), RHO) - RHO) < 1e-12
assert abs(act(mul(T, S), RHO + 1) - (RHO + 1)) < 1e-12
norm = lambda m: max(m, tuple(-x for x in m))
WORDS, last = {ONE}, {ONE}
for _ in range(6):
    last = {norm(mul(m, g)) for m in last for g in (S, T, inv(T))} - WORDS
    WORDS |= last
SHOWN = []
for m in sorted(WORDS):
    pts = image(m, 80 if m[2] else 2.6, 40)
    xs, ys = [z.real for z in pts], [z.imag for z in pts]
    if min(xs) < 1.62 and max(xs) > -1.62 and max(max(xs) - min(xs), max(ys) - min(ys)) > 0.05:
        SHOWN.append(pts)

ALT = ("The upper half-plane over the real line with ticks at -1, 0 and 1. The shaded region F lies between two vertical lines "
       "and above the unit circle. Its neighbours T(F) and its inverse are strips beside it, and below lie triangles S(F), "
       "ST(F) and others, bounded by half circles, smaller and smaller towards the line.")


@figure("g6-fuch-modular", size=(FULL * 0.95, 3.1), alt=ALT)
def plot(c):
    c.view(-1.62, 1.62, -0.2, 2.3)
    f = image(ONE, 2.6, 40)
    c.region(xy(f), color="accent", k=0.72)
    for pts in SHOWN:
        c.path(xy(pts), color="ink", width=0.45)
    c.path(xy(f), color="accent", width=1.6)
    c.segment((-1.62, 0), (1.62, 0), color="ink", width=1.0)
    for x in (-1, 0, 1):
        c.tick((x, 0), (0, 1))
        c.label((x, 0), str(x), pos="below", size="footnotesize", gap=4)
    c.label((0, 1.5), "F", pos="center")
    c.label((1, 1.5), "T(F)", pos="center", size="footnotesize")
    c.label((-1, 1.5), "T^{-1}(F)", pos="center", size="footnotesize")
    c.label((0, 0.76), "S(F)", pos="center", size="footnotesize")
    c.point((0, 2), "2i", pos="right", size="footnotesize")
    c.point((0, 1), "i", pos="above", size="footnotesize")
    c.point((RHO.real, RHO.imag))
    c.label((-0.43, 1.0), r"\rho", pos="center", size="footnotesize")
    c.point((RHO.real + 1, RHO.imag))
    c.label((0.375, 1.035), r"\rho + 1", pos="center", size="footnotesize")
