"""G1, Chapter 1, fig:tsp-fourteen. Kuratowski's set A = (0, 1) u (1, 2) u {3} u ([4, 5] n Q) and the fourteen sets that
closure and complement make from it.

The method: every set in the orbit is a union of atoms of the line: the points 0, 1, ..., 5, the open intervals between
them, the two rays, and the rational and the irrational points of (4, 5). The closure of a union of atoms is the union of
the closures of the atoms: an interval or a ray gains its end points, and either half of (4, 5) gains the other half and
the points 4 and 5. The program applies closure c and complement k in the two chains of thm:tsp-fourteen, from A and
from kA, checks that the 14 sets are distinct, that a breadth-first search under c and k finds no other set, and that
c fixes the last set of each chain (both are closures). Each row draws one set on the line: a solid bar for an interval,
a dotted bar for the rational points of (4, 5), a dashed bar for the irrational points, a solid bar when both halves
of (4, 5) are in the set, and dots for points, hollow when
the point is missing.
"""

from mhb.figlib import FULL, figure

PTS = [0, 1, 2, 3, 4, 5]
IV = [("ray-", None, 0), ("iv", 0, 1), ("iv", 1, 2), ("iv", 2, 3), ("iv", 3, 4), ("Q", 4, 5), ("I", 4, 5),
      ("ray+", 5, None)]
ATOMS = [("pt", p) for p in PTS] + IV
ALL = frozenset(ATOMS)


def cl_atom(a):
    if a[0] == "pt":
        return {a}
    kind, lo, hi = a
    ends = {("pt", e) for e in (lo, hi) if e is not None}
    if kind in ("Q", "I"):
        return {("Q", 4, 5), ("I", 4, 5)} | ends
    return {a} | ends


def c(s):
    return frozenset().union(*[cl_atom(a) for a in s]) if s else frozenset()


def k(s):
    return ALL - s


A = frozenset({("iv", 0, 1), ("iv", 1, 2), ("pt", 3), ("pt", 4), ("pt", 5), ("Q", 4, 5)})


def chain(s, first):
    out, ops = [s], []
    op = first
    for _ in range(6):
        s = (c if op == "c" else k)(s)
        out.append(s)
        ops.append(op)
        op = "k" if op == "c" else "c"
    return out, ops


ROW1, OPS1 = chain(A, "c")
ROW2, OPS2 = chain(k(A), "c")
NAMES1 = ["A", "cA", "kcA", "ckcA", "kckcA", "ckckcA", "kckckcA"]
NAMES2 = ["kA", "ckA", "kckA", "ckckA", "kckckA", "ckckckA", "kckckckA"]
assert len(set(ROW1 + ROW2)) == 14
assert c(ROW1[6]) == ROW1[3] and c(ROW2[6]) == ROW2[3]
seen, queue = {A}, [A]
for s in queue:
    for t in (c(s), k(s)):
        if t not in seen:
            seen.add(t)
            queue.append(t)
assert seen == set(ROW1 + ROW2)

ALT = ("Fourteen short copies of the line from 0 to 5, in two columns of seven. Each copy shows one set of the orbit "
       "of Kuratowski's set A with bars for intervals, a dotted bar for the rational points of (4, 5), a dashed bar "
       "for the irrational points, a solid bar when the set has both, and filled or hollow dots for points that are in or out of the set. The left "
       "column starts with A and the right column with its complement. Going down a column, the operations "
       "alternate: closure, complement, closure, and so on, as the words on the left of each line say.")


def draw_set(cv, s, ox, y):
    x = lambda t: ox + t  # noqa: E731
    cv.segment((x(-0.7), y), (x(5.7), y), color="light", width=0.5)
    for a in IV:
        if a not in s:
            continue
        kind, lo, hi = a
        lo = -0.7 if lo is None else lo
        hi = 5.7 if hi is None else hi
        both = ("Q", 4, 5) in s and ("I", 4, 5) in s
        if kind == "I" and both:
            continue
        dash = "solid" if both else {"Q": "dotted", "I": "dashed"}.get(kind, "solid")
        cv.segment((x(lo), y), (x(hi), y), color="accent", width=1.6, dash=dash)
    for p in PTS:
        inside = ("pt", p) in s
        near = any(a in s for a in IV if p in (a[1], a[2]))
        if inside or near:
            cv.point((x(p), y), color="accent", hollow=not inside, r=1.5)


@figure("g1-tsp-fourteen", size=(FULL, 3.3), alt=ALT)
def fourteen(cv):
    for col, (row, names) in enumerate([(ROW1, NAMES1), (ROW2, NAMES2)]):
        ox = 2.0 + 9.2 * col
        for i, (s, name) in enumerate(zip(row, names)):
            y = -1.0 * i
            cv.label((ox - 1.0, y), name, pos="left")
            draw_set(cv, s, ox, y)
    for col in range(2):
        ox = 2.0 + 9.2 * col
        for t in PTS:
            cv.label((ox + t, -6.0), str(t), pos="below", size="footnotesize", gap=4)
