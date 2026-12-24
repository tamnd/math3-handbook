"""G17, Chapter 8, fig:kazh-gaps.

The spectral gap of the Cayley graphs of SL(3, Z/p) with the six elementary matrices and their inverses, and of the
cycles with the same number of vertices, in logarithmic scale. The gaps for p = 3, 5, 7 are the output of the program
examples/G17/property_t (function Gap); this program computes the one for p = 2 again as an eigenvalue. The dashed line
is 0.5405/12, the bound of the computer proof for the operator 1 - A.
"""

import itertools
import math

import numpy as np

from mhb.figlib import WIDE, figure

GAP = {2: 0.264297740, 3: 0.225708117, 5: 0.147291620, 7: 0.122727010}
ORDER = {p: p**3 * (p**3 - 1) * (p**2 - 1) for p in GAP}
assert list(ORDER.values()) == [168, 5616, 372000, 5630688]


def gap_two():
    gens = []
    for i, j in itertools.permutations(range(3), 2):
        m = np.eye(3, dtype=int)
        m[i, j] = 1
        gens.append(m)
    place, todo = {np.eye(3, dtype=int).tobytes(): 0}, [np.eye(3, dtype=int)]
    edges = []
    for m in todo:
        for g in gens:
            n = m @ g % 2
            if n.tobytes() not in place:
                place[n.tobytes()] = len(todo)
                todo.append(n)
            edges.append((place[m.tobytes()], place[n.tobytes()]))
    a = np.zeros((len(todo), len(todo)))
    for i, j in edges:
        a[i, j] += 1 / 6
    assert len(todo) == 168 and np.allclose(a, a.T)
    return np.sort(1 - np.linalg.eigvalsh(a))[1]


assert abs(gap_two() - GAP[2]) < 1e-6


def cycle(n):
    return 2 * math.sin(math.pi / n) ** 2                # 1 - cos(2 pi/n)


for p, value in ((2, 7.0e-4), (3, 6.3e-7), (5, 1.4e-10), (7, 6.2e-13)):
    assert abs(cycle(ORDER[p]) / value - 1) < 0.02
LINE = math.log10(0.5405 / 12)
assert abs(10**LINE - 0.0450) < 5e-5 and all(math.log10(g) > LINE for g in GAP.values())
X0, X1, Y0 = 2, 7, -13
SLOPE = (math.log10(cycle(1e7)) - math.log10(cycle(1e2))) / 5
assert abs(SLOPE + 2) < 1e-3
ALT = ("A diagram with the number of the vertices from 10 squared to 10 to the power 7 and the gap from 10 to the minus "
       "13 to 1. Four filled dots for p = 2, 3, 5 and 7 lie near the top, a little above a dashed horizontal line. "
       "Four circles for the cycles lie on a straight line that falls from the upper left to the lower right corner.")


@figure("g17-kazh-gaps", size=(WIDE, 2.7), aspect="free", alt=ALT)
def gaps(c):
    c.view(1.35, 7.6, -14.4, 1.7)
    xs, ys = range(X0, X1 + 1), range(-12, 1, 3)
    c.axes(X0, X1, Y0, 0, xlabel="", ylabel=r"\lambda_1", xticks=list(xs), yticks=list(ys), over=0.3,
           xticklabels=[f"$10^{{{k}}}$" for k in xs],
           yticklabels=["$1$" if k == 0 else f"$10^{{{k}}}$" for k in ys], origin=(X0, Y0), grid=True)
    c.path([(X0, LINE), (X1, LINE)], color="accent", width=0.9, dash="dashed")
    c.path([(x, math.log10(cycle(10.0**x))) for x in (X0, X1)], color="muted", width=0.8)
    for p, n in ORDER.items():
        x = math.log10(n)
        c.point((x, math.log10(cycle(n))), hollow=True, r=2.4)
        c.point((x, math.log10(GAP[p])), color="accent", r=2.4)
        c.label((x, max(math.log10(GAP[p]), -0.72)), f"p = {p}", pos="right" if p == 2 else "left", color="accent",
                size="footnotesize", gap=5)
    c.text((4.2, math.log10(cycle(10**4.2))), "cycles", pos="above right", size="footnotesize", gap=4)
