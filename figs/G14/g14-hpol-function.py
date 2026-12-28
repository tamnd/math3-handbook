"""G14, Chapter 9, fig:hpol-function. The Hilbert function and the Hilbert polynomial of the rational quartic in P^3."""

from itertools import combinations_with_replacement

from mhb.figlib import figure

A = (0, 1, 3, 4)                      # the exponents of s^4, s^3 t, s t^3, t^4
M = range(5)
H = [len({sum(c) for c in combinations_with_replacement(A, m)}) for m in M]


def polynomial(m):
    return 4 * m + 1


assert H == [1, 4, 9, 13, 17]
assert [m for m in M if H[m] != polynomial(m)] == [1] and polynomial(1) - H[1] == 1

ALT = ("Axes with m from 0 to 4 and values from 0 to 17. A line goes through 1, 5, 9, 13, 17. Dots stand at 1, 4, 9, 13, "
       "17. Only the dot at m = 1 is under the line, and an open circle marks the value 5 of the line there.")


@figure("g14-hpol-function", size=(5.2, 2.7), aspect="auto", alt=ALT)
def function(c):
    c.axes(0, 4.3, 0, 18, xlabel="m", ylabel="", xticks=[1, 2, 3, 4], yticks=[5, 10, 15], over=0.25)
    c.segment((0, polynomial(0)), (4.25, polynomial(4.25)), color="series1", width=1.4)
    c.label((3.45, polynomial(3.45)), "P_C(m) = 4m + 1", pos="above left", color="series1", size="small")
    c.point((1, polynomial(1)), color="series1", hollow=True, r=2.6)
    c.segment((1, polynomial(1) - 0.45), (1, H[1] + 0.35), color="muted", width=0.7)
    for m in M:
        c.point((m, H[m]), color="series2", r=2.8)
        c.label((m, H[m]), str(H[m]), pos="below right" if m else "left", color="series2", size="footnotesize", gap=5)
    c.label((2.75, 5.2), "H_C(m)", pos="center", color="series2", size="small")
