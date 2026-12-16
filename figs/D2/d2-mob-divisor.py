"""D2, Chapter 9, fig:mob-divisor. The divisor lattice of 60 drawn as a box.

The method: the divisors of 60 are 2^a 3^b 5^c with a in {0, 1, 2} and b, c in {0, 1}. The program places 2^a 3^b 5^c
at a v2 + b v3 + c v5 for three fixed directions, so the edges that multiply by one prime are parallel. It checks
that there are 12 divisors, that the edges are the covers of divisibility (the quotient is a prime), and that there
are 8 + 6 + 6 = 20 of them.
"""

from mhb.figlib import FULL, figure, style

V = {2: (0.0, 0.8), 3: (1.15, 0.28), 5: (-0.6, 0.45)}
COLOUR = {2: "series1", 3: "series2", 5: "series3"}
EXP = [(a, b, c) for a in range(3) for b in range(2) for c in range(2)]
NUM = {e: 2 ** e[0] * 3 ** e[1] * 5 ** e[2] for e in EXP}
assert sorted(NUM.values()) == [d for d in range(1, 61) if 60 % d == 0]
STEP = {2: (1, 0, 0), 3: (0, 1, 0), 5: (0, 0, 1)}
EDGES = [(e, tuple(x + y for x, y in zip(e, STEP[p])), p) for e in EXP for p in STEP
         if tuple(x + y for x, y in zip(e, STEP[p])) in NUM]
assert len(EDGES) == 20 and sum(1 for *_, p in EDGES if p == 2) == 8
assert all(NUM[f] == p * NUM[e] for e, f, p in EDGES)

ALT = ("The twelve divisors of 60 at the corners of two cubes stacked on each other, with 1 at the bottom and 60 at "
       "the top. Vertical edges multiply by 2, edges going right multiply by 3 and edges going back to the left "
       "multiply by 5. The three kinds of edges have three different colours.")


def where(e):
    return tuple(sum(e[i] * V[p][k] for i, p in enumerate((2, 3, 5))) for k in range(2))


@figure("d2-mob-divisor", size=(FULL * 0.7, 2.6), alt=ALT)
def divisor(c):
    for e, f, p in EDGES:
        c.segment(where(e), where(f), color=COLOUR[p], width=style.CURVE, dash=style.SERIES_DASH[[2, 3, 5].index(p)])
    for e, n in NUM.items():
        c.circle(where(e), 0.15, color="ink", width=style.CTRL, fill="white")
        c.label(where(e), str(n), pos="center", size="scriptsize")
    x0, y0 = 1.55, 0.25
    for i, p in enumerate((2, 3, 5)):
        y = y0 + 0.32 * i
        c.segment((x0, y), (x0 + 0.35, y), color=COLOUR[p], width=style.CURVE, dash=style.SERIES_DASH[i])
        c.label((x0 + 0.4, y), rf"\times {p}", pos="right", size="scriptsize", color=COLOUR[p])
