"""C9, Chapter 1, fig:secd-pad-table. The joint law of message and ciphertext on Z/4.

The message has the law 0.4, 0.3, 0.2, 0.1. On the left the key is uniform, on the right it has the law
0.4, 0.2, 0.2, 0.2. The program computes the joint law of (m, c) with c = m + k in exact fractions. It asserts that
on the left each row is uniform and every entry is the product of its margins, and that on the right the entry
(0, 0) is 0.16 while the product of the margins is 0.112.
"""

from fractions import Fraction as F

from mhb.figlib import figure, style, tint

PRIOR = [F(4, 10), F(3, 10), F(2, 10), F(1, 10)]


def joint(key):
    return [[p * key[(c - m) % 4] for c in range(4)] for m, p in enumerate(PRIOR)]


FAIR = joint([F(1, 4)] * 4)
SKEW = joint([F(2, 5), F(1, 5), F(1, 5), F(1, 5)])
for table in (FAIR, SKEW):
    assert sum(map(sum, table)) == 1
for m in range(4):
    assert len(set(FAIR[m])) == 1
    for c in range(4):
        assert FAIR[m][c] == PRIOR[m] * sum(FAIR[i][c] for i in range(4))
assert SKEW[0][0] == F(16, 100) and PRIOR[0] * sum(SKEW[i][0] for i in range(4)) == F(112, 1000)

ALT = ("Two tables with the messages 0 to 3 as rows and the ciphertexts 0 to 3 as columns. In the first each row "
       "holds one number four times: 0.1, 0.075, 0.05 and 0.025. In the second the entries on the diagonal are "
       "larger than the rest of their row. Darker cells hold larger numbers.")


@figure("c9-secd-pad-table", size=(5.0, 2.2), panels=2, aspect="auto", alt=ALT)
def pad_table(a, b):
    for cv, table, words in ((a, FAIR, "uniform key"), (b, SKEW, "biased key")):
        cv.view(-1.1, 4.15, -0.15, 5.0)
        for m in range(4):
            for c in range(4):
                v = float(table[m][c])
                x, y = c, 3 - m
                cv.polygon([(x, y), (x + 1, y), (x + 1, y + 1), (x, y + 1)], fill=tint("accent", 1 - 3.2 * v),
                           color="muted", width=style.CONSTR)
                cv.text((x + 0.5, y + 0.5), f"{v:.3f}", size="footnotesize")
            cv.label((-0.3, 3.5 - m), str(m), pos="center", size="footnotesize")
            cv.label((m + 0.5, 4.3), str(m), pos="center", size="footnotesize")
        cv.label((-0.85, 2), "m", pos="center")
        cv.label((2, 4.75), "c", pos="center")
        cv.caption = words
