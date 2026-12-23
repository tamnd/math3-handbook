"""T5, Chapter 5, fig:lext-norms. The unit balls of two norms on Q_3^2, as squares of classes modulo 3.

A class of (1/3)Z_3 modulo 3Z_3 is k/3 with k = 0, ..., 8. The program computes both norms for the 81 squares. The
second norm is max(|x|, 3|x - y|).
"""

from fractions import Fraction

from mhb.figlib import FULL, figure, tint

ORDER = [0, 3, 6, 1, 4, 7, 2, 5, 8]


def size(k):
    """The absolute value of k/3 for k modulo 9; for k = 0 the largest value 1/3 of the class."""
    k %= 9
    return Fraction(1, 3) if k == 0 else Fraction(1) if k % 3 == 0 else Fraction(3)


MAXIMUM = {(k, m) for k in range(9) for m in range(9) if max(size(k), size(m)) <= 1}
SECOND = {(k, m) for k in range(9) for m in range(9) if max(size(k), 3 * size(k - m)) <= 1}
SMALL = {(k, m) for k in range(9) for m in range(9) if max(size(k), size(m)) <= Fraction(1, 3)}
assert (len(MAXIMUM), len(SECOND), len(SMALL)) == (9, 3, 1)
assert SMALL <= SECOND <= MAXIMUM
assert SECOND == {(0, 0), (3, 3), (6, 6)}
NAME = ["0", "1", "2", r"\frac13", r"\frac43", r"\frac73", r"\frac23", r"\frac53", r"\frac83"]
assert [Fraction(k, 3) for k in ORDER] == [0, 1, 2, Fraction(1, 3), Fraction(4, 3), Fraction(7, 3), Fraction(2, 3),
                                          Fraction(5, 3), Fraction(8, 3)]

ALT = ("A square of 81 small squares in nine blocks. The block with x and y in Z_3 has a thick border and is the unit "
       "ball of the maximum norm. Its three diagonal squares are filled. They are the unit ball of the second norm.")


@figure("t5-lext-norms", size=(FULL * 0.8, 2.9), aspect="equal", alt=ALT)
def plot(c):
    c.view(-1.3, 16.0, -1.2, 9.9)
    pos = [i + 0.3 * (i // 3) for i in range(9)]
    for i, k in enumerate(ORDER):
        for j, m in enumerate(ORDER):
            x, y = pos[i], pos[j]
            fill = tint("accent", 0.35) if (k, m) in SECOND else tint("accent", 0.85) if (k, m) in MAXIMUM else None
            c.polygon([(x, y), (x + 1, y), (x + 1, y + 1), (x, y + 1)], color="muted", width=0.5, fill=fill)
        c.label((pos[i] + 0.5, -0.1), NAME[i], pos="below", size="scriptsize")
        c.label((-0.1, pos[i] + 0.5), NAME[i], pos="left", size="scriptsize")
    c.polygon([(-0.08, -0.08), (3.08, -0.08), (3.08, 3.08), (-0.08, 3.08)], color="accent", width=1.6)
    x, y = 10.4, 6.4
    c.polygon([(x, y), (x + 0.9, y), (x + 0.9, y + 0.9), (x, y + 0.9)], color="accent", width=1.4,
              fill=tint("accent", 0.85))
    c.label((x + 1.1, y + 0.45), r"\lVert (x, y) \rVert_{\max} \leq 1", pos="right", size="footnotesize")
    y = 4.4
    c.polygon([(x, y), (x + 0.9, y), (x + 0.9, y + 0.9), (x, y + 0.9)], color="muted", width=0.5,
              fill=tint("accent", 0.35))
    c.label((x + 1.1, y + 0.45), r"\lVert (x, y) \rVert' \leq 1", pos="right", size="footnotesize")
    c.label((9.75, -0.1), "x", pos="below right", size="footnotesize", color="muted")
    c.label((-0.1, 9.75), "y", pos="left", size="footnotesize", color="muted")
