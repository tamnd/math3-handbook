"""A10, Chapter 9, fig:dbcx-kunneth. A page with two columns, and the diagonal of one total degree.

The program checks that no d^2 has both ends in the two columns, and lists the places of the diagonal.
"""

from mhb.figlib import FULL, figure

ROWS = range(-2, 2)                                        # q - n
PLACES = {(p, q) for p in (0, 1) for q in ROWS}
for r in range(2, 6):
    assert all((p - r, q + r - 1) not in PLACES for p, q in PLACES)
DIAGONAL = sorted(x for x in PLACES if sum(x) == 0)
assert DIAGONAL == [(0, 0), (1, -1)]

ALT = ("Two columns with four rows. The column 0 has the groups H_q(C) tensor N, the column 1 the groups Tor_1 of "
       "H_q(C) and N. A shaded band joins H_n(C) tensor N in the column 0 with Tor_1(H_(n-1)(C), N) in the column 1. "
       "An arrow leads from the band to H_n(C tensor N).")
DX, DY = 4.3, 1.0


def name(q):
    return "n" if q == 0 else f"n{q:+d}"


@figure("a10-dbcx-kunneth", size=(0.92 * FULL, 2.3), alt=ALT)
def kunneth(c):
    (p0, q0), (p1, q1) = DIAGONAL
    a, b = (p0 * DX, q0 * DY), (p1 * DX, q1 * DY)
    top, low = a[1] + 0.42, b[1] - 0.42
    c.region([(a[0] - 1.35, top), (a[0] + 1.35, top), (b[0] - 1.2, b[1] + 0.42), (b[0] + 1.75, b[1] + 0.42),
              (b[0] + 1.75, low), (b[0] - 1.5, low), (a[0] + 1.05, a[1] - 0.42), (a[0] - 1.35, a[1] - 0.42)],
             color="accent", k=0.85, edge="accent", width=0.7)
    for p, q in sorted(PLACES):
        t = f"H_{{{name(q)}}}(C)"
        t = rf"{t} \otimes_R N" if p == 0 else rf"\operatorname{{Tor}}_1^R({t}, N)"
        on = (p, q) in DIAGONAL
        c.label((p * DX, q * DY), t, pos="center", size="small", color="ink" if on else "muted")
    for q in ROWS:
        c.label((-1.7, q * DY), f"q = {name(q)}", pos="left", size="scriptsize", color="muted")
    for p in (0, 1):
        c.label((p * DX, ROWS[0] * DY - 0.45), f"p = {p}", pos="below", size="scriptsize", color="muted")
    c.arrow((b[0] + 1.85, b[1]), (b[0] + 2.6, b[1]), color="accent", width=1.0)
    c.label((b[0] + 2.65, b[1]), r"H_n(C \otimes_R N)", pos="right", size="small")
