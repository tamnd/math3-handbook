"""D1, Chapter 8, fig:ptn-conjugate. The Ferrers diagram of 5 + 3 + 3 + 1 and of its conjugate 4 + 3 + 3 + 1 + 1.

The conjugate reads the columns of the diagram as rows; the first column of the left diagram, shaded, becomes the
first row of the right one. The method: the program computes the conjugate by counting the parts at least j, checks
that conjugation is an involution on all partitions of n <= 20 and that it swaps the number of parts with the
largest part, and checks the example.
"""

from mhb.figlib import WIDE, figure, style, tint


def parts(n, most=None):
    most = n if most is None else most
    if n == 0:
        return [()]
    return [(k,) + q for k in range(min(n, most), 0, -1) for q in parts(n - k, k)]


def conj(q):
    return tuple(sum(1 for a in q if a >= j) for j in range(1, (q[0] if q else 0) + 1))


for n in range(21):
    for q in parts(n):
        r = conj(q)
        assert sum(r) == n and conj(r) == q and len(r) == (q[0] if q else 0) and (r[0] if r else 0) == len(q)
LAM = (5, 3, 3, 1)
assert conj(LAM) == (4, 3, 3, 1, 1)

S = 0.2
ALT = ("Two diagrams of square cells. Left: rows of 5, 3, 3 and 1 cells, flush left, with the first column of 4 cells "
       "shaded. Right: rows of 4, 3, 3, 1 and 1 cells, with the first row of 4 cells shaded. An arrow goes from the "
       "left diagram to the right one. Under them: 5 + 3 + 3 + 1 and 4 + 3 + 3 + 1 + 1.")


def diagram(c, x0, q, shade_col=False, shade_row=False):
    for i, k in enumerate(q):
        for j in range(k):
            x, y = x0 + j * S, -i * S
            hot = (shade_col and j == 0) or (shade_row and i == 0)
            c.polygon([(x, y), (x + S, y), (x + S, y - S), (x, y - S)], color="ink", width=style.CTRL,
                      fill=tint("accent", 0.6 if hot else 0.92))


@figure("d1-conjugate-partition", size=(WIDE, 1.4), alt=ALT)
def conjugate(c):
    diagram(c, 0.0, LAM, shade_col=True)
    diagram(c, 2.2, conj(LAM), shade_row=True)
    c.arrow((1.3, -0.4), (1.95, -0.4), color="muted", width=style.VECTOR)
    c.text((0.5, -1.15), "5 + 3 + 3 + 1", pos="center", size="small")
    c.text((2.6, -1.15), "4 + 3 + 3 + 1 + 1", pos="center", size="small")
