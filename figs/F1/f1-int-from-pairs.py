"""F1, Chapter 6, fig:int-from-pairs. The integers from pairs of natural numbers: each diagonal line is one class.

The dots are the pairs (a, b) with 0 <= a, b <= 5. Two pairs are equivalent when a + d = b + c, that is, when they lie
on the same line a - b = k. Each line is labelled with its k; the class of (3, 1), the integer 2, is in the accent. The
method: the program groups the dots by the relation itself and checks that each group is the set of dots with one
value of a - b.
"""

from mhb.figlib import figure, style

N = 5
PTS = [(a, b) for a in range(N + 1) for b in range(N + 1)]


def rel(p, q):
    return p[0] + q[1] == p[1] + q[0]


GROUPS = {}
for p in PTS:
    GROUPS.setdefault(next(q for q in PTS if rel(p, q)), []).append(p)
for g in GROUPS.values():
    assert len({a - b for a, b in g}) == 1
assert len(GROUPS) == 2 * N + 1
CLASS = [p for p in PTS if rel(p, (3, 1))]

S = 0.42
ALT = ("A grid of dots (a, b) for a and b from 0 to 5, with a to the right and b upwards. Dashed lines join the dots "
       "with the same difference a - b, and each line carries its difference, from -2 to 2. The line through (2, 0), "
       "(3, 1), (4, 2) and (5, 3) is in colour and marked 2.")


@figure("f1-int-from-pairs", size=(2.9, 2.8), alt=ALT)
def pairs(c):
    c.axes(0, (N + 0.6) * S, 0, (N + 0.6) * S, xlabel="a", ylabel="b", xticks=[], yticks=[])
    for k in range(-2, 3):
        a0, b0 = max(k, 0), max(-k, 0)
        a1, b1 = N - max(-k, 0), N - max(k, 0)
        col = "accent" if k == 2 else "muted"
        c.segment((a0 * S, b0 * S), (a1 * S, b1 * S), color=col, dash="solid" if k == 2 else "dashed",
                  width=style.CURVE if k == 2 else style.CTRL)
        c.label((a1 * S, b1 * S), str(k), pos="above right", color=col, size="footnotesize")
    for a, b in PTS:
        c.point((a * S, b * S), color="accent" if (a, b) in CLASS else "ink", r=1.7 if (a, b) in CLASS else 1.3)
    for t in range(N + 1):
        c.label((t * S, 0), str(t), pos="below", size="footnotesize")
        if t:
            c.label((0, t * S), str(t), pos="left", size="footnotesize")
