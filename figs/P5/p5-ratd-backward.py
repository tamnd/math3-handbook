"""P5, Chapter 11, fig:ratd-backward. The best test channel of the coin 0.2 for D = 0.1, read in both directions.

The program starts with the answer (a one with the chance 0.125) and the noise 0.1. It checks that the sum has the law
of the source, and it computes the forward chances with the rule of Bayes.
"""

import numpy as np

from mhb.figlib import FULL, figure

P, D = 0.2, 0.1
r = (P - D) / (1 - 2 * D)
ANSWER = np.array([1 - r, r])
BACK = np.array([[1 - D, D], [D, 1 - D]])   # BACK[answer][letter]
PAIR = ANSWER[:, None] * BACK
SOURCE = PAIR.sum(axis=0)
FORWARD = (PAIR / SOURCE).T                 # FORWARD[letter][answer]
assert np.allclose(ANSWER, [0.875, 0.125]) and np.allclose(SOURCE, [0.8, 0.2])
assert np.allclose(FORWARD, [[0.9844, 0.0156], [0.4375, 0.5625]], atol=5e-5)
assert np.isclose(SOURCE @ [FORWARD[0, 1], FORWARD[1, 0]], D)

ALT = ("Two diagrams with four arrows each. (a) The answer 0 has the chance 0.875 and the answer 1 has 0.125. Straight "
       "arrows with the chance 0.9 and crossing arrows with 0.1 lead to the letters 0 and 1 with the chances 0.8 and "
       "0.2. (b) The same picture from the letters to the answers. The arrow from 0 to 0 has the chance 0.9844, from 0 "
       "to 1 it is 0.0156, from 1 to 0 it is 0.4375 and from 1 to 1 it is 0.5625.")


@figure("p5-ratd-backward", size=(FULL, 1.9), panels=2, alt=ALT)
def backward(a, b):
    wide, high = 2.9, 1.7
    for c, left, right, rows, names, digits in ((a, ANSWER, SOURCE, BACK, ("\\hat X", "X"), 1),
                                                (b, SOURCE, ANSWER, FORWARD, ("X", "\\hat X"), 4)):
        for x, law, side in ((0.0, left, "left"), (wide, right, "right")):
            for k in (0, 1):
                y = high * (1 - k)
                c.point((x, y), color="accent" if names[side == "right"] == "\\hat X" else "ink", r=2.2)
                c.label((x, y), f"{k}: {law[k]:.3g}", pos=side, size="footnotesize", gap=5)
            c.label((x, high), names[side == "right"], pos="above", gap=11)
        for i in (0, 1):
            for k in (0, 1):
                p, q = (0.0, high * (1 - i)), (wide, high * (1 - k))
                dx, dy = q[0] - p[0], q[1] - p[1]
                c.arrow((p[0] + 0.05 * dx, p[1] + 0.05 * dy), (p[0] + 0.95 * dx, p[1] + 0.95 * dy),
                        color="accent" if i == k else "ink", width=1.2 if i == k else 0.7)
                name = f"{rows[i][k]:.{digits}f}"
                if i == k:
                    c.label((wide / 2, p[1]), name, pos="above" if i == 0 else "below", size="footnotesize", gap=3)
                else:
                    c.label((p[0] + 0.27 * dx, p[1] + 0.27 * dy), name, pos="above right" if i == 0 else "below right",
                            size="footnotesize", gap=2)
    a.caption, b.caption = "backward", "forward"
