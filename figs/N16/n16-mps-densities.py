"""N16, Chapter 1, fig:mps-densities. The invariant densities of the logistic, the Gauss and the golden map.

For each map the program computes 200000 points of one orbit and a histogram with 25 cells. It asserts that each
histogram is near the measures of the cells under the exact invariant law (error below 0.02 in the sum of the
absolute differences), and that the golden density has the mass 1.
"""

import math

from mhb.figlib import FULL, figure

PHI = (1 + math.sqrt(5)) / 2
A, B = (5 + 3 * math.sqrt(5)) / 10, (5 + math.sqrt(5)) / 10
assert abs(A / PHI + B * (1 - 1 / PHI) - 1) < 1e-12 and abs(A / PHI - B) < 1e-12
N, CELLS = 200000, 25

MAPS = (
    ("logistic", lambda x: 4 * x * (1 - x), lambda x: 1 / (math.pi * math.sqrt(x * (1 - x))),
     lambda x: 2 / math.pi * math.asin(math.sqrt(x)), 4.0),
    ("Gauss", lambda x: 1 / x % 1.0, lambda x: 1 / (math.log(2) * (1 + x)), lambda x: math.log2(1 + x), 2.0),
    ("golden", lambda x: PHI * x % 1.0, lambda x: A if x < 1 / PHI else B,
     lambda x: A * x if x < 1 / PHI else A / PHI + B * (x - 1 / PHI), 2.0),
)


def histogram(step):
    x, count = 0.1234, [0] * CELLS
    for _ in range(N):
        count[min(int(CELLS * x), CELLS - 1)] += 1
        x = step(x)
    return [CELLS * n / N for n in count]


HIST = []
for _, step, _, law, _ in MAPS:
    h = histogram(step)
    err = sum(abs(v / CELLS - (law((i + 1) / CELLS) - law(i / CELLS))) for i, v in enumerate(h))
    assert err < 0.02, err
    HIST.append(h)

ALT = ("Three histograms on the unit interval with a curve over each. The logistic curve is high at both ends, the "
       "Gauss curve falls slowly from 1.44 to 0.72, and the golden curve has two steps with the heights 1.17 and 0.72.")


@figure("n16-mps-densities", size=(FULL, 2.0), panels=3, share=False, aspect="auto", alt=ALT)
def densities(*cs):
    for c, (name, _, rho, _, top), h in zip(cs, MAPS, HIST):
        for i, v in enumerate(h):
            a, b = i / CELLS, (i + 1) / CELLS
            c.region([(a, 0), (b, 0), (b, v), (a, v)], color="light", k=0.35, edge="muted", width=0.3)
        c.axes(0, 1, 0, top, xlabel="x", ylabel="", xticks=[0.5, 1], xticklabels=["0.5", "1"],
               yticks=[1, 2] if top == 2.0 else [1, 2, 3, 4], over=0.0)
        if name == "golden":
            c.segment((0, A), (1 / PHI, A), color="accent", width=1.4)
            c.segment((1 / PHI, B), (1, B), color="accent", width=1.4)
        else:
            lo = 0.0065 if name == "logistic" else 0.0
            c.function(rho, lo, 1 - lo, n=300, color="accent", width=1.3)
        c.text((0.55, top), name + " map", pos="above", size="scriptsize")
