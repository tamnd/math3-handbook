"""S20, Chapter 2, fig:ari-houses (01-ari-same-step.md).

Rows of 1, 2, 3 and 4 houses built from matches. A house is a square with a roof of two matches, and neighbours
share a wall. The program builds the set of matches of each row and counts them: 6, 11, 16, 21.
"""
from mhb.figlib import FULL, figure

H = 1.6   # height of the roof top


def matches(n, x0=0.0):
    s = set()
    for k in range(n):
        x = x0 + k
        s |= {((x, 0), (x + 1, 0)), ((x, 1), (x + 1, 1)), ((x, 0), (x, 1)), ((x + 1, 0), (x + 1, 1)),
              ((x, 1), (x + 0.5, H)), ((x + 0.5, H), (x + 1, 1))}
    return s


counts = [len(matches(n)) for n in range(1, 5)]
assert counts == [6, 11, 16, 21] and all(m == 5 * n + 1 for n, m in zip(range(1, 5), counts))


@figure("s20-ari-houses", size=(FULL, 1.45), alt="Four rows of houses made of matches: one house of 6 matches, two houses of 11 matches, three houses of 16 matches and four houses of 21 matches. Each new house adds 5 matches.")
def houses(c):
    x0 = 0.0
    for n, m in zip(range(1, 5), counts):
        for p, q in matches(n, x0):
            c.segment(p, q, color="accent", width=1.4)
        c.label((x0 + n / 2, -0.15), f"{m}", pos="below", size="small")
        x0 += n + 1.3
    c.text((x0 - 0.4, 0.5), "matches", pos="right", size="small")
