"""The preferences of D1, Chapter 12, shared by fig:gale-shapley-rounds and fig:stable-blocking.

Three proposers A, B, C and three receivers 1, 2, 3, each with a list from best to worst. In rounds, every free
proposer proposes to the best receiver it has not tried, and every receiver holds the best proposal it has and
rejects the others. The rounds end with A2, B1, C3, a stable matching.
"""

PROP = {"A": ["1", "2", "3"], "B": ["1", "3", "2"], "C": ["2", "3", "1"]}
RECV = {"1": ["B", "A", "C"], "2": ["A", "C", "B"], "3": ["C", "B", "A"]}
P = list(PROP)
R = list(RECV)
POS = {**{p: (0.0, -0.6 * i) for i, p in enumerate(P)}, **{r: (1.5, -0.6 * i) for i, r in enumerate(R)}}


def rounds():
    """The list of rounds; each round is a list of (proposer, receiver, held) and the matching after it."""
    nxt = {p: 0 for p in P}
    held = {}
    out = []
    while len(held) < len(P):
        free = [p for p in P if p not in held.values()]
        props = [(p, PROP[p][nxt[p]]) for p in free]
        for p in free:
            nxt[p] += 1
        for r in R:
            cands = [p for p, s in props if s == r] + ([held[r]] if r in held else [])
            if cands:
                held[r] = min(cands, key=RECV[r].index)
        out.append(([(p, r, held[r] == p) for p, r in props], dict(held)))
    return out


def blocking(match):
    """The pairs (p, r) that prefer each other to their partners in the perfect matching match (p -> r)."""
    holder = {r: p for p, r in match.items()}
    return [(p, r) for p in P for r in R if PROP[p].index(r) < PROP[p].index(match[p])
            and RECV[r].index(p) < RECV[r].index(holder[r])]


RUN = rounds()
FINAL = {p: r for r, p in RUN[-1][1].items()}
assert len(RUN) == 3 and FINAL == {"A": "2", "B": "1", "C": "3"} and blocking(FINAL) == []
