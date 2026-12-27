"""C7, Chapter 1, fig:gopt-self-reduction. The 28 calls of the self-reduction for the pairs of the eight towns.

The program computes the distances of the towns, runs the self-reduction with a complete search over the 105 pairings
as the routine for the optimal value, and draws the answer of each call. It checks that the four raises that go back are
AH, BE, CF and DG."""

from itertools import combinations

from mhb.figlib import FULL, figure

ROAD = {"BE": 4, "BH": 4, "DE": 4, "DG": 4, "EH": 4, "AB": 5, "AH": 5, "BC": 5, "CD": 5, "CF": 5, "AC": 6, "FG": 6}
V = "ABCDEFGH"
D = {(u, v): 0 if u == v else ROAD.get(u + v, ROAD.get(v + u, 99)) for u in V for v in V}
for k in V:
    for u in V:
        for v in V:
            D[u, v] = min(D[u, v], D[u, k] + D[k, v])


def pairings(rest):
    if not rest:
        yield ()
        return
    for u in rest[1:]:
        for p in pairings(rest[1:].replace(u, "")):
            yield (rest[0] + u,) + p


ALL = list(pairings(V))
assert len(ALL) == 105
opt = lambda cost: min(sum(cost[p] for p in P) for P in ALL)
cost = {u + v: D[u, v] for u, v in combinations(V, 2)}
best = opt(cost)
answers = []
for e in cost:
    cost[e] += 1
    answers.append((e, opt(cost)))
    if answers[-1][1] > best:
        cost[e] -= 1
BACK = [e for e, z in answers if z == 19]
assert best == 18 and len(answers) == 28 and {z for _, z in answers} == {18, 19}
assert BACK == ["AH", "BE", "CF", "DG"]

ALT = ("A chart with 28 columns, one for each pair of towns in alphabetical order from AB to GH, and two rows for the "
       "answers 18 and 19. The columns AH, BE, CF and DG have a filled square in the row 19. All other columns have a "
       "dot in the row 18.")


@figure("c7-gopt-self-reduction", size=(FULL, 1.1), alt=ALT)
def self_reduction(c):
    c.view(-1.9, 28.2, -2.1, 3.1)
    for y, z in ((0, "18"), (2, "19")):
        c.segment((-0.6, y), (27.6, y), color="light", width=0.5)
        c.label((-0.8, y), z, pos="left", size="footnotesize")
    for i, (e, z) in enumerate(answers):
        if z == 19:
            h = 0.3
            c.segment((i, 0), (i, 2), color="accent", width=0.5, dash="dotted")
            c.polygon([(i - h, 2 - h), (i + h, 2 - h), (i + h, 2 + h), (i - h, 2 + h)], fill="accent", color="accent",
                      width=0.4)
        else:
            c.point((i, 0), r=1.8)
        c.label((i, -1.3), r"\mathrm{" + e + "}", pos="center", size="tiny", color="accent" if z == 19 else "ink")
