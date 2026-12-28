"""G14, Chapter 11, fig:dgen-lifts. Three open sets with lifts of Frobenius and the differences of their maps."""

import numpy as np

from mhb.figlib import FULL, figure

R, D = 1.55, 1.0
CENTRES = [(D * np.cos(a), D * np.sin(a)) for a in (np.pi / 2 + np.array([2, 0, -2]) * np.pi / 3)]
# On the line let G_i(z) = z^p + p g_i(z). Then h_ij(dz') = g_j - g_i. Here g_i are coefficient vectors.
G = [np.array([0, 1, 0]), np.array([2, 0, 1]), np.array([1, 1, 2])]
H = {(i, j): G[j] - G[i] for i in range(3) for j in range(i + 1, 3)}
assert (H[0, 1] + H[1, 2] == H[0, 2]).all()
assert all(np.hypot(*p) < R for p in CENTRES)

ALT = ("Left: three round open sets U_1 at the lower left, U_2 at the top and U_3 at the lower right. In them stand f_1, f_2 and "
       "f_3. The common parts of two sets have the labels h_12, h_23 and h_13, and all three sets have a common part. Right: "
       "the rules f_2 - f_1 = d h_12, f_3 - f_2 = d h_23, f_3 - f_1 = d h_13 on two sets, and h_12 + h_23 = h_13 on all three.")


@figure("g14-dgen-lifts", size=(FULL, 2.75), alt=ALT)
def lifts(c):
    t = np.linspace(0, 2 * np.pi, 121)
    for x, y in CENTRES:
        c.region(np.stack([x + R * np.cos(t), y + R * np.sin(t)], axis=1)[:-1], color="muted", k=0.93)
    for i, (x, y) in enumerate(CENTRES):
        c.circle((x, y), R, color="ink", width=0.9)
        n = np.hypot(x, y)
        c.label((x * (1 + 0.95 / n), y * (1 + 0.95 / n)), f"f_{i + 1}", pos="center")
        c.label((x * (1 + 1.95 / n), y * (1 + 1.95 / n)), f"U_{i + 1}", pos="center", size="small", color="muted")
    for (i, j) in H:
        m = np.array(CENTRES[i]) + np.array(CENTRES[j])
        m = m / np.hypot(*m) * 1.0
        c.label(tuple(m), f"h_{{{i + 1}{j + 1}}}", pos="center", size="small", color="series1")
    x = 4.3
    c.text((x, 1.75), "on two sets", pos="right", size="footnotesize", color="muted")
    for r, (i, j) in enumerate(((0, 1), (1, 2), (0, 2))):
        c.label((x, 1.2 - 0.55 * r), rf"f_{j + 1} - f_{i + 1} = d \circ h_{{{i + 1}{j + 1}}}", pos="right", size="small")
    c.text((x, -0.65), "on all three sets", pos="right", size="footnotesize", color="muted")
    c.label((x, -1.2), r"h_{12} + h_{23} = h_{13}", pos="right", size="small", color="series1")
