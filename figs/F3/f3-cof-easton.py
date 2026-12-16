"""F3, Chapter 8, fig:cof-easton. A function on the regular cardinals of the kind Easton's theorem allows.

The regular cardinals ℵ_0, ..., ℵ_4 are on the horizontal axis. The function F takes ℵ_n to ℵ_{F[n]}. The program
checks the two conditions: F is nondecreasing, and F(κ) > κ with F(κ) a successor aleph, so cf F(κ) = F(κ) > κ.
"""

from mhb.figlib import FULL, figure

F = [2, 2, 5, 5, 7]
assert all(a <= b for a, b in zip(F, F[1:]))
assert all(F[n] > n for n in range(len(F)))

ALT = ("A grid with aleph 0 to aleph 4 on the horizontal axis and aleph 1 to aleph 7 on the vertical axis. Points in "
       "colour show the values 2 to the kappa: aleph 2 at aleph 0 and aleph 1, aleph 5 at aleph 2 and aleph 3, and "
       "aleph 7 at aleph 4. A dashed line shows the least value allowed, the successor of kappa.")


@figure("f3-cof-easton", size=(FULL * 0.55, 2.6), alt=ALT)
def easton(c):
    s = 0.32
    c.polyline([(0, 0), (4.6, 0)], color="muted", width=0.5)
    c.polyline([(0, 0), (0, 7.6 * s)], color="muted", width=0.5)
    for n in range(5):
        c.label((n + 0.5, 0), rf"\aleph_{n}", pos="below", size="scriptsize")
    for m in range(1, 8):
        c.label((0, m * s), rf"\aleph_{m}", pos="left", size="scriptsize")
    c.polyline([(n + 0.5, (n + 1) * s) for n in range(5)], color="muted", width=0.5, dash="dashed")
    c.polyline([(n + 0.5, F[n] * s) for n in range(5)], color="accent", width=0.6)
    for n in range(5):
        c.point((n + 0.5, F[n] * s), r=1.8, color="accent")
    c.label((4.5, F[4] * s), r"2^\kappa", pos="right", size="scriptsize", color="accent")
    c.label((4.5, 5 * s), r"\kappa^+", pos="right", size="scriptsize")
