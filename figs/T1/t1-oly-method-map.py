"""T1, Chapter 12, fig:oly-method-map. The twelve olympiad problems of the chapter against the methods they use.

The rows are the problems of the chapter, by year and number: the nine of the last section, IMO 1988 Problem 6
(the section on Vieta jumping), and IMO 1990 Problem 3 and IMO 2007 Problem 5 (exercises). The columns are the
methods: orders, lifting the exponent, Vieta jumping, Zsigmondy's theorem, the choice of a modulus, factoring
and size, Fermat's and Euler's theorems, and the Chinese remainder theorem. A filled cell marks a method that the
solution in the book uses. The program checks that each problem uses at least one method and each method serves at
least one problem.
"""

from mhb.figlib import FULL, figure

METHODS = ["orders", "LTE", "Vieta", "Zsigmondy", "modulus", "size", "Fermat", "CRT"]
USES = {
    "1964/1": {"orders", "modulus"},
    "1978/1": {"orders", "LTE", "CRT"},
    "1981/3": {"Vieta", "size"},
    "1986/1": {"modulus"},
    "1988/6": {"Vieta", "size"},
    "1990/3": {"orders", "LTE"},
    "1999/4": {"orders", "LTE"},
    "2000/5": {"LTE", "Zsigmondy"},
    "2003/6": {"orders", "Fermat"},
    "2005/4": {"Fermat"},
    "2006/4": {"modulus", "size"},
    "2007/5": {"Vieta", "size", "modulus"},
}
assert all(USES.values()) and all(set(u) <= set(METHODS) for u in USES.values())
assert all(any(m in u for u in USES.values()) for m in METHODS)

ALT = ("A grid with twelve rows, the IMO problems 1964/1 to 2007/5, and eight columns: orders, LTE, Vieta, "
       "Zsigmondy, modulus, size, Fermat and CRT. Filled squares mark the methods each problem uses. The column of "
       "orders has the most filled squares, five, and every row has one to three filled squares.")


@figure("t1-oly-method-map", size=(FULL * 0.8, 3.0), aspect="auto", alt=ALT)
def plot(c):
    rows = list(USES)
    for j, m in enumerate(METHODS):
        c.label((j + 0.5, len(rows) + 0.2), m, pos="above", size="scriptsize", math=False)
    for i, r in enumerate(rows):
        y = len(rows) - 1 - i
        c.label((0, y + 0.5), r, pos="left", size="scriptsize", math=False)
        for j, m in enumerate(METHODS):
            sq = [(j + 0.08, y + 0.08), (j + 0.92, y + 0.08), (j + 0.92, y + 0.92), (j + 0.08, y + 0.92)]
            if m in USES[r]:
                c.polygon(sq, fill="series1", color="series1", width=0.3)
            else:
                c.polygon(sq, color="light", width=0.3)
