"""G6, Chapter 2, fig:brc-hurwitz-values. The values of A = 1 - (1/m1 + 1/m2 + 1/m3) in (0, 1/6].

The program lists, with exact fractions, the triples 2 <= m1 <= m2 <= m3 <= 400 with 0 < A <= 1/6, and plots each
value with m3 <= 36 as a tick on a line from 0 to 1/6. For m1 = 2, m2 = 3 the values 1/6 - 1/m3 pile up at 1/6; those
with m3 > 36 fill the shaded band from 1/6 - 1/36 to 1/6, and the other triples all have m3 <= 12. The ticks drawn lie at
least 1/1428 apart, about 1.2 pt. It checks that the three least values are 1/42 at (2, 3, 7), 1/24 at (2, 3, 8)
and 1/20 at (2, 4, 5), that the least with m1 = 3 is 1/12 at (3, 3, 4), and that no triple with m1 >= 4 gives a value
in (0, 1/6].
"""

from fractions import Fraction as Fr

from mhb.figlib import FULL, figure

N = 400
VALS = {}
for m1 in range(2, 8):                             # A grows with each m_i, so the loops stop once A > 1/6
    for m2 in range(m1, N + 1):
        if 1 - (Fr(1, m1) + Fr(2, m2)) > Fr(1, 6):
            break
        for m3 in range(m2, N + 1):
            a = 1 - (Fr(1, m1) + Fr(1, m2) + Fr(1, m3))
            if a > Fr(1, 6):
                break
            if a > 0:
                VALS.setdefault(a, []).append((m1, m2, m3))
LEAST = sorted(VALS)[:3]
assert LEAST == [Fr(1, 42), Fr(1, 24), Fr(1, 20)]
assert [VALS[a] for a in LEAST] == [[(2, 3, 7)], [(2, 3, 8)], [(2, 4, 5)]]
assert min(a for a, ts in VALS.items() if any(t[0] == 3 for t in ts)) == Fr(1, 12)
assert all(t[0] <= 3 for ts in VALS.values() for t in ts)
M = 36
assert all(t[2] <= 12 for ts in VALS.values() for t in ts if t[:2] != (2, 3))
DRAWN = sorted(a for a, ts in VALS.items() if any(t[2] <= M for t in ts))
assert min(b - a for a, b in zip(DRAWN, DRAWN[1:])) >= Fr(1, 1428)
assert all(a > Fr(1, 6) - Fr(1, M) for a in VALS if a not in DRAWN)                  # the rest lie in the band
SCALE = 30.0                                       # units of the drawing for one unit of A
MARKED = [(Fr(1, 42), "(2,3,7)"), (Fr(1, 24), "(2,3,8)"), (Fr(1, 20), "(2,4,5)"), (Fr(1, 12), "(3,3,4)")]

ALT = ("A horizontal line from zero to one sixth with a short tick at each value of A with m3 at most 36. The ticks "
       "are sparse near zero and crowd together towards one sixth, and a shaded band before one sixth holds the rest. "
       "The four values one over forty two, one over twenty four, one over twenty and one twelfth are labelled with "
       "their triples.")


@figure("g6-brc-hurwitz-values", size=(FULL * 0.8, 1.05), alt=ALT)
def plot(ax):
    ax.segment((0, 0), (SCALE / 6, 0), width=0.7)
    for x, lab in ((0, "0"), (SCALE / 6, r"\tfrac{1}{6}")):
        ax.tick((x, 0), (0, 1), length=5)
        ax.label((x, 0), lab, pos="below", size="footnotesize", gap=3)
    x0 = SCALE * float(Fr(1, 6) - Fr(1, M))
    ax.region([(x0, 0), (SCALE / 6, 0), (SCALE / 6, 0.14), (x0, 0.14)])
    for a in DRAWN:
        ax.segment((SCALE * float(a), 0), (SCALE * float(a), 0.14), color="accent", width=0.4)
    for i, (a, trip) in enumerate(MARKED):
        x = SCALE * float(a)
        up = i % 2 == 0
        ax.segment((x, 0), (x, 0.32 if up else -0.32), color="accent", width=0.9)
        ax.label((x, 0.32 if up else -0.32), rf"\tfrac{{1}}{{{a.denominator}}}\ {trip}", pos="above" if up else "below",
                 size="footnotesize")
