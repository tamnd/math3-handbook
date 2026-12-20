"""F7, Chapter 7, fig:dept-sigma. The Σ-type (n : Nat) × Fin (n + 1) as a family of fibres over Nat.

Over each number n stands its fibre Fin (n + 1), a column of the n + 1 numbers below n + 1. A term of the Σ-type is a
point of one fibre: the pair (3, 2) is marked, with fst going down to its base point 3 and snd giving its height 2.
The program builds the fibres and checks that the marked pair lies in its fibre, that fibre n has n + 1 points, and
that the pair is the one of the Lean exercise exr:dept-lean-sigma.
"""

from mhb.figlib import FULL, figure

N = 6
FIBRES = {n: list(range(n + 1)) for n in range(N)}
PAIR = (3, 2)
assert PAIR[1] in FIBRES[PAIR[0]] and all(len(FIBRES[n]) == n + 1 for n in FIBRES)
H = 1.8
DX, DY, X0, Y0 = 0.62, 0.24, 0.9, 0.45
ALT = ("Six columns of dots stand over the points 0 to 5 of a horizontal line labelled Nat. The column over n has n + 1 "
       "dots, at the heights 0 to n, and is the fibre Fin (n + 1). The dot at height 2 over 3 is marked as the pair "
       "(3, 2); a dashed arrow labelled fst goes down from it to the point 3 of the line.")


@figure("f7-dept-sigma", size=(FULL, H), alt=ALT)
def sigma(c):
    c.view(0, FULL, 0, H)
    c.segment((X0 - 0.3, Y0 - 0.2), (X0 + DX * (N - 0.4), Y0 - 0.2), color="ink", width=0.6)
    c.label((X0 + DX * (N - 0.4) + 0.05, Y0 - 0.2), r"\mathrm{Nat}", pos="right", size="scriptsize")
    for n, fib in FIBRES.items():
        x = X0 + n * DX
        c.point((x, Y0 - 0.2), r=1.4)
        c.label((x, Y0 - 0.2), str(n), pos="below", size="scriptsize")
        c.segment((x, Y0), (x, Y0 + DY * fib[-1]), color="light", width=2.6)
        for k in fib:
            mark = (n, k) == PAIR
            c.point((x, Y0 + DY * k), r=2.2 if mark else 1.4, color="series1" if mark else "ink")
    x, y = X0 + PAIR[0] * DX, Y0 + DY * PAIR[1]
    c.label((x, y), r"(3, 2)", pos="left", size="scriptsize", color="series1")
    c.arrow((x + 0.08, y - 0.06), (x + 0.08, Y0 - 0.14), color="series1", width=0.5, dash="dashed")
    c.label((x + 0.08, (y + Y0) / 2 - 0.08), r"\mathrm{fst}", pos="right", size="scriptsize", color="series1")
    xr = X0 + (N - 1) * DX
    c.label((xr, Y0 + DY * (N - 1) + 0.08), r"\mathrm{Fin}\,(n + 1)", pos="above", size="scriptsize", color="muted")
    c.label((0.05, H - 0.15), r"(n : \mathrm{Nat}) \times \mathrm{Fin}\,(n + 1)", pos="right", size="scriptsize", gap=0)
