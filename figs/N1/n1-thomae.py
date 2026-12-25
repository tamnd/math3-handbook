"""N1, Chapter 5, fig:cont-thomae. Thomae's function, the popcorn graph.

T(p/q) = 1/q for a fraction p/q in lowest terms with q >= 1, and T(x) = 0 for irrational x, on [0, 1]. The dots are
the points (p/q, 1/q) for q <= 40. Above the dashed level epsilon = 1/5 there are only finitely many dots, those with q
< 5, which is why T is continuous at each irrational. The program checks the count of dots with 1/q > 1/5 (the
fractions with denominator at most 4 in [0, 1]: 0, 1, 1/2, 1/3, 2/3, 1/4, 3/4).
"""

from fractions import Fraction

from mhb.figlib import WIDE, figure, style

Q = 40
PTS = sorted({Fraction(p, q) for q in range(1, Q + 1) for p in range(0, q + 1)})
EPS = 0.2
assert sum(1 for r in PTS if 1 / r.denominator > EPS) == 7


@figure("n1-thomae", size=(WIDE, 2.4), aspect="auto", alt="Dots that form a pattern like popcorn: one dot at height 1 at each end, one at height one half in the middle, two at height one third, two at height one quarter, and many small dots below them, crowding toward the x-axis. A dashed line at the height epsilon has only the seven large dots above it.")
def thomae(c):
    c.axes(0, 1.05, 0, 1.1, xlabel="x", ylabel="y", xticks=[0.25, 0.5, 0.75, 1],
           xticklabels=[r"$\tfrac14$", r"$\tfrac12$", r"$\tfrac34$", "1"], yticks=[EPS, 0.5, 1],
           yticklabels=[r"$\varepsilon$", r"$\tfrac12$", "1"])
    c.segment((0, EPS), (1.05, EPS), color="muted", width=style.CTRL, dash="dashed")
    for r in PTS:
        q = r.denominator
        c.point((float(r), 1 / q), color="accent", r=1.6 if q <= 4 else 0.7)
