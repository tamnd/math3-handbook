"""A14, Chapter 6, fig:alc-con-lattices. The congruence lattices of the lattices 2, 3, 2 x 2, N5 and M3. Checked: for
each lattice a search over all partitions finds the congruences, and their numbers 2, 4, 4, 5, 2 and the covers of
inclusion among them are those drawn."""

from itertools import product

from mhb.figlib import figure

LATTICES = {
    r"\mathbf{2}": {"0": [], "1": ["0"]},
    r"\mathbf{3}": {"0": [], "1": ["0"], "2": ["1"]},
    r"\mathbf{2} \times \mathbf{2}": {"0": [], "p": ["0"], "q": ["0"], "1": ["p", "q"]},
    r"N_5": {"0": [], "a": ["0"], "b": ["a"], "c": ["0"], "1": ["b", "c"]},
    r"M_3": {"0": [], "a": ["0"], "b": ["0"], "c": ["0"], "1": ["a", "b", "c"]},
}


def order(covers):
    le = {(x, x) for x in covers} | {(y, x) for x in covers for y in covers[x]}
    while True:
        new = le | {(x, z) for (x, y) in le for (y2, z) in le if y == y2}
        if new == le:
            return le
        le = new


def partitions(xs):
    if not xs:
        yield []
        return
    first, rest = xs[0], xs[1:]
    for p in partitions(rest):
        yield [[first]] + p
        for i in range(len(p)):
            yield p[:i] + [[first] + p[i]] + p[i + 1:]


def con(covers):
    """The congruences of the lattice, as sets of pairs, and the covers of inclusion among them."""
    le, xs = order(covers), list(covers)

    def join(x, y):
        ups = [z for z in xs if (x, z) in le and (y, z) in le]
        (j,) = [z for z in ups if all((z, w) in le for w in ups)]
        return j

    def meet(x, y):
        downs = [z for z in xs if (z, x) in le and (z, y) in le]
        (m,) = [z for z in downs if all((w, z) in le for w in downs)]
        return m

    found = []
    for p in partitions(xs):
        r = frozenset((x, y) for b in p for x in b for y in b)
        if all((join(x, z), join(y, z)) in r and (meet(x, z), meet(y, z)) in r for (x, y) in r for z in xs):
            found.append(r)
    covers_ = {(s, t) for s, t in product(found, found) if s < t and not any(s < u < t for u in found)}
    return found, covers_


# The pictures: positions of the congruences, listed by size, and the covers drawn between them.
SHAPES = {
    2: ([(0, 0), (0, 1)], [(0, 1)]),
    4: ([(0, 0), (-0.6, 0.8), (0.6, 0.8), (0, 1.6)], [(0, 1), (0, 2), (1, 3), (2, 3)]),
    5: ([(0, 0), (0, 0.6), (-0.6, 1.2), (0.6, 1.2), (0, 1.8)], [(0, 1), (1, 2), (1, 3), (2, 4), (3, 4)]),
}
COUNTS = {}
for name, cov in LATTICES.items():
    found, cc = con(cov)
    COUNTS[name] = len(found)
    by = sorted(found, key=len)
    drawn = {(by[i], by[j]) for i, j in SHAPES[len(found)][1]}
    if len(found) == 4:          # the two middle ones may come in either order
        drawn |= {(by[i], by[j]) for i, j in [(0, 2), (0, 1), (2, 3), (1, 3)]}
    assert cc <= drawn and len(cc) == len(SHAPES[len(found)][1])
assert list(COUNTS.values()) == [2, 4, 4, 5, 2]

ALT = ("Five small Hasse diagrams side by side, each with a label below. Con 2 is a chain of two points. Con 3 and "
       "Con of 2 x 2 are squares of four points. Con N5 has a bottom point, one point above it, two points side by "
       "side above that, and a top point. Con M3 is a chain of two points.")


@figure("a14-alc-con-lattices", size=(5.0, 1.6), panels=5, cols=5, alt=ALT)
def con_lattices(*cs):
    for c, (name, n) in zip(cs, COUNTS.items()):
        at, cv = SHAPES[n]
        for i, j in cv:
            c.segment(at[i], at[j], color="ink", width=0.6)
        for p in at:
            c.point(p, r=1.8, color="accent")
        c.label((0, -0.35), r"\operatorname{Con} " + (f"({name})" if r"\times" in name else name), pos="below",
                size="scriptsize")
        c.view(-1.0, 1.0, -0.9, 1.9)
