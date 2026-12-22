"""A7, Chapter 3, fig:nart-lattice-z12. The lattice of ideals of Z/12.

The ideals of Z/12 are the (d) for the divisors d of 12, and (d) lies in (e) when e divides d. The program builds the
lattice from the residues, checks that it has six ideals, and that it has exactly three maximal chains, each of
length 3, matching 12 = 2 * 2 * 3.
"""

from mhb.figlib import WIDE, figure, tint

DIVS = [1, 2, 3, 4, 6, 12]
IDEAL = {d: frozenset(d * t % 12 for t in range(12)) for d in DIVS}
assert len(set(IDEAL.values())) == 6
COVER = [(d, e) for d in DIVS for e in DIVS
         if IDEAL[d] < IDEAL[e] and not any(IDEAL[d] < IDEAL[f] < IDEAL[e] for f in DIVS)]


def chains(d):
    """The maximal chains from (d) up to (1), as lists of generators."""
    if d == 1:
        return [[1]]
    return [[d] + ch for (a, e) in COVER if a == d for ch in chains(e)]


CH = chains(12)
assert len(CH) == 3 and all(len(ch) == 4 for ch in CH)
assert sorted(COVER) == [(2, 1), (3, 1), (4, 2), (6, 2), (6, 3), (12, 4), (12, 6)]

ALT = ("A diagram of six dots. At the top (1); below it (2) on the left and (3) on the right; below those (4) on the "
       "left and (6) on the right; at the bottom (0) = (12). Lines join (1) to (2) and (3), (2) to (4) and (6), (3) to "
       "(6), and (4) and (6) to (0). The two maximal ideals (2) and (3) are shaded.")

COL = "accent"
POS = {1: (1.0, 2.1), 2: (0.4, 1.4), 3: (1.6, 1.4), 4: (0.4, 0.7), 6: (1.6, 0.7), 12: (1.0, 0.0)}
NAME = {d: f"({d})" for d in DIVS} | {12: "(0)"}


@figure("a7-nart-lattice-z12", size=(WIDE * 0.55, 2.5), alt=ALT)
def lattice(c):
    for d, e in COVER:
        c.segment(POS[d], POS[e], color=tint(COL, 0.5), width=0.7)
    for d, p in POS.items():
        side = "left" if p[0] < 1.0 else ("right" if p[0] > 1.0 else ("above" if d == 1 else "below"))
        c.point(p, NAME[d], pos=side, color=COL, hollow=d not in (2, 3))
