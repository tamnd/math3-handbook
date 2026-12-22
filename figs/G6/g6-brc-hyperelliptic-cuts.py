"""G6, Chapter 2, fig:brc-hyperelliptic-cuts. Two sheets of y^2 = x^5 - 1, cut and glued.

Each copy of P^1 is drawn as a disc of radius 1 with the fifth roots of unity at radius 0.55 (the drawing shrinks the
plane of x) and infinity on the rim at angle 0. The three cuts join zeta to zeta^2, zeta^3 to zeta^4, and 1 to
infinity. The program checks that the cuts are disjoint segments, so each copy cut along them is connected. The two
edges of a cut get the letters of a pair in one copy and the same letters on the opposite edges in the other copy, so
that each edge is glued crosswise. Then V - E + F counts the genus: the spheres give 2 + 2, each cut adds a tube, and
chi = 2 + 2 - 2 * 3 = -2, genus 2.
"""

import cmath
import math

from mhb.figlib import FULL, figure

RT = [0.55 * cmath.exp(2j * math.pi * k / 5) for k in range(5)]
INF = complex(1, 0)
CUTS = [(RT[1], RT[2]), (RT[3], RT[4]), (RT[0], INF)]
LETTERS = [("a", "b"), ("c", "d"), ("e", "f")]
SHIFT = 2.7


def cross(p, q, r, s):
    def o(a, b, c):
        return ((b - a).conjugate() * (c - a)).imag
    return o(p, q, r) * o(p, q, s) < 0 and o(r, s, p) * o(r, s, q) < 0


assert not any(cross(*CUTS[i], *CUTS[j]) for i in range(3) for j in range(i))
assert len({z for c in CUTS for z in c}) == 6
assert 2 * 2 - 2 * len(CUTS) == 2 - 2 * 2

ALT = ("Two discs side by side, each standing for a copy of the Riemann sphere. In each, six branch points, five inside "
       "and infinity on the rim, are joined in pairs by three thick cuts. The two sides of each cut carry letters, a and "
       "b, c and d, e and f; in the right disc the letters of each cut are on the opposite sides.")


@figure("g6-brc-hyperelliptic-cuts", size=(FULL * 0.85, 1.6), alt=ALT)
def plot(ax):
    for copy in (0, 1):
        c0 = copy * SHIFT
        ax.circle((c0, 0), 1, color="muted", width=0.6)
        for (p, q), (s, t) in zip(CUTS, LETTERS):
            ax.segment((c0 + p.real, p.imag), (c0 + q.real, q.imag), color="accent", width=1.6)
            m, d = (p + q) / 2, q - p
            n = 1j * d / abs(d) * 0.13
            one, two = (s, t) if copy == 0 else (t, s)
            ax.label((c0 + (m + n).real, (m + n).imag), one, pos="center", size="footnotesize", math=False)
            ax.label((c0 + (m - n).real, (m - n).imag), two, pos="center", size="footnotesize", math=False)
        for z in RT + [INF]:
            ax.point((c0 + z.real, z.imag), r=1.7)
        ax.label((c0 + 1, 0), r"\infty", pos="right", size="footnotesize")
    ax.label((0, -1), "1", pos="below", size="footnotesize", math=False)
    ax.label((SHIFT, -1), "2", pos="below", size="footnotesize", math=False)
