"""A8, Chapter 11, fig:modr-loewy. The layers of F_2[S_3] = P_1 + V_0 + V_0.

The program builds F_2[S_3] with r = (1 2 3) and s = (1 2), and checks the facts the figure shows: e = 1 + r + r^2 is
an idempotent, P_1 = k[G]e has dimension 2, N = e(1 + s) spans a line with N^2 = 0, the radical J = kN has J^2 = 0,
and k[G](1 - e) has dimension 4.
"""

import itertools

from mhb.figlib import FULL, figure, tint


def mul(a, b):
    return tuple(a[b[i]] for i in range(3))


E, R, S = (0, 1, 2), (1, 2, 0), (1, 0, 2)
G = sorted({mul(mul(a, b), c) for a in (E, R, mul(R, R)) for b in (E, S) for c in (E,)})
assert len(G) == 6


def amul(x, y):
    out = dict.fromkeys(G, 0)
    for g, a in x.items():
        for h, b in y.items():
            out[mul(g, h)] = (out[mul(g, h)] + a * b) % 2
    return out


def elt(*gs):
    out = dict.fromkeys(G, 0)
    for g in gs:
        out[g] = (out[g] + 1) % 2
    return out


def span_dim(vs):
    rows = [[v[g] for g in G] for v in vs]
    r = 0
    for col in range(6):
        piv = next((i for i in range(r, len(rows)) if rows[i][col]), None)
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        for i in range(len(rows)):
            if i != r and rows[i][col]:
                rows[i] = [(a + b) % 2 for a, b in zip(rows[i], rows[r])]
        r += 1
    return r


e = elt(E, R, mul(R, R))
assert amul(e, e) == e
N = amul(e, elt(E, S))
assert any(N.values()) and not any(amul(N, N).values())
assert span_dim([amul(elt(g), e) for g in G]) == 2
one_minus_e = elt(R, mul(R, R))
assert span_dim([amul(elt(g), one_minus_e) for g in G]) == 4

ALT = ("Three columns of boxes. The first column, P_1, has two boxes labeled 1, one above the other: the top layer "
       "and the layer J P_1. The other two columns are single boxes labeled V_0. A dashed line marks the "
       "boundary between the top layer and the radical layer.")


@figure("a8-modr-loewy", size=(FULL, 1.7), alt=ALT)
def loewy(c):
    c.view(-0.5, 12.9, -0.6, 3.3)
    w, h = 2.2, 0.9
    cols = [(1.0, ["1", "1"], "P_1"), (5.0, ["V_0"], "V_0"), (8.5, ["V_0"], "V_0")]
    for x, layers, name in cols:
        for i, words in enumerate(layers):
            y = 1.4 - i * (h + 0.2)
            col = "series1" if i == 0 else "series2"
            c.rounded_rect(x, y, x + w, y + h, 0.1, color=col, width=0.6, fill=tint(col, 0.88))
            c.label((x + w / 2, y + h / 2), words, pos="center", size="footnotesize")
        c.label((x + w / 2, 2.75), name, pos="center", size="footnotesize")
    c.segment((0.3, 1.3), (11.4, 1.3), color="muted", width=0.4, dash="dashed")
    c.text((11.5, 1.85), "top", pos="right", size="scriptsize", color="series1")
    c.text((11.5, 0.75), r"$J$", pos="right", size="scriptsize", color="series2")
