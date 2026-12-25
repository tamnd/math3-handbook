"""A9, Chapter 6, fig:rtsp-sl2-of-root. The three copies of sl_2 in sl_3, as places of a 3 by 3 matrix.

For each pair i < j the program checks the brackets of e = E_ij, f = E_ji and h = E_ii - E_jj.
"""

from mhb.figlib import FULL, figure, tint


def unit(i, j):
    return [[int((a, b) == (i, j)) for b in range(3)] for a in range(3)]


def sub(x, y):
    return [[x[a][b] - y[a][b] for b in range(3)] for a in range(3)]


def bracket(x, y):
    def mul(u, v):
        return [[sum(u[a][k] * v[k][b] for k in range(3)) for b in range(3)] for a in range(3)]
    return sub(mul(x, y), mul(y, x))


PAIRS = [(0, 1), (1, 2), (0, 2)]
for i, j in PAIRS:
    e, f, h = unit(i, j), unit(j, i), sub(unit(i, i), unit(j, j))
    assert bracket(e, f) == h
    assert bracket(h, e) == [[2 * v for v in row] for row in e]
    assert bracket(h, f) == [[-2 * v for v in row] for row in f]

ALT = ("Three panels, each with a three by three square of places. In the panel for eps_1 - eps_2 the four places in rows "
       "and columns 1 and 2 are shaded, for eps_2 - eps_3 those in rows and columns 2 and 3, and for eps_1 - eps_3 the "
       "four corners. The shaded places above and below the diagonal hold e and f, and the diagonal ones hold h.")


@figure("a9-rtsp-sl2-of-root", size=(FULL, 1.7), panels=3, alt=ALT)
def sl2_of_root(*panels):
    for c, (i, j) in zip(panels, PAIRS):
        text = {(i, j): "e", (j, i): "f", (i, i): "h", (j, j): "h"}
        for a in range(3):
            for b in range(3):
                x, y = b, -a
                on = (a, b) in text
                fill = tint("accent", 0.8 if a == b else 0.6) if on else "white"
                c.polygon([(x, y), (x + 1, y), (x + 1, y - 1), (x, y - 1)], fill=fill, color="muted", width=0.5)
                if on:
                    c.label((x + 0.5, y - 0.5), text[(a, b)], pos="center", size="footnotesize")
        c.label((1.5, -3), rf"\pm(\varepsilon_{i + 1} - \varepsilon_{j + 1})", pos="below", size="footnotesize")
