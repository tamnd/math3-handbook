"""Helpers for the figures of F10, Chapter 8: operators on the truth values of a presheaf topos.

For a finite poset P the truth values at p are the sieves on p, the down-sets of the elements below p, and the
restriction of a sieve S on p to q <= p is the set of the members of S below q. An operator is a family j_p of maps on
the sieves on p with j(top) = top, jj = j and j(S & R) = jS & jR at each p, natural in p. `poset_operators` finds all
of them by a search, as Section 8.3 does, and `op_of_set` gives the operator of the topology J_X of Chapter 2.

For graphs the truth values at V are 0 and 1, and at E the five sieves 1, st, s, t, 0 on E. The source of a sieve S on E
is 1 when s lies in S, and its target is 1 when t lies in S. `graph_operators` finds the four operators, and `graph_neg`
computes the negation, so that the figures can name the operators by their tables.
"""

from __future__ import annotations

from itertools import combinations, product


# ---------------------------------------------------------------------------------------------- posets
def sieves(P, leq):
    """The sieves on each p, as frozensets, from the smallest to the largest."""
    out = {}
    for p in P:
        down = [q for q in P if leq(q, p)]
        out[p] = [frozenset(S) for k in range(len(down) + 1) for S in combinations(down, k)
                  if all(y in S for x in S for y in down if leq(y, x))]
    return out


def restrict(S, q, leq):
    return frozenset(x for x in S if leq(x, q))


def top(P, leq, p):
    return frozenset(q for q in P if leq(q, p))


def _local(sv, tp):
    """The maps on the sieves at one stage that satisfy the three rules there."""
    out = []
    for img in product(sv, repeat=len(sv)):
        j = dict(zip(sv, img))
        if j[tp] != tp:
            continue
        if any(j[j[S]] != j[S] for S in sv):
            continue
        if any(j[S & R] != j[S] & j[R] for S in sv for R in sv):
            continue
        out.append(j)
    return out


def is_natural(P, leq, sv, j) -> bool:
    return all(j[q][restrict(S, q, leq)] == restrict(j[p][S], q, leq)
               for p in P for q in P if leq(q, p) for S in sv[p])


def poset_operators(P, leq):
    """All operators on the presheaves on the finite poset P, as dicts p -> (dict sieve -> sieve)."""
    sv = sieves(P, leq)
    local = [_local(sv[p], top(P, leq, p)) for p in P]
    out = []
    for choice in product(*local):
        j = dict(zip(P, choice))
        if is_natural(P, leq, sv, j):
            out.append(j)
    return out


def op_of_set(P, leq, X):
    """The operator of J_X: q lies in j_p(S) when S restricted to q contains each element of X below q."""
    sv = sieves(P, leq)
    return {p: {S: frozenset(q for q in P if leq(q, p) and all(x in S for x in X if leq(x, q))) for S in sv[p]}
            for p in P}


def same(P, j, k) -> bool:
    return all(j[p] == k[p] for p in P)


def meet(P, j, k):
    return {p: {S: j[p][S] & k[p][S] for S in j[p]} for p in P}


def implies_op(P, leq, u):
    """u => -: at p, the elements q <= p such that each element of u below q lies in S."""
    sv = sieves(P, leq)
    return {p: {S: frozenset(q for q in P if leq(q, p) and all(x in S for x in u if leq(x, q))) for S in sv[p]}
            for p in P}


def or_op(P, leq, u):
    """u v -: at p, the union of S with the elements of u below p."""
    sv = sieves(P, leq)
    return {p: {S: S | frozenset(x for x in u if leq(x, p)) for S in sv[p]} for p in P}


# ---------------------------------------------------------------------------------------------- graphs
EDGES = ("1", "st", "s", "t", "0")
SIEVE = {"1": frozenset("1st"), "st": frozenset("st"), "s": frozenset("s"), "t": frozenset("t"), "0": frozenset()}
NAME = {v: k for k, v in SIEVE.items()}


def src(e) -> int:
    return int("s" in SIEVE[e])


def tgt(e) -> int:
    return int("t" in SIEVE[e])


def graph_operators():
    """All operators on the truth values of graphs, as pairs (jV, jE) of dicts."""
    out = []
    for iv in product((0, 1), repeat=2):
        jv = dict(zip((0, 1), iv))
        if jv[1] != 1 or any(jv[jv[x]] != jv[x] for x in (0, 1)):
            continue
        if any(jv[x & y] != jv[x] & jv[y] for x in (0, 1) for y in (0, 1)):
            continue
        for ie in product(EDGES, repeat=5):
            je = dict(zip(EDGES, ie))
            if je["1"] != "1" or any(je[je[e]] != je[e] for e in EDGES):
                continue
            if any(je[NAME[SIEVE[e] & SIEVE[f]]] != NAME[SIEVE[je[e]] & SIEVE[je[f]]] for e in EDGES for f in EDGES):
                continue
            if any(jv[src(e)] != src(je[e]) or jv[tgt(e)] != tgt(je[e]) for e in EDGES):
                continue
            out.append((jv, je))
    return out


def graph_neg():
    """The negation on the truth values of graphs: at E, f lies in the negation of S when f*S is empty."""
    nv = {0: 1, 1: 0}
    ne = {}
    for e in EDGES:
        S = SIEVE[e]
        R = set()
        if "s" not in S:
            R.add("s")
        if "t" not in S:
            R.add("t")
        if not S:
            R.add("1")
        ne[e] = NAME[frozenset(R)]
    return nv, ne


def compose(a, b):
    """The composite a after b of two maps (jV, jE)."""
    return ({x: a[0][b[0][x]] for x in (0, 1)}, {e: a[1][b[1][e]] for e in EDGES})


def edge_value(g_edges, verts, edges, i):
    """The truth value at E of the edge i of a graph for the subgraph (verts, edges)."""
    a, b = g_edges[i]
    S = set()
    if i in edges:
        S.add("1")
    if a in verts:
        S.add("s")
    if b in verts:
        S.add("t")
    return NAME[frozenset(S)]


def closure(g_edges, n, verts, edges, op):
    """The closure of a subgraph for the operator op = (jV, jE): the elements whose value goes to the top."""
    jv, je = op
    cv = frozenset(v for v in range(n) if jv[int(v in verts)] == 1)
    ce = frozenset(i for i in range(len(g_edges)) if je[edge_value(g_edges, verts, edges, i)] == "1")
    return cv, ce
