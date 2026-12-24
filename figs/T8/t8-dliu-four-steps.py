"""T8, Chapter 3, fig:dliu-four-steps. The four steps of a transcendence proof as a diagram.

The program checks that the boxes do not overlap and that the arrows go from the left to the right.
"""

from mhb.figlib import FULL, figure, tint

W, H = 2.9, 1.5
BOX = {
    1: ((0.0, 1.0), ("1. relation and", "auxiliary function")),
    2: ((3.7, 2.0), ("2. analysis:", "$N$ is small")),
    3: ((3.7, 0.0), ("3. arithmetic:", "$N$ is not zero")),
    4: ((7.4, 0.0), ("4. lower bound", "for $N$")),
}
ARROWS = ((1, 2), (1, 3), (3, 4))
for i, (p, _) in BOX.items():
    for j, (q, _) in BOX.items():
        assert i == j or abs(p[0] - q[0]) >= W or abs(p[1] - q[1]) >= H
for i, j in ARROWS:
    assert BOX[i][0][0] + W < BOX[j][0][0]

ALT = ("Four boxes. The first one, relation and auxiliary function, has arrows to the second one, analysis: N is small, and to the "
       "third one, arithmetic: N is not zero. The third box has an arrow to the fourth one, lower bound for N. The second and the "
       "fourth box are joined to the word contradiction.")


@figure("t8-dliu-four-steps", size=(FULL, 1.9), aspect="equal", alt=ALT)
def plot(c):
    c.view(-0.1, 10.4, -0.1, 3.6)
    for i, ((x, y), lines) in BOX.items():
        c.path([(x, y), (x + W, y), (x + W, y + H), (x, y + H)], closed=True, color="series1", width=0.7,
               fill=tint("series1", 0.88))
        for k, words in enumerate(lines):
            c.text((x + W / 2, y + H * (0.7 - 0.4 * k)), words, size="footnotesize")
    c.arrow((W, 1.9), (3.65, 2.5), width=0.8)
    c.arrow((W, 1.6), (3.65, 1.0), width=0.8)
    c.arrow((3.7 + W, 0.75), (7.35, 0.75), width=0.8)
    c.text((7.4 + W / 2, 2.75), "contradiction", size="footnotesize", color="series2")
    c.arrow((3.7 + W, 2.75), (7.4 + 0.3, 2.75), color="series2", width=0.8)
    c.arrow((7.4 + W / 2, 1.55), (7.4 + W / 2, 2.42), color="series2", width=0.8)
