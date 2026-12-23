"""N12, Chapter 10, fig:schr-opening. The levels of hydrogen and the Balmer lines.

(a) The eigenvalues -1/(4n^2) of -Delta - 1/|x| for n = 1, ..., 8, below the essential spectrum [0, oo) (shaded),
with the Balmer transitions from n = 3, 4, 5, 6 down to n = 2 as arrows. (b) The Balmer lines at the frequencies
1/4 - 1/n^2 in units of the first, 5/36, for n = 3, ..., 14; the first four are the visible lines, and they crowd
towards the limit 9/5 (dashed). The program checks that the differences E_n - E_2 are the Balmer frequencies
divided by 4, and the positions 1, 1.35, 1.512, 1.6 of the first four lines.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure, tint


def level(n):
    return Fraction(-1, 4 * n * n)


def line(n):
    return (Fraction(1, 4) - Fraction(1, n * n)) / Fraction(5, 36)


for n in range(3, 15):
    assert level(n) - level(2) == (Fraction(1, 4) - Fraction(1, n * n)) / 4
assert [line(n) for n in (3, 4, 5, 6)] == [1, Fraction(27, 20), Fraction(189, 125), Fraction(8, 5)]
assert all(line(n) < line(n + 1) < Fraction(9, 5) for n in range(3, 40))

ALT = ("Two panels. Left: horizontal lines at the heights -1/(4n^2) for n = 1 to 8, the first at -0.25 and the "
       "others crowding below 0, under a shaded band above 0 marked as the essential spectrum; four downward "
       "arrows go from the levels n = 3, 4, 5, 6 to the level n = 2. Right: vertical lines on a frequency axis "
       "at 1, 1.35, 1.51, 1.6 and then closer and closer, up to a dashed line at 1.8.")


@figure("n12-schr-opening", size=(FULL, 2.2), panels=2, aspect="auto", share=False, alt=ALT)
def opening(a, b):
    a.region([(0, 0), (4, 0), (4, 0.05), (0, 0.05)], color="series1", k=0.8)
    a.text((2, 0.025), "essential spectrum", size="scriptsize")
    for n in range(1, 9):
        y = float(level(n))
        a.segment((0, y), (4, y), color="series1", width=0.7)
        if n <= 3:
            a.label((4, y), f"n = {n}", pos="right", size="scriptsize")
    for i, n in enumerate((3, 4, 5, 6)):
        x = 0.7 + 0.8 * i
        a.arrow((x, float(level(n))), (x, float(level(2))), color="series2", width=0.6)
    a.label((0, -0.25), "-\\tfrac14", pos="left", size="scriptsize")
    a.label((0, 0), "0", pos="left", size="scriptsize")
    a.view(-0.6, 5.2, -0.27, 0.06)
    b.axes(0.8, 1.95, 0, 1.2, xlabel="\\nu", ylabel="", xticks=[1, 1.2, 1.4, 1.6, 1.8], yticks=(),
           origin=(0.8, 0), over=0.08)
    for n in range(3, 15):
        x = float(line(n))
        if n <= 6:
            b.segment((x, 0), (x, 1), color="series1", width=0.9)
            b.label((x, 1), f"{n}", pos="above", size="scriptsize")
        else:
            b.segment((x, 0), (x, 0.8), color="series1", width=0.4)
    b.segment((1.8, 0), (1.8, 1.1), color="muted", width=0.6, dash="dashed")
    a.caption = r"the levels $-1/(4n^2)$"
    b.caption = r"the Balmer lines"
