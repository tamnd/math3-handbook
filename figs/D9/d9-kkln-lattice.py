"""D9, Chapter 7, fig:kkln-lattice. The 16 subsets of {1, 2, 3, 4} in rows by size, cut into the three classes of
the proof of thm:kkln-friedgut for J = {1, 2} and k = 2: the sets inside J, the sets of at most k elements that
leave J, and the sets of more than k elements.

The program checks that the three classes have 4, 7 and 5 sets, that each set lies in exactly one class, and the
weights of the caption for the function of the worked example of Section 7.5: 10/16 inside J, 4/16 on the small
sets that leave J and 2/16 on the large sets. The coefficients come from a Walsh-Hadamard transform.
"""

from fractions import Fraction
from itertools import combinations

from mhb.figlib import figure, style, tint

N, J, K = 4, frozenset({1, 2}), 2
ROWS = [[frozenset(c) for c in combinations(range(1, N + 1), k)] for k in range(N + 1)]
SETS = [s for r in ROWS for s in r]
EDGES = [(a, b) for a in SETS for b in SETS if a < b and len(b) == len(a) + 1]


def kind(s):
    if s <= J:
        return 0
    return 1 if len(s) <= K else 2


assert [sum(1 for s in SETS if kind(s) == t) for t in range(3)] == [4, 7, 5]


def f(x):
    b = [None] + [1 - 2 * (x >> (i - 1) & 1) for i in range(1, N + 1)]
    if b[1] == 1:
        return 1 if b[2] + b[3] + b[4] > 0 else -1
    return b[2]


def coef(s):
    tot = 0
    for x in range(1 << N):
        chi = 1
        for i in s:
            chi *= 1 - 2 * (x >> (i - 1) & 1)
        tot += f(x) * chi
    return Fraction(tot, 1 << N)


W = [sum(coef(s) ** 2 for s in SETS if kind(s) == t) for t in range(3)]
assert W == [Fraction(10, 16), Fraction(4, 16), Fraction(2, 16)]

DX, DY, H = 0.8, 0.7, 0.26
WID = [0.34, 0.36, 0.52, 0.66, 0.8]
POS = {s: ((j - (len(r) - 1) / 2) * DX, k * DY) for k, r in enumerate(ROWS) for j, s in enumerate(r)}
assert all(DX - WID[k] > 0.1 for k in range(N + 1) if len(ROWS[k]) > 1)
STYLE = [("series1", tint("series1", 0.75)), ("series2", tint("series2", 0.75)), ("muted", "white")]


def name(s):
    return r"\emptyset" if not s else r"\{" + ",".join(str(i) for i in sorted(s)) + r"\}"


ALT = ("Sixteen boxes in five rows of 1, 4, 6, 4 and 1 boxes, joined by thin lines from each set to the sets with "
       "one more element. The four subsets of 1, 2 are shaded in the first color. The seven sets of at most two "
       "elements that contain 3 or 4 are shaded in the second color. The five sets of three or four elements, in "
       "the two top rows, are white.")


@figure("d9-kkln-lattice", size=(4.25, 2.6), alt=ALT)
def lattice(c):
    for a, b in EDGES:
        (xa, ya), (xb, yb) = POS[a], POS[b]
        c.segment((xa, ya + H / 2), (xb, yb - H / 2), color="muted", width=style.CONSTR)
    for s in SETS:
        x, y = POS[s]
        w = WID[len(s)]
        color, fill = STYLE[kind(s)]
        c.rounded_rect(x - w / 2, y - H / 2, x + w / 2, y + H / 2, 0.06, color=color, fill=fill, width=style.CONSTR)
        c.label((x, y), name(s), pos="center", size="footnotesize")
