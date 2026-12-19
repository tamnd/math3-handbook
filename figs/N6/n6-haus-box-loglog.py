"""N6, Chapter 13, fig:haus-box-loglog. Box counts of three self-similar sets on logarithmic axes.

For the Cantor set (two maps of ratio 1/3), the Sierpinski triangle (three maps of ratio 1/2) and the Koch curve
(four maps of ratio 1/3), the program plays the chaos game of alg:haus-box-count: 200000 points after 100 first
steps from the origin, each map chosen with equal probability by Python's generator with seed 1. For delta = 3^(-k)
(Cantor, k = 1, ..., 7; Koch, k = 1, ..., 6) and delta = 2^(-k) (Sierpinski, k = 1, ..., 8) it counts the grid
squares of side delta that hold a point, and plots log N against log(1/delta), in natural logarithms. The lines are
the least-squares fits over the same ranges of k as the Go tests (Cantor k >= 2, Sierpinski k >= 3, Koch k >= 2).
Their slopes are 0.631, 1.604 and 1.293; the similarity dimensions are 0.6309, 1.5850 and 1.2619.

The program checks that each slope lies within 0.05 of the similarity dimension.
"""

import cmath
import math
import random

from mhb.figlib import FULL, figure

R3 = math.sqrt(3)
W = cmath.exp(1j * math.pi / 3)
SETS = [
    ("Cantor", [lambda z: z / 3, lambda z: z / 3 + 2 / 3], 3, range(1, 8), 2, math.log(2) / math.log(3)),
    ("Sierpi\\'nski", [lambda z: z / 2, lambda z: z / 2 + 0.5, lambda z: z / 2 + 0.25 + 1j * R3 / 4], 2, range(1, 9), 3,
     math.log(3) / math.log(2)),
    ("Koch", [lambda z: z / 3, lambda z: W * z / 3 + 1 / 3, lambda z: W.conjugate() * z / 3 + 0.5 + 1j * R3 / 6,
              lambda z: z / 3 + 2 / 3], 3, range(1, 7), 2, math.log(4) / math.log(3)),
]


def chaos(maps, n=200000, skip=100, seed=1):
    rng = random.Random(seed)
    z, out = 0j, []
    for k in range(n + skip):
        z = maps[rng.randrange(len(maps))](z)
        if k >= skip:
            out.append(z)
    return out


def slope(xs, ys):
    n = len(xs)
    sx, sy = sum(xs), sum(ys)
    return (n * sum(x * y for x, y in zip(xs, ys)) - sx * sy) / (n * sum(x * x for x in xs) - sx * sx)


DATA = []
for name, maps, base, ks, k0, dim in SETS:
    pts = chaos(maps)
    xs, ys = [], []
    for k in ks:
        delta = float(base) ** -k
        boxes = {(math.floor(z.real / delta), math.floor(z.imag / delta)) for z in pts}
        xs.append(math.log(1 / delta))
        ys.append(math.log(len(boxes)))
    fit = [(x, y) for k, x, y in zip(ks, xs, ys) if k >= k0]
    m = slope([p[0] for p in fit], [p[1] for p in fit])
    c = sum(p[1] for p in fit) / len(fit) - m * sum(p[0] for p in fit) / len(fit)
    assert abs(m - dim) < 0.05, (name, m)
    DATA.append((name, xs, ys, m, c, fit[0][0], xs[-1]))

ALT = ("On axes of log N against log of 1 over delta, three rows of dots in three colours, each close to a "
       "straight fitted line. The line for the Sierpinski triangle is steepest, then the Koch curve, then the "
       "Cantor set; a label at the right end of each line gives the set and the fitted slope.")


@figure("n6-haus-box-loglog", size=(FULL, 2.3), aspect="auto", alt=ALT)
def box_loglog(c):
    c.axes(0, 8, 0, 10.8, xlabel=r"\log(1/\delta)", ylabel=r"\log N_\delta", xticks=[2, 4, 6, 8], yticks=[2, 4, 6, 8, 10],
           over=0.3)
    for i, (name, xs, ys, m, b, x0, x1) in enumerate(DATA):
        col = f"series{i + 1}"
        c.segment((x0 - 0.3, m * (x0 - 0.3) + b), (x1 + 0.3, m * (x1 + 0.3) + b), color=col, width=0.6)
        for x, y in zip(xs, ys):
            c.point((x, y), color=col, r=1.4)
        c.label((x1 + 0.3, m * (x1 + 0.3) + b), rf"\text{{{name}: }}{m:.2f}", pos="right", size="footnotesize")
    c.view(-0.3, 10.5, -0.6, 11.5)
