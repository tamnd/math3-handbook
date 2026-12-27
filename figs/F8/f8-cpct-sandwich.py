"""F8, Chapter 2, fig:cpct-sandwich. The two chains in the proof of the theorem of Chang, Los and Suszko.

The program checks the order of the zigzag M_0, N_0, M_1, N_1, M_2: each arrow goes from one member to a later one,
and the zigzag passes through all members once.
"""

from mhb.figlib import FULL, figure

UP = [(4.0 * i, 1.7) for i in range(3)]
LOW = [(4.0 * i + 2.0, 0.0) for i in range(2)]
ZIGZAG = [UP[0], LOW[0], UP[1], LOW[1], UP[2]]
assert all(p[0] < q[0] for p, q in zip(ZIGZAG, ZIGZAG[1:])) and len(set(ZIGZAG)) == len(UP) + len(LOW)

ALT = ("Two rows. The upper row has M0, M1, M2 and dots, with arrows that carry the sign for elementary substructure. "
       "The lower row has N0 and N1 and dots. Arrows with the sign for substructure go from M0 down to N0, up to M1, "
       "down to N1 and up to M2.")


@figure("f8-cpct-sandwich", size=(FULL * 0.95, 1.6), alt=ALT)
def sandwich(c):
    def go(p, q, text, pos, color, r=0.42, **kw):
        d = ((q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2) ** 0.5
        u = ((q[0] - p[0]) / d, (q[1] - p[1]) / d)
        c.arrow((p[0] + r * u[0], p[1] + r * u[1]), (q[0] - r * u[0], q[1] - r * u[1]), color=color, width=0.8, **kw)
        c.label(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), text, pos=pos, size="small", gap=3, color=color)

    for i, p in enumerate(UP):
        c.label(p, rf"\mathfrak{{M}}_{i}", pos="center")
    for i, p in enumerate(LOW):
        c.label(p, rf"\mathfrak{{N}}_{i}", pos="center")
        c.label((p[0], p[1] - 0.25), rf"\mathfrak{{N}}_{i} \models T", pos="below", size="scriptsize", gap=2)
    for p, q in zip(UP, UP[1:]):
        go(p, q, r"\preccurlyeq", "above", "accent")
    for n, (p, q) in enumerate(zip(ZIGZAG, ZIGZAG[1:])):
        go(p, q, r"\subseteq", "below left" if n % 2 == 0 else "below right", "ink")
    c.label((UP[2][0] + 0.9, UP[2][1]), r"\cdots", pos="center", color="accent")
    c.label((LOW[1][0] + 2.9, LOW[1][1]), r"\cdots", pos="center")
