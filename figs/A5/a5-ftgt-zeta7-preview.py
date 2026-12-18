"""A5, Chapter 6, fig:ftgt-zeta7-preview. The subgroups of (Z/7)^x and the subfields of Q(zeta_7).

Gal(Q(zeta)/Q) = (Z/7)^x, cyclic of order 6 with generator 3. Its subgroups are {1}, {1, 6}, {1, 2, 4} and the whole
group. Their fixed fields are Q(zeta), Q(zeta + zeta^-1) of degree 3, Q(sqrt(-7)) of degree 2 and Q. The program
checks the subgroups of the cyclic group and the two periods: zeta + zeta^6 = 2 cos(2 pi/7), a root of
x^3 + x^2 - 2x - 1, and zeta + zeta^2 + zeta^4 = (-1 + sqrt(-7))/2.
"""

import cmath
import math

from mhb.figlib import figure

U = [1, 2, 3, 4, 5, 6]
subs = {frozenset(pow(g, j, 7) for j in range(6)) for g in U}
assert sorted(len(s) for s in subs) == [1, 2, 3, 6]
z = cmath.exp(2j * math.pi / 7)
c3 = z + z ** 6
assert abs(c3 ** 3 + c3 ** 2 - 2 * c3 - 1) < 1e-12
assert abs(z + z ** 2 + z ** 4 - (-1 + cmath.sqrt(-7)) / 2) < 1e-12

ALT = ("Two diamonds side by side. Left, the subgroups of the unit group mod 7: the trivial group at the top, the "
       "subgroups {1, 6} of order 2 and {1, 2, 4} of order 3 in the middle, the whole group at the bottom. Right, "
       "the fields: Q of zeta at the top, Q of zeta plus zeta inverse of degree 3 and Q of root minus 7 of degree "
       "2 in the middle, Q at the bottom. Edges are marked 2 or 3, and the arrow between the diamonds marks the "
       "correspondence.")

H = 0.17
GROUPS = {"t": r"\{1\}", "l": r"\{1, 6\}", "r": r"\{1, 2, 4\}", "b": r"(\mathbb{Z}/7)^\times"}
FIELDS = {"t": r"\mathbb{Q}(\zeta)", "l": r"\mathbb{Q}(\zeta + \zeta^{-1})", "r": r"\mathbb{Q}(\sqrt{-7})",
          "b": r"\mathbb{Q}"}
# (lower, upper, label): the index of the lower group in the upper one, or the degree of the upper field
EDGES = [("b", "l", "3"), ("b", "r", "2"), ("l", "t", "2"), ("r", "t", "3")]


def draw(c, x0, names):
    pos = {"t": (x0, 2), "l": (x0 - 0.62, 1), "r": (x0 + 0.62, 1), "b": (x0, 0)}
    for lo, hi, lab in EDGES:
        (a, b), (p, q) = pos[lo], pos[hi]
        c.segment((a + 0.1 * (p - a), b + H), (p - 0.1 * (p - a), q - H), color="muted", width=0.6)
        c.label(((a + p) / 2, (b + q) / 2), lab, pos="center", size="scriptsize", color="muted", halo=True)
    for k, p in pos.items():
        c.label(p, names[k], pos="center", size="footnotesize")


@figure("a5-ftgt-zeta7-preview", size=(5.3, 2.2), alt=ALT)
def preview(c):
    draw(c, -1.55, GROUPS)
    draw(c, 1.55, FIELDS)
    c.arrow((-0.45, 1.0), (0.45, 1.0), color="accent", both=True)
