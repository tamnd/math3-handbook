"""G13, Chapter 8, fig:qcoh-tilde. The sheaf of M = k[t] + k[t]/(t^2 (t - 1)) over four basic open sets of the line."""

from mhb.figlib import FULL, figure, tint

LENGTH = {0: 2, 1: 1}          # the length of the second summand at t = 0 and t = 1
AT = {0: 1.0, 1: 2.8}          # where the two points stand on the drawn line
ROWS = [("X", (), r"k[t] \oplus k[t]/(t^2) \oplus k[t]/(t - 1)"),
        ("D(t)", (0,), r"k[t, 1/t] \oplus k[t]/(t - 1)"),
        ("D(t - 1)", (1,), r"k[t, 1/(t - 1)] \oplus k[t]/(t^2)"),
        ("D(t(t - 1))", (0, 1), r"k[t, 1/(t(t - 1))]")]


def order(root):               # the order of the zero of t^2 (t - 1) at the root
    coeffs, n = [0, 0, -1, 1], 0
    while sum(a * root ** i for i, a in enumerate(coeffs)) == 0:
        coeffs = [i * a for i, a in enumerate(coeffs)][1:]
        n += 1
    return n


assert all(order(r) == n for r, n in LENGTH.items()) and sum(LENGTH.values()) == 3

ALT = ("Four rows, one for each of the open sets X, D(t), D(t - 1) and D(t(t - 1)). Each row has a long line with the points t = 0 "
       "and t = 1. Two boxes stand over t = 0 and one box over t = 1. A missing point is an open circle without boxes. At the right "
       "is the module of the sections.")


@figure("g13-qcoh-tilde", size=(FULL, 2.55), alt=ALT)
def tilde(c):
    for i, (name, missing, value) in enumerate(ROWS):
        y = -1.15 * i
        c.label((-0.35, y), name, pos="left", size="footnotesize")
        c.segment((0, y), (3.9, y), color="ink", width=1.2, layer=1)
        for t, x in AT.items():
            if t in missing:
                c.point((x, y), color="ink", r=2.6, hollow=True)
                continue
            c.point((x, y), color="ink", r=2.2)
            for k in range(LENGTH[t]):
                lo = y + 0.16 + 0.27 * k
                c.path([(x - 0.17, lo), (x + 0.17, lo), (x + 0.17, lo + 0.22), (x - 0.17, lo + 0.22)], color="accent", width=0.8,
                       closed=True, fill=tint("accent", 0.6), layer=1)
        c.label((4.35, y), value, pos="right", size="footnotesize")
    low = -1.15 * 3
    c.label((AT[0], low), "t = 0", pos="below", gap=6, size="footnotesize", color="muted")
    c.label((AT[1], low), "t = 1", pos="below", gap=6, size="footnotesize", color="muted")
