"""C9, Chapter 8, fig:dsig-fdh. The hash queries in the proof for the full-domain hash.

Five hash queries m_1, ..., m_5 stand in a row; the reduction guessed j = 3. Under each query stands its answer:
r_i^e for i != j and the challenge y for i = j. Under that stands the signature that the reduction knows: r_i for
i != j, and a question mark for m_3. An arrow from m_3 leads to the forgery, whose e-th power is y. The program
checks the plan on the running key of Chapter 5 (N = 1032247, e = 3, d = 171703): the answers r^e have the
signatures r, and the root of y is the signature on m_3.
"""

import random

from mhb.figlib import figure, tint

N, E, D = 1032247, 3, 171703
rng = random.Random(8)
for _ in range(20):
    r = rng.randrange(1, N)
    assert pow(pow(r, E, N), D, N) == r
    y = rng.randrange(1, N)
    assert pow(pow(y, D, N), E, N) == y

QN, J = 5, 3
ALT = ("Five boxes in a row, labelled m_1 to m_5; the third box is shaded. Under each box stands its hash answer: "
       "r_1^e, r_2^e, y, r_4^e, r_5^e. Under that stands the signature that the reduction knows: r_1, r_2, a question "
       "mark, r_4, r_5. An arrow goes down from the third column to the forgery sigma* with (sigma*)^e = y.")


@figure("c9-dsig-fdh", size=(4.6, 2.4), aspect="auto", alt=ALT)
def fdh(c):
    c.view(-1.6, 9.8, -1.7, 4.0)
    xs = [2.0 * i for i in range(QN)]
    yb, ya, ys = 3.0, 1.8, 0.8
    c.text((-1.5, yb), "query", pos="right", size="scriptsize", color="muted")
    c.text((-1.5, ya), "answer", pos="right", size="scriptsize", color="muted")
    c.text((-1.5, ys), "signature", pos="right", size="scriptsize", color="muted")
    for i, x in enumerate(xs, start=1):
        on = i == J
        x0 = x + 0.6
        c.polygon([(x0 - 0.55, yb - 0.32), (x0 + 0.55, yb - 0.32), (x0 + 0.55, yb + 0.32), (x0 - 0.55, yb + 0.32)],
                  color="accent" if on else "muted", fill=tint("accent", 0.8) if on else "white", width=0.7)
        c.label((x0, yb), f"m_{i}", pos="center", size="footnotesize")
        c.label((x0, ya), "y" if on else f"r_{i}^e", pos="center", size="footnotesize",
                color="accent" if on else "ink")
        c.label((x0, ys), "?" if on else f"r_{i}", pos="center", size="footnotesize",
                color="accent" if on else "ink")
    xj = xs[J - 1] + 0.6
    c.arrow((xj, ys - 0.35), (xj, -0.75), color="accent", width=0.7)
    c.label((xj, -1.15), r"\text{forgery } \sigma^* \text{ on } m_3 \text{ with } (\sigma^*)^e = y", pos="center",
            size="footnotesize")
