"""F8 Chapter 4, fig:qelm-robinson. The two chains in the proof of Robinson's test.

The program checks that the zigzag M_0, N_0, M_1, N_1, M_2, N_2 goes to the right at each step and that it takes the two
rows in turn.
"""

from mhb.figlib import FULL, figure

UP = [(3.4 * i, 0.0) for i in range(3)]
TOP = [(3.4 * i + 1.7, 1.7) for i in range(3)]
K = (11.6, 0.85)
ZIGZAG = [p for pair in zip(UP, TOP) for p in pair]
assert all(p[0] < q[0] and p[1] != q[1] for p, q in zip(ZIGZAG, ZIGZAG[1:])) and len(set(ZIGZAG)) == 6
assert all(p[0] < K[0] for p in ZIGZAG)

ALT = ("Two rows. The lower row has M0, M1, M2 and dots, the upper row N0, N1, N2 and dots. Arrows in each row carry "
       "the sign for elementary substructure. Arrows with the sign for substructure go from M0 up to N0, down to M1, "
       "up to N1, down to M2 and up to N2. At the right both rows lead to the union K.")


@figure("f8-qelm-robinson", size=(FULL * 0.95, 1.75), alt=ALT)
def robinson(c):
    def go(p, q, text, pos, color, r=0.4):
        d = ((q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2) ** 0.5
        u = ((q[0] - p[0]) / d, (q[1] - p[1]) / d)
        c.arrow((p[0] + r * u[0], p[1] + r * u[1]), (q[0] - r * u[0], q[1] - r * u[1]), color=color, width=0.8)
        if text:
            c.label(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), text, pos=pos, size="small", gap=3, color=color)

    for i, p in enumerate(UP):
        c.label(p, rf"\mathfrak{{M}}_{i}", pos="center")
    for i, p in enumerate(TOP):
        c.label(p, rf"\mathfrak{{N}}_{i}", pos="center")
    for row, pos in ((UP, "below"), (TOP, "above")):
        for p, q in zip(row, row[1:]):
            go(p, q, r"\preccurlyeq", pos, "accent")
    for n, (p, q) in enumerate(zip(ZIGZAG, ZIGZAG[1:])):
        go(p, q, r"\subseteq", "above left" if n % 2 == 0 else "above right", "ink")
    c.label((UP[2][0] + 1.0, UP[2][1]), r"\cdots", pos="center", color="accent")
    c.label((TOP[2][0] + 1.0, TOP[2][1]), r"\cdots", pos="center", color="accent")
    go((UP[2][0] + 1.1, UP[2][1]), K, r"\preccurlyeq", "below right", "accent")
    go((TOP[2][0] + 1.1, TOP[2][1]), K, r"\preccurlyeq", "above right", "accent")
    c.label(K, r"\mathfrak{K}", pos="center")
