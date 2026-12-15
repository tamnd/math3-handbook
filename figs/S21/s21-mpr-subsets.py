"""S21, Chapter 1, fig:mpr-subsets. The 8 subsets of {h, o, m}, each in a box above its string of Y and N. The
string answers in order: is h in the subset, is o, is m."""

from itertools import product

from mhb.figlib import FULL, figure

ELEMENTS = ["h", "o", "m"]


@figure("s21-mpr-subsets", size=(FULL, 1.1), alt="Eight boxes in a row. They hold the subsets of h, o, m: all three, h and o, h and m, h alone, o and m, o, m, and the empty set. Under the boxes are the strings YYY, YYN, YNY, YNN, NYY, NYN, NNY and NNN.")
def subsets(c):
    strings = ["".join(s) for s in product("YN", repeat=3)]
    assert len(strings) == 2 ** len(ELEMENTS) == 8
    seen = set()
    for i, s in enumerate(strings):
        x = 1.25 * i
        sub = [e for e, ch in zip(ELEMENTS, s) if ch == "Y"]
        seen.add(tuple(sub))
        c.rounded_rect(x - 0.55, 0.0, x + 0.55, 0.55, 0.1, color="accent", width=0.7)
        c.label((x, 0.275), r"\{" + ", ".join(sub) + r"\}" if sub else r"\{\ \}", pos="center", size="footnotesize")
        c.text((x, -0.3), s, pos="center", size="footnotesize")
    assert len(seen) == 8
