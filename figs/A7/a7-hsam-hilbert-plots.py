"""A7, Chapter 9, fig:hsam-hilbert-plots. Hilbert functions of the cone, the twisted cubic and k[x, y]/(x^2, xy).

The program counts the monomials that no generator of (y^2), (y^2, yz, z^2) and (x^2, xy) divides, and compares with
the Hilbert polynomials 2n + 1, 3n + 1 and 1. The third function differs from its polynomial at n = 1 only.
"""

from mhb.figlib import WIDE, figure, tint

N = 5


def monomials(r, n):
    if r == 1:
        return [(n,)]
    return [(a,) + m for a in range(n + 1) for m in monomials(r - 1, n - a)]


def count(r, gens, n):
    return sum(1 for m in monomials(r, n) if not any(all(g <= e for g, e in zip(h, m)) for h in gens))


CASES = [("2n + 1", 3, [(0, 2, 0)], lambda n: 2 * n + 1), ("3n + 1", 4, [(0, 2, 0, 0), (0, 1, 1, 0), (0, 0, 2, 0)],
         lambda n: 3 * n + 1), ("1", 2, [(2, 0), (1, 1)], lambda n: 1)]
VALUES = [[count(r, gens, n) for n in range(N + 1)] for _, r, gens, _ in CASES]
OFF = [[n for n in range(N + 1) if v[n] != p(n)] for v, (_, _, _, p) in zip(VALUES, CASES)]
assert OFF == [[], [], [1]] and VALUES[2] == [1, 2, 1, 1, 1, 1]

ALT = ("Three plots with n from 0 to 5 across. The dots of the first lie on the line 2n + 1, from 1 to 11. The dots of "
       "the second lie on the steeper line 3n + 1, from 1 to 16. In the third the dots lie on the level line 1, except "
       "the dot at n = 1, which has height 2 and is drawn hollow.")
COL = "accent"
SX, SY = 0.3, 0.13
NAMES = [r"\text{cone}", r"\text{twisted cubic}", r"k[x, y]/(x^2, xy)"]


@figure("a7-hsam-hilbert-plots", size=(WIDE, 2.3), panels=3, alt=ALT)
def plots(*cs):
    for c, (name, _, _, p), values, off, title in zip(cs, CASES, VALUES, OFF, NAMES):
        c.arrow((0, 0), ((N + 0.8) * SX, 0), color="muted", width=0.5)
        c.arrow((0, 0), (0, 17 * SY), color="muted", width=0.5)
        c.segment((0, p(0) * SY), (N * SX, p(N) * SY), color=tint(COL, 0.4), width=0.7)
        for n, v in enumerate(values):
            c.point((n * SX, v * SY), color=COL, hollow=n in off, r=1.8)
            c.label((n * SX, 0), str(n), pos="below", size="scriptsize")
        for v in (5, 10, 15):
            c.segment((-0.04, v * SY), (0, v * SY), color="muted", width=0.5)
            c.label((0, v * SY), str(v), pos="left", size="scriptsize", gap=4)
        c.label((N * SX, p(N) * SY), name, pos="left" if p(N) > 1 else "above", size="footnotesize", gap=7)
        c.label((N * SX / 2, -0.32), title, pos="below", size="footnotesize")
