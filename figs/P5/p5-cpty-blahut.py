"""P5, Chapter 7, fig:cpty-blahut. The two bounds for the capacity in the first steps of the Blahut-Arimoto algorithm.

The algorithm starts with the uniform input law. In step t the lower bound is log Z_t, and the upper bound is the
largest divergence of a row from the output law. The program checks the table of the chapter and that both bounds are
on the correct side of the capacity.
"""

import numpy as np

from mhb.figlib import FULL, figure

ZEE = np.array([[1.0, 0.0], [0.5, 0.5]])
THREE = np.array([[0.7, 0.2, 0.1], [0.1, 0.8, 0.1], [0.3, 0.3, 0.4]])
STEPS = 12


def run(w, steps):
    p = np.full(len(w), 1 / len(w))
    low, high = [], []
    for _ in range(steps + 1):
        q = p @ w
        d = np.where(w > 0, w * np.log2(np.where(w > 0, w, 1) / q), 0).sum(axis=1)
        z = p * np.exp2(d)
        low.append(float(np.log2(z.sum())))
        high.append(float(d.max()))
        p = z / z.sum()
    return low, high


ONE, TWO = run(ZEE, STEPS), run(THREE, STEPS)
C1, C2 = float(np.log2(1.25)), run(THREE, 4000)[0][-1]
assert np.isclose(C2, 0.3288443, atol=1e-6)
assert np.allclose([ONE[0][0], ONE[0][1], ONE[0][5], ONE[0][10]], [0.315006, 0.319074, 0.321857, 0.321927], atol=1e-6)
assert np.allclose([ONE[1][0], ONE[1][1], ONE[1][5], ONE[1][10]], [0.415037, 0.380917, 0.331040, 0.322798], atol=1e-6)
for (low, high), cap in ((ONE, C1), (TWO, C2)):
    assert all(a <= cap <= b for a, b in zip(low, high)) and np.all(np.diff(low) > 0)

ALT = ("Two panels with the steps 0 to 12 on the horizontal axis and a line at the capacity. Left: the upper bound "
       "falls from 0.415 to the line, and the lower bound rises from 0.315 to the line in a few steps. Right: the "
       "upper bound falls slowly from UP0 to UP1 at step 12, still above the line at 0.329, and the lower bound "
       "rises from LOW0 to LOW1.")
for name, value in (("UP0", TWO[1][0]), ("UP1", TWO[1][12]), ("LOW0", TWO[0][0]), ("LOW1", TWO[0][12])):
    ALT = ALT.replace(name, f"{value:.3f}")


@figure("p5-cpty-blahut", size=(FULL, 2.4), panels=2, aspect="auto", alt=ALT)
def blahut(a, b):
    for c, (low, high), cap in ((a, ONE, C1), (b, TWO, C2)):
        c.axes(0, STEPS + 0.8, 0.2, 0.55, xlabel="t", ylabel="", xticks=[0, 4, 8, 12], yticks=[0.2, 0.3, 0.4, 0.5],
               origin=(0, 0.2), over=0.03, zero="")
        c.segment((0, cap), (STEPS, cap), color="muted", width=0.7)
        c.polyline(list(enumerate(high)), color="accent", width=1.0)
        c.polyline(list(enumerate(low)), color="ink", width=0.8, dash="dashed")
        for t in range(STEPS + 1):
            c.point((t, high[t]), color="accent", r=1.6)
            c.point((t, low[t]), color="ink", hollow=True, r=1.6)
        c.label((2.6, high[2]), "\\max_x D(W_x \\,\\Vert\\, q_t)", pos="above right", size="footnotesize",
                color="accent", gap=4)
        c.label((3, low[3]), "\\log Z_t", pos="below right", size="footnotesize", gap=6)
    a.caption = "Z-channel"
    b.caption = "three inputs"
