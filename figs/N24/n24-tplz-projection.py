"""N24, Chapter 10, fig:tplz-projection. The steps f, af and P(af) on the coefficients.

Here f = 1 + 2z + 3z^2 + z^3 and a = z + z^{-2}. The program multiplies the two and removes the negative indices.
"""

from mhb.figlib import FULL, figure, tint

F = {0: 1, 1: 2, 2: 3, 3: 1}
A = {1: 1, -2: 1}
AF = {}
for _i, _u in A.items():
    for _k, _v in F.items():
        AF[_i + _k] = AF.get(_i + _k, 0) + _u * _v
assert AF == {-2: 1, -1: 2, 0: 3, 1: 2, 2: 2, 3: 3, 4: 1}
TAF = {k: v for k, v in AF.items() if k >= 0}
LO, HI = -3, 5

ALT = ("Three rows of cells over the indices -3 to 5, with a vertical line to the left of the index 0. First row, f: the numbers "
       "1, 2, 3, 1 at 0 to 3. Second row, af: the numbers 1, 2 at -2 and -1, and 3, 2, 2, 3, 1 at 0 to 4. "
       "Third row, T(a) f: the numbers 3, 2, 2, 3, 1 at 0 to 4, and nothing to the left of the line. "
       "The two removed cells are dashed.")


@figure("n24-tplz-projection", size=(FULL * 0.85, 1.9), alt=ALT)
def projection(c):
    for r, (row, name) in enumerate(((F, "f"), (AF, "af"), (TAF, "T(a) f"))):
        y = 2.6 - 1.3 * r
        for k in range(LO, HI + 1):
            v = row.get(k)
            box = [(k, y), (k + 1, y), (k + 1, y + 1), (k, y + 1)]
            if v:
                c.polygon(box, fill=tint("series1" if k >= 0 else "series2", 0.86 - 0.13 * v), color="muted", width=0.5)
                c.label((k + 0.5, y + 0.5), str(v), pos="center", size="footnotesize")
            elif r == 2 and k in AF:
                c.polygon(box, color="muted", width=0.5, dash="dashed")
            else:
                c.polygon(box, color="light", width=0.4)
        c.label((LO, y + 0.5), name, pos="left", size="footnotesize", gap=6)
    c.segment((0, -0.15), (0, 3.75), color="ink", width=1.3)
    for k in range(LO, HI + 1):
        c.label((k + 0.5, 0), str(k), pos="below", size="scriptsize", color="muted", gap=4)
