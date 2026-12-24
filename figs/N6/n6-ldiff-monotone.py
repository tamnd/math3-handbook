"""N6, Chapter 10, fig:ldiff-monotone. An increasing function whose derivative has a smaller integral.

F(x) = x/2 + sum of 2^-n over the n >= 2 with 1/n <= x, on [0, 1], is the function of ex:bv-jumps. The sum is cut
at n = 60, which changes F by less than 2^-59. Left: F, drawn piece by piece between its jumps, and x/2. Right: the
difference quotient (F(x + h) - F(x)) / h for h = 0.01 on [0, 0.99], cut off at 6. It is constant between
the points 1/n - h and 1/n, so it is drawn exactly as steps.

The program checks F(0) = 0, F(1) = 1, that the quotient is 1/2 at points with no jump in (x, x + h], and that it
is 1/2 + 2^-n / h at points with one jump 1/n there.
"""

from mhb.figlib import FULL, figure

NMAX = 60
H = 0.01
TOP = 6
JUMPS = [(1 / n, 2.0 ** -n) for n in range(2, NMAX + 1)]


def F(x):
    return x / 2 + sum(j for t, j in JUMPS if t <= x)


def Q(x):
    return (F(x + H) - F(x)) / H


assert F(0) == 0 and abs(F(1) - 1) < 2.0 ** -58
assert abs(Q(0.6) - 0.5) < 1e-9 and abs(Q(0.7) - 0.5) < 1e-9
assert abs(Q(0.495) - (0.5 + 0.25 / H)) < 1e-9 and abs(Q(0.33) - (0.5 + 0.125 / H)) < 1e-9

ALT = ("Two panels. Left: an increasing function on [0, 1] that climbs along the line of slope one half and jumps up "
       "at the points 1/2, 1/3, 1/4 and so on, by smaller amounts towards 0, from 0 to 1; the line x/2 runs below "
       "it. Right: its difference quotients with step 0.01, which are one half except on short intervals to the left "
       "of the jump points, where they are larger; at 1/2, 1/3 and 1/4 they shoot up off the top of the graph.")


@figure("n6-ldiff-monotone", size=(FULL, 1.9), panels=2, share=False, aspect="auto", alt=ALT)
def monotone(a, b):
    a.axes(0, 1.05, 0, 1.05, xlabel="x", ylabel="", xticks=[0.5, 1], yticks=[0.5, 1], over=0.08)
    cuts = [0.0] + sorted(t for t, _ in JUMPS if t > 0.02) + [1.0]
    a.path([(x / 100, F(x / 100)) for x in range(3)], color="ink", width=1.0)
    for lo, hi in zip(cuts[1:], cuts[2:]):
        a.segment((lo, F(lo)), (hi, F(lo) + (hi - lo) / 2), color="ink", width=1.0)
    a.point((1, F(1)), color="ink")
    a.path([(0, 0), (1, 0.5)], color="accent", width=1.0)
    a.caption = r"$F$ and $\frac{x}{2}$"
    b.axes(0, 1.05, 0, 6, xlabel="x", ylabel="", xticks=[0.5, 1], yticks=[0.5, 5], over=0.4)
    edges = sorted({0.0, 0.99} | {e for t, _ in JUMPS for e in (t - H, t) if 0 < e < 0.99})
    steps = []
    for lo, hi in zip(edges, edges[1:]):
        q = min(Q((lo + hi) / 2), TOP)
        steps += [(lo, q), (hi, q)]
    b.path(steps, color="accent", width=0.9)
    b.caption = r"$(F(x + h) - F(x)) / h$"
