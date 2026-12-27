"""F13, Chapter 3, fig:onot-pathological. The strange order of the numbers, with and without a contradiction. The program
sorts the first numbers by the rule in the text and draws the result.
"""

import functools

from mhb.figlib import FULL, figure, tint

K = 4
SHOW = 9


def before(n, m, good):
    """n stands before m: the rule eq:onot-strange, where good says which numbers are good."""
    return n < m if good(max(n, m)) else m < n


def order(good):
    row = sorted(range(SHOW), key=functools.cmp_to_key(lambda n, m: -before(n, m, good) or int(before(m, n, good))))
    assert all(before(row[i], row[j], good) for i in range(SHOW) for j in range(i + 1, SHOW))
    return row


CONSISTENT = order(lambda n: True)
BROKEN = order(lambda n: n < K)
assert CONSISTENT == list(range(SHOW)) and BROKEN == [8, 7, 6, 5, 4, 0, 1, 2, 3]

HI = 1.7
ALT = ("Two rows of numbers in circles with the sign of the strange order between them. Upper row: 0, 1, 2 and so on to "
       "8 and further to the right, all good. Lower row: it comes from the left without a first member, with the bad "
       "numbers 8, 7, 6, 5, 4 in shaded circles, and then the good numbers 0, 1, 2, 3 in white circles, where it ends.")


@figure("f13-onot-pathological", size=(FULL, HI), alt=ALT)
def pathological(c):
    W, H = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, W, 0, H)
    d, r = 1.22, 0.27
    x0 = (W - (SHOW - 1) * d) / 2
    for row, y, good, title in ((CONSISTENT, 3.0, SHOW, "$\\mathsf{PA}$ is consistent: all numbers are good"),
                                (BROKEN, 0.95, K, "4 is the smallest proof of a contradiction")):
        c.text((x0 - r, y + 0.62), title, pos="right", size="footnotesize", gap=0)
        for i, n in enumerate(row):
            x = x0 + i * d
            c.circle((x, y), r, color="muted", width=0.6, fill="white" if n < good else tint("accent", 0.65))
            c.label((x, y), str(n), pos="center", size="small")
            if i:
                c.label((x - d / 2, y), r"\sqsubset", pos="center", size="small", color="muted")
        if row is CONSISTENT:
            c.label((x0 + (SHOW - 0.42) * d, y), r"\sqsubset \cdots", pos="center", size="small", color="muted")
        else:
            c.label((x0 - 0.58 * d, y), r"\cdots \sqsubset", pos="center", size="small", color="muted")
    b = BROKEN.index(0) * d + x0
    c.brace((b - d + r, 0.55), (x0 - r, 0.55), "", amplitude=3)
    c.text((x0 + (b - d - x0) / 2, 0.22), "bad, no first member", size="footnotesize")
    c.brace((x0 + (SHOW - 1) * d + r, 0.55), (b - r, 0.55), "", amplitude=3)
    c.text((b + (K - 1) * d / 2, 0.22), "good", size="footnotesize")
