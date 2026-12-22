"""T2, Chapter 11, fig:padl-tree. The balls of radius 1, 1/3 and 1/9 in the 3-adic integers as a tree.

A ball of radius 3^-k is a class modulo 3^k. The program checks on the residues modulo 27 that the three balls below a
ball are disjoint and fill it.
"""

from mhb.figlib import FULL, figure, tint

R = range(27)


def ball(a, k):
    return {x for x in R if (x - a) % 3 ** k == 0}


LEVELS = [[0], [d for d in range(3)], [d + 3 * e for d in range(3) for e in range(3)]]
assert LEVELS[2] == [0, 3, 6, 1, 4, 7, 2, 5, 8]
for k in (0, 1):
    for i, a in enumerate(LEVELS[k]):
        parts = [ball(b, k + 1) for b in LEVELS[k + 1][3 * i:3 * i + 3]]
        assert set().union(*parts) == ball(a, k) and sum(map(len, parts)) == len(ball(a, k))
        assert [(b - a) // 3 ** k for b in LEVELS[k + 1][3 * i:3 * i + 3]] == [0, 1, 2]

ALT = ("A tree with three levels. At the top is the ball of all 3-adic integers. Lines with the digits 0, 1 and 2 lead "
       "to the three classes modulo 3, and from each of them three such lines lead to classes modulo 9, in the order "
       "0, 3, 6, then 1, 4, 7, then 2, 5, 8.")


@figure("t2-padl-tree", size=(FULL, 2.4), aspect="auto", alt=ALT)
def plot(c):
    c.view(-1.75, 9.05, -0.75, 4.45)
    ys, half = (4.0, 2.1, 0.0), (0.9, 0.9, 0.4)
    xs = [[4.5], [1.5, 4.5, 7.5], [i + 0.5 for i in range(9)]]
    names = [[r"\mathbb{Z}_3"], [r"3\mathbb{Z}_3", r"1 + 3\mathbb{Z}_3", r"2 + 3\mathbb{Z}_3"],
             [str(a) for a in LEVELS[2]]]
    for k in range(3):
        for i, x in enumerate(xs[k]):
            c.rounded_rect(x - half[k], ys[k] - 0.38, x + half[k], ys[k] + 0.38, 0.15, color="accent", width=0.9,
                           fill=tint("accent", 0.85))
            c.label((x, ys[k]), names[k][i], pos="center", size="footnotesize")
            if k < 2:
                for d in range(3):
                    p, q = (x, ys[k] - 0.38), (xs[k + 1][3 * i + d], ys[k + 1] + 0.38)
                    c.segment(p, q, color="muted", width=0.7)
                    m = 0.55
                    at = (p[0] + m * (q[0] - p[0]), p[1] + m * (q[1] - p[1]))
                    c.label(at, str(d), pos=("above left" if k == 0 else "left", "right", "above right" if k == 0 else "right")[d],
                            size="scriptsize", gap=3)
        c.text((-1.7, ys[k] + 0.0), ("radius $1$", r"radius $\frac13$", r"radius $\frac19$")[k], pos="right",
               size="footnotesize", color="muted", gap=0)
    c.text((-1.7, -0.55), "classes mod $9$", pos="right", size="scriptsize", color="muted", gap=0)
