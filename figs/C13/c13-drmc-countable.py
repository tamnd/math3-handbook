"""C13, Chapter 8, fig:drmc-countable. Step 3 of the proof of prop:drmc-countable-geometric for the reflected walk
with p = 0.3: the level set {V <= R} = {0, ..., 4} for R = 6.7913, F = {0}, k = m = 30 and y_0 = 0. One path of the
walk from x = 4, with numpy's generator and the first seed from 80 upward for which the path hits 0 by the time 30 and
is at 0 at the time 30. Checked: z = sqrt(q/p), lambda = 2 sqrt(pq), b = q + pz - lambda and R = 2b/(1 - lambda) + 1
agree with Section 8.4 to four places; the level set is {0, ..., 4}; k = 30 is the least k with R lambda^k <= 1/2;
the path has these properties."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure, style  # noqa: E402

import math  # noqa: E402

import numpy as np  # noqa: E402

P, Q = 0.3, 0.7
Z = math.sqrt(Q / P)
LAM = 2 * math.sqrt(P * Q)
B = Q + P * Z - LAM
R = 2 * B / (1 - LAM) + 1
K = next(k for k in range(1, 200) if R * LAM ** k <= 0.5)
LEVEL = [x for x in range(20) if Z ** x <= R]
assert abs(Z - 1.5275) < 5e-5 and abs(LAM - 0.9165) < 5e-5 and abs(B - 0.2417) < 5e-5 and abs(R - 6.7913) < 5e-5
assert LEVEL == [0, 1, 2, 3, 4] and K == 30


def path(seed, x0=4):
    rng = np.random.default_rng(seed)
    xs = [x0]
    for _ in range(K):
        x = xs[-1]
        xs.append(x + 1 if rng.random() < P else max(x - 1, 0))
    return xs


SEED = next(s for s in range(80, 10000) if 0 in path(s) and path(s)[K] == 0)
XS = path(SEED)
J = XS.index(0)
TOP = max(XS) + 1
assert J <= K and XS[K] == 0 and XS[0] == 4

ALT = (f"The state, from 0 to {TOP}, against the time from 0 to 30. A shaded band covers the states 0 to 4. A "
       f"zigzag path starts at state 4 at time 0, moves up and down by one, first reaches state 0 at time {J}, and "
       f"ends at state 0 at time 30. The first visit to 0 and the end point are marked, and a dashed vertical line "
       f"marks the time k = m = 30.")


@figure("c13-drmc-countable", size=(FULL, 2.2), aspect="auto", alt=ALT)
def draw(cv):
    sy = 3.0
    cv.region([(0, -0.15 * sy), (K, -0.15 * sy), (K, 4.15 * sy), (0, 4.15 * sy)], color="series1")
    cv.axes(0, K + 1, 0, TOP * sy, xlabel="n", ylabel="X_n", xticks=[0, 10, 20, 30], yticks=[0, 4 * sy],
            yticklabels=["0", "4"], over=1.2, zero="")
    cv.segment((K, 0), (K, TOP * sy), color="muted", width=style.CTRL, dash="dashed")
    cv.label((K, TOP * sy), "k = m", pos="right", size="footnotesize")
    cv.curve([(n, x * sy) for n, x in enumerate(XS)], color="series1", width=style.VECTOR)
    cv.point((J, 0), label=r"\tau_F = " + str(J), pos="above", color="series1", r=1.8, halo=True, gap=5)
    cv.point((K, 0), label="y_0", pos="above right", color="series1", r=1.8)
