"""A14, Chapter 9, fig:jns-hs. The six members of HS(N5) up to isomorphism: the chains with 1, 2, 3 and 4 elements,
2 x 2 and N5, with the subdirectly irreducible ones, 2 and N5, in color. Checked: a search over the sublattices of
N5 and their congruences finds exactly these six quotients up to isomorphism, and exactly 2 and N5 among them have a
least congruence above the diagonal."""

from itertools import combinations, product

from mhb.figlib import figure

N5 = {"0": [], "a": ["0"], "b": ["a"], "c": ["0"], "1": ["b", "c"]}
LE = {(x, x) for x in N5} | {(y, x) for x in N5 for y in N5[x]}
while True:
    new = LE | {(x, z) for (x, y) in LE for (y2, z) in LE if y == y2}
    if new == LE:
        break
    LE = new


def join(x, y):
    ups = [z for z in N5 if (x, z) in LE and (y, z) in LE]
    return next(z for z in ups if all((z, w) in LE for w in ups))


def meet(x, y):
    downs = [z for z in N5 if (z, x) in LE and (z, y) in LE]
    return next(z for z in downs if all((w, z) in LE for w in downs))


def partitions(xs):
    if not xs:
        yield []
        return
    first, rest = xs[0], xs[1:]
    for p in partitions(rest):
        yield [[first]] + p
        for i in range(len(p)):
            yield p[:i] + [[first] + p[i]] + p[i + 1:]


def congruences(xs):
    out = []
    for p in partitions(list(xs)):
        cls = {x: frozenset(b) for b in p for x in b}
        if all(cls[join(x, z)] == cls[join(y, z)] and cls[meet(x, z)] == cls[meet(y, z)]
               for x in xs for y in cls[x] for z in xs):
            out.append(cls)
    return out


def shape(xs, cls):
    """The quotient order, as a canonical form: the sorted list of (down-set size, up-set size) of its classes, and
    its number of covers. This tells apart the lattices with at most five elements."""
    blocks = set(cls[x] for x in xs)
    le = {(s, t) for s in blocks for t in blocks if cls[meet(next(iter(s)), next(iter(t)))] == s}
    covers = sum(1 for (s, t) in le if s != t and not any((s, u) in le and (u, t) in le and u not in (s, t)
                                                         for u in blocks))
    return tuple(sorted((sum((u, s) in le for u in blocks), sum((s, u) in le for u in blocks)) for s in blocks)), covers


found = {}
for k in range(1, 6):
    for sub in combinations(N5, k):
        if all(join(x, y) in sub and meet(x, y) in sub for x, y in product(sub, repeat=2)):
            for cls in congruences(sub):
                found.setdefault(shape(sub, cls), (sub, cls))
assert len(found) == 6


def si(sub, cls):
    """Is the quotient subdirectly irreducible? Its congruences are the congruences of sub above cls."""
    above = [d for d in congruences(sub) if all(d[x] >= cls[x] for x in sub)]
    nontriv = [d for d in above if any(d[x] != cls[x] for x in sub)]
    minimal = [d for d in nontriv if not any(e is not d and all(e[x] <= d[x] for x in sub) for e in nontriv)]
    return len(set(cls[x] for x in sub)) > 1 and len(minimal) == 1


SIZES_SI = sorted(len(set(cls[x] for x in sub)) for sub, cls in found.values() if si(sub, cls))
assert SIZES_SI == [2, 5]

ALT = ("Six small Hasse diagrams side by side: chains with one, two, three and four elements, the square 2 x 2, and "
       "N5. The chain with two elements and N5 are drawn in color; the others are grey.")

PICS = [
    (r"\mathbf{1}", [(0, 0)], [], False),
    (r"\mathbf{2}", [(0, 0), (0, 0.6)], [(0, 1)], True),
    (r"\mathbf{3}", [(0, 0), (0, 0.6), (0, 1.2)], [(0, 1), (1, 2)], False),
    (r"\mathbf{4}", [(0, 0), (0, 0.6), (0, 1.2), (0, 1.8)], [(0, 1), (1, 2), (2, 3)], False),
    (r"\mathbf{2} \times \mathbf{2}", [(0, 0), (-0.5, 0.6), (0.5, 0.6), (0, 1.2)], [(0, 1), (0, 2), (1, 3), (2, 3)],
     False),
    (r"N_5", [(0, 0), (-0.5, 0.6), (-0.5, 1.2), (0.5, 0.9), (0, 1.8)], [(0, 1), (1, 2), (0, 3), (2, 4), (3, 4)],
     True),
]
assert sorted(len(p[1]) for p in PICS) == sorted(len(set(cls[x] for x in sub)) for sub, cls in found.values())


@figure("a14-jns-hs", size=(5.0, 1.5), panels=6, cols=6, alt=ALT)
def hs(*cs):
    for c, (name, at, cov, on) in zip(cs, PICS):
        color = "series1" if on else "muted"
        for i, j in cov:
            c.segment(at[i], at[j], color=color, width=0.7)
        for p in at:
            c.point(p, r=1.8, color=color)
        c.label((0, -0.3), name, pos="below", size="scriptsize")
        c.view(-0.9, 0.9, -0.8, 2.0)
