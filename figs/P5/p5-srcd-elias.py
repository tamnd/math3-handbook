"""P5, Chapter 5, fig:srcd-elias. The Shannon-Fano-Elias code of the five letters.

The program computes the words from the middles of the pieces and checks that the interval of each word lies inside the
piece of its letter.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure

P = {"a": Fraction(4, 10), "b": Fraction(2, 10), "c": Fraction(2, 10), "d": Fraction(1, 10), "e": Fraction(1, 10)}
ROWS, left = [], Fraction(0)
for x, p in P.items():
    n = 1
    while Fraction(1, 2 ** (n - 1)) > p:                      # n = ceil(log(1/p)) + 1
        n += 1
    middle = left + p / 2
    k = int(middle * 2 ** n)
    lo, hi = Fraction(k, 2 ** n), Fraction(k + 1, 2 ** n)
    assert left <= lo and hi <= left + p
    ROWS.append((x, left, left + p, middle, lo, hi, format(k, f"0{n}b")))
    left += p
assert [r[-1] for r in ROWS] == ["001", "1000", "1011", "11011", "11110"]

ALT = ("A staircase from 0 to 1 with five steps, one for each of the letters a to e. The steps go up at the heights "
       "0, 0.4, 0.6, 0.8 and 0.9, and the last one ends at 1. A hollow dot marks the middle of each step, at 0.2, "
       "0.5, 0.7, 0.85 and 0.95. A thick bar on each step is the interval of its code word, and the word 001, 1000, "
       "1011, 11011 or 11110 stands at its right.")


@figure("p5-srcd-elias", size=(0.9 * FULL, 2.9), aspect="auto", alt=ALT)
def elias(c):
    c.axes(0, 6, 0, 1, xlabel="x", ylabel="", xticks=[1, 2, 3, 4, 5], xticklabels=[r[0] for r in ROWS],
           yticks=[0.4, 0.6, 0.8, 0.9, 1], over=0.05)
    path = [(0, 0)]
    for i, (_, lo, hi, *_r) in enumerate(ROWS, 1):
        path += [(i, float(lo)), (i, float(hi))]
        c.construction((0, float(hi)), (i, float(hi)), dash="dotted")
    c.path(path + [(5.9, 1)], color="ink", width=0.8)
    for i, (_, _, _, m, lo, hi, word) in enumerate(ROWS, 1):
        c.segment((i, float(lo)), (i, float(hi)), color="accent", width=5.0)
        c.point((i, float(m)), color="ink", hollow=True, r=1.7)
        c.label((i + 0.1, float(lo + hi) / 2), r"\mathtt{" + word + "}", pos="right", size="footnotesize")
