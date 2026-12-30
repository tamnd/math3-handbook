"""D15, Chapter 7, fig:dimr-minhash. MinHash for A = {1, ..., 5} and B = {4, ..., 8} in U = {1, ..., 10}, with the
order 10, 2, 7, 9, 4, 1, 8, 3, 6, 5. The first element of A is 2 and the first element of B is 7; the first element
of A u B is 2, which is not in A n B, so the hashes differ.

The program checks the order, the two hashes and J(A, B) = 2/8.
"""

from fractions import Fraction

from mhb.figlib import figure, style, tint

U = list(range(1, 11))
A, B = set(range(1, 6)), set(range(4, 9))
ORDER = [10, 2, 7, 9, 4, 1, 8, 3, 6, 5]
assert sorted(ORDER) == U
HA = next(x for x in ORDER if x in A)
HB = next(x for x in ORDER if x in B)
FIRST = next(x for x in ORDER if x in A | B)
assert (HA, HB, FIRST) == (2, 7, 2) and FIRST not in A & B
assert Fraction(len(A & B), len(A | B)) == Fraction(2, 8)

ALT = ("A row of ten boxes holds the order 10, 2, 7, 9, 4, 1, 8, 3, 6, 5 from left to right; the boxes of 4 and 5, "
       "the elements of both sets, are shaded. Below it, a row marked A has dots under 2, 4, 1, 3 and 5, and a row "
       "marked B has dots under 7, 4, 8, 6 and 5. The first dot of row A, under 2, is circled, and the label h(A) = 2 "
       "stands at the right end of that row. The first dot of row B, under 7, is circled, and the label h(B) = 7 "
       "stands at the right end of that row.")


@figure("d15-dimr-minhash", size=(4.55, 1.7), aspect="equal", alt=ALT)
def draw(c):
    w = 1.0
    for i, x in enumerate(ORDER):
        fill = tint("series3", 0.75) if x in A & B else None
        c.polygon([(i * w, 0), (i * w + w, 0), (i * w + w, w), (i * w, w)], fill=fill, color="ink",
                  width=style.AXIS)
        c.label((i * w + w / 2, w / 2), str(x), pos="center", size="footnotesize")
    for row, (name, s, h) in enumerate((("A", A, HA), ("B", B, HB))):
        y = -0.6 - 0.75 * row
        c.label((-0.3, y), name, pos="left", size="footnotesize")
        for i, x in enumerate(ORDER):
            if x in s:
                c.point((i * w + w / 2, y), color="series1" if row == 0 else "series2", r=1.8)
            if x == h:
                c.circle((i * w + w / 2, y), 0.22, color="ink", width=style.CTRL)
                c.label((10 * w + 0.2, y), rf"h({name}) = {h}", pos="right", size="footnotesize")
