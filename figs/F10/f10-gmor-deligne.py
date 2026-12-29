"""F10, Chapter 7, fig:gmor-deligne. The construction of one point in the proof of Deligne's theorem.

A schematic picture. Row k is round k: a chain of good pairs (A_{k,i}, x) indexed by a well-order, which removes the
defects of the elements present at the start of the round. Its colimit, the last dot of the row, starts the next row
as A_{k+1}. The stages are ordered by (round, place in the round). The program checks that each drawn map goes from an earlier stage to a
later one and that the element x is marked at each stage.
"""

from mhb.figlib import FULL, figure

ROUNDS = 3
STEPS = 4                                      # stages drawn in each row, the last one is the colimit of the row
STAGES = [(k, i) for k in range(ROUNDS) for i in range(STEPS)]
MAPS = [((k, i), (k, i + 1)) for k in range(ROUNDS) for i in range(STEPS - 1)] + \
       [((k, STEPS - 1), (k + 1, 0)) for k in range(ROUNDS - 1)]
MARKED = set(STAGES)
assert all(s < t for s, t in MAPS)                         # lexicographic order of (round, place)
assert all(s in MARKED for s in STAGES) and {k for k, _ in MARKED} == set(range(ROUNDS))

ALT = ("Three rows of four dots each. In each row arrows go from left to right, and the last dot of a row is joined "
       "by a slanted arrow to the first dot of the next row. Each dot carries a small mark x. On the right a large "
       "dot A omega receives dashed arrows from the ends of all rows.")


def pos(k, i):
    return (1.6 * i, -1.0 * k)


@figure("f10-gmor-deligne", size=(FULL * 0.85, 2.2), alt=ALT)
def deligne(c):
    c.view(-1.2, 8.4, -2.6, 0.6)
    for k, i in STAGES:
        last = i == STEPS - 1
        lab = f"A_{{{k}}}" if i == 0 else None
        c.point(pos(k, i), color="accent" if last else "ink", label=lab, pos="above left" if i == 0 else "above",
                gap=4, size="footnotesize")
        c.label(pos(k, i), "x", pos="below", size="scriptsize", color="accent", gap=4)
    for s, t in MAPS:
        p, q = pos(*s), pos(*t)
        if s[0] == t[0]:
            c.arrow((p[0] + 0.18, p[1]), (q[0] - 0.18, q[1]), color="muted")
        else:
            c.arrow((p[0] - 0.15, p[1] - 0.12), (q[0] + 0.2, q[1] + 0.12), color="muted", dash="dashed")
    w = (7.2, -1.0)
    c.point(w, label="A_\\omega", pos="right", color="accent", r=2.4, gap=4)
    for k in range(ROUNDS):
        p = pos(k, STEPS - 1)
        c.arrow((p[0] + 0.2, p[1]), (w[0] - 0.25, w[1] + 0.1 * (1 - k)), color="accent", dash="dashed", width=0.6)
    for k in range(ROUNDS):
        c.text((-0.9, -1.0 * k), f"round {k}", pos="left", size="scriptsize")
