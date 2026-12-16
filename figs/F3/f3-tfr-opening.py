"""F3, Chapter 4, fig:tfr-opening. The ordinal line up to omega * 2 and the three cases of a transfinite induction:
the start 0, a step from an ordinal to its successor, and a limit, which comes after all the ordinals below it with
no ordinal immediately before it.

The program places omega + n at 4 + 4 (1 - 0.7^n) and n at 4 (1 - 0.7^n), and checks that the points of each copy of
omega increase and stay below the limit that follows them.
"""

from mhb.figlib import FULL, figure, tint

N = 11


def pos(copy, n):
    return 4.0 * copy + 4.0 * (1 - 0.7 ** n)


XS = [[pos(k, n) for n in range(N)] for k in range(2)]
assert all(XS[k][n] < XS[k][n + 1] < 4.0 * (k + 1) for k in range(2) for n in range(N - 1))

ALT = ("A horizontal line of points that crowd toward two rings. The first copy of the naturals, 0, 1, 2 and so on, "
       "crowds toward the ring omega; the second copy, omega + 1, omega + 2 and so on, crowds toward the ring omega "
       "times 2. Three marks in the accent colour name the three cases: the point 0 is marked zero; a curved arrow "
       "from omega + 1 to omega + 2 is marked successor; a brace under all the points below omega ends at the ring "
       "omega, marked limit.")


@figure("f3-tfr-opening", size=(FULL * 0.95, 1.35), alt=ALT)
def opening(c):
    c.path([(-0.3, 0.0), (8.5, 0.0)], color="ink", width=0.5, arrow="->")
    for k in range(2):
        for n in range(N):
            c.point((XS[k][n], 0.0), r=1.5 if n < 6 else 1.0)
    for n in range(4):
        c.label((XS[0][n], 0.0), str(n), pos="below", size="footnotesize")
    c.point((4.0, 0.0), r"\omega", pos="below", hollow=True, r=2.4)
    c.label((XS[1][1], 0.0), r"\omega + 1", pos="below", size="footnotesize")
    c.point((8.0, 0.0), r"\omega \cdot 2", pos="below", hollow=True, r=2.4)
    c.point((0.0, 0.0), color="accent", r=2.0)
    c.text((0.0, 0.55), "zero", color="accent", size="small")
    a, b = XS[1][1], XS[1][2]
    c.path([(a, 0.08), ((a + b) / 2, 0.45), (b, 0.08)], smooth=True, arrow="->", color="accent", width=0.7)
    c.text(((a + b) / 2, 0.75), "successor", color="accent", size="small")
    c.brace((3.9, -0.55), (0.0, -0.55), color="accent")
    c.text((2.0, -1.0), "all ordinals below the limit", color="accent", size="small")
    c.text((4.0, 0.55), "limit", color="accent", size="small")
