"""G3, Chapter 11, fig:msf-relaxation.

The relaxation of alg:msf-relax for Scherk's surface h = log(cos y / cos x) on the square [-1.2, 1.2]^2, with n = 8,
16 and 32 squares on a side: the largest error against h on the grid and the largest change in a sweep, both on a
logarithmic scale, against the number of sweeps.

The method: the boundary values come from h and the first guess inside is 0. The program runs the sweeps of
relax_minimal in g3kit, which visits the points in the order of Relax in examples/G3/minimal, until the largest
change is below 1e-10. It checks the numbers of sweeps 218, 647 and 1968 and the final errors 3.950e-3, 1.196e-3 and
3.033e-4 that the Go program prints, and that the error falls by a factor near 4 when n doubles.
"""

import math

from msfkit import relax_minimal
from mhb.figlib import FULL, figure

R = 1.2


def scherk(x, y):
    return math.log(math.cos(y) / math.cos(x))


def run(n):
    d = 2 * R / n
    exact = [[scherk(-R + i * d, -R + j * d) for j in range(n + 1)] for i in range(n + 1)]
    h = [[exact[i][j] if i in (0, n) or j in (0, n) else 0.0 for j in range(n + 1)] for i in range(n + 1)]
    errors = []
    log = lambda g: errors.append(max(abs(g[i][j] - exact[i][j]) for i in range(n + 1) for j in range(n + 1)))
    changes = relax_minimal(h, d, 40000, tol=1e-10, log=log)
    return errors, changes


RUNS = {n: run(n) for n in (8, 16, 32)}
for n, sweeps, err in ((8, 218, 3.950e-3), (16, 647, 1.196e-3), (32, 1968, 3.033e-4)):
    errors, changes = RUNS[n]
    assert len(changes) == sweeps and abs(errors[-1] / err - 1) < 2e-3
assert 3.5 < RUNS[16][0][-1] / RUNS[32][0][-1] < 4.5
XMAX, YMIN = 2000, -11
COLORS = {8: "series1", 16: "series2", 32: "series3"}
ALT = ("A graph with a logarithmic vertical scale from 1 down to 10 to the minus 11, against the number of sweeps up "
       "to 2000, for three grids. Each solid error curve falls and then stays flat at a level that is lower for "
       "finer grids, near 4 times 10 to the minus 3, 10 to the minus 3 and 3 times 10 to the minus 4. Each dashed "
       "change curve keeps falling to 10 to the minus 10, first steeply and after a bend more slowly, and all this "
       "takes more sweeps for finer grids.")


@figure("g3-msf-relaxation", size=(FULL * 0.8, 2.4), alt=ALT)
def relaxation(a):
    a.aspect = "auto"
    y = lambda t: max(YMIN, math.log10(t)) - YMIN
    a.axes(0, XMAX, 0, -YMIN + 0.5, xlabel=r"\text{sweeps}", ylabel=r"\text{error, change}",
           xticks=[500, 1000, 1500, 2000], yticks=[1, 3, 5, 7, 9, 11],
           yticklabels=["10^{-10}", "10^{-8}", "10^{-6}", "10^{-4}", "10^{-2}", "1"])
    for n, (errors, changes) in RUNS.items():
        col = COLORS[n]
        a.path([(k + 1, y(e)) for k, e in enumerate(errors)], color=col, width=1.1)
        a.path([(k + 1, y(c)) for k, c in enumerate(changes)], color=col, width=0.8, dash="dashed")
        a.label((len(errors), y(errors[-1])), "n = %d" % n, pos="above right" if n == 8 else "above left",
                size="footnotesize")
