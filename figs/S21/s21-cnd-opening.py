"""S21, Chapter 8, fig:cnd-opening (index.md).

The four equally likely families of two children, older child first: BB, BG, GB, GG. The news "at least one is a
girl" removes BB; of the three families left, one (GG) has two girls, so the probability is 1/3.
"""
from fractions import Fraction
from itertools import product

from mhb.figlib import FULL, figure

families = ["".join(f) for f in product("BG", repeat=2)]
news = [f for f in families if "G" in f]
assert families == ["BB", "BG", "GB", "GG"] and news == ["BG", "GB", "GG"]
assert Fraction(sum(f == "GG" for f in news), len(news)) == Fraction(1, 3)
S = 1.6  # side of a cell


def cell(i, j):
    """The square of the family with older child i and younger child j (0 = B, 1 = G)."""
    x, y = j * S, (1 - i) * S
    return [(x, y), (x + S, y), (x + S, y + S), (x, y + S)]


@figure("s21-cnd-opening", size=(FULL * 0.45, 2.0), alt="A two by two table of families of two children. Rows give the older child, boy or girl, and columns the younger child. The cell BB is crossed out. The cells BG and GB are white, and the cell GG is shaded.")
def opening(c):
    for i, j in product(range(2), repeat=2):
        name = "BG"[i] + "BG"[j]
        if name == "GG":
            c.region(cell(i, j), color="accent", k=0.55)
        if name == "BB":
            c.region(cell(i, j), color="light", k=0.0)
        c.polygon(cell(i, j), color="ink")
        x, y = j * S + S / 2, (1 - i) * S + S / 2
        c.label((x, y), r"\mathrm{" + name + "}", pos="center")
    c.segment((0.25, S + 0.25), (S - 0.25, 2 * S - 0.25), color="muted", width=1.0)
    c.segment((0.25, 2 * S - 0.25), (S - 0.25, S + 0.25), color="muted", width=1.0)
    for j, t in enumerate("BG"):
        c.label((j * S + S / 2, 2 * S), r"\mathrm{" + t + "}", pos="above", size="footnotesize")
    for i, t in enumerate("BG"):
        c.label((0, (1 - i) * S + S / 2), r"\mathrm{" + t + "}", pos="left", size="footnotesize")
    c.text((S, 2 * S + 0.55), "younger child", pos="above", size="footnotesize")
    c.text((-0.55, S), "older child", pos="left", size="footnotesize")
