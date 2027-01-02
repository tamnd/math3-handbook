"""D6, Chapter 7, fig:jdtq-classes. The Knuth classes of the permutations of 1, 2, 3, 4 (thm:jdtq-plactic-classes).

The program joins two permutations if one elementary Knuth move, x z y <-> z x y with x <= y < z or
y x z <-> y z x with x < y <= z, takes one to the other. Some pairs, such as 2 1 4 3 and 2 4 1 3, are joined by moves
of both kinds. It finds the components of the graph, and checks that there are ten, that each is a path, that the
insertion tableau is constant on each component and different on different components, and that the component of a
tableau of shape lambda has f^lambda elements. It draws each component as a vertical path with its insertion tableau
below it, grouped by the shape.
"""

from itertools import permutations

from mhb.figlib import FULL, figure

WORDS = list(permutations(range(1, 5)))


def moves(w):
    out = []
    for k in range(len(w) - 2):
        a, b, c = w[k:k + 3]
        if a <= c < b or b <= c < a:          # x z y <-> z x y on the letters a, b, then c = y
            out.append((w[:k] + (b, a, c) + w[k + 3:], 1))
        if b < a <= c or c < a <= b:          # y x z <-> y z x on the letters b, c, with a = y
            out.append((w[:k] + (a, c, b) + w[k + 3:], 2))
    return out


def insert(word):
    rows = []
    for x in word:
        for r in rows:
            k = next((k for k, v in enumerate(r) if v > x), None)
            if k is None:
                r.append(x)
                break
            r[k], x = x, r[k]
        else:
            rows.append([x])
    return rows


def nsyt(shape):
    hooks = 1
    conj = [sum(1 for p in shape if p > j) for j in range(shape[0])]
    for i, p in enumerate(shape):
        for j in range(p):
            hooks *= (p - j - 1) + (conj[j] - i - 1) + 1
    f = 1
    for k in range(2, sum(shape) + 1):
        f *= k
    return f // hooks


assert ((2, 4, 1, 3), 1) in moves((2, 1, 4, 3)) and ((2, 4, 1, 3), 2) in moves((2, 1, 4, 3))

SEEN, CLASSES = set(), []
for w in WORDS:
    if w in SEEN:
        continue
    comp, stack = [], [w]
    SEEN.add(w)
    while stack:
        u = stack.pop()
        comp.append(u)
        for v, _ in moves(u):
            if v not in SEEN:
                SEEN.add(v)
                stack.append(v)
    CLASSES.append(comp)
assert len(CLASSES) == 10


def as_path(comp):
    nbr = {u: sorted({v for v, _ in moves(u)}) for u in comp}
    ends = [u for u in comp if len(nbr[u]) <= 1]
    assert all(len(nbr[u]) <= 2 for u in comp) and len(ends) == (1 if len(comp) == 1 else 2)
    path, prev = [min(ends)], None
    while len(path) < len(comp):
        nxt = [v for v in nbr[path[-1]] if v != prev]
        prev = path[-1]
        path.append(nxt[0])
    return path


PATHS = []
for comp in CLASSES:
    tabs = {tuple(map(tuple, insert(u))) for u in comp}
    assert len(tabs) == 1
    tab = [list(r) for r in tabs.pop()]
    shape = [len(r) for r in tab]
    assert len(comp) == nsyt(shape)
    PATHS.append((shape, tab, as_path(comp)))
assert len({tuple(map(tuple, t)) for _, t, _ in PATHS}) == 10
ORDER = [[4], [3, 1], [2, 2], [2, 1, 1], [1, 1, 1, 1]]
PATHS.sort(key=lambda p: (ORDER.index(p[0]), p[1]))
assert [len(p[2]) for p in PATHS] == [1, 3, 3, 3, 2, 2, 3, 3, 3, 1]

DX = 0.5
DY = 0.32
GROUP = 0.12

ALT = ("Ten small vertical paths of words in a row, grouped by shape, each with its insertion tableau below it. "
       "Shape (4): 1234, tableau 1234. Shape (3,1): 1243, 1423, 4123 with tableau 123|4; 1342, 1324, 3124 with "
       "tableau 124|3; 2134, 2314, 2341 with tableau 134|2. Shape (2,2): 3142, 3412 with tableau 12|34; 2143, 2413 "
       "with tableau 13|24. Shape (2,1,1): 1432, 4132, 4312 with tableau 12|3|4; 2431, 4231, 4213 with tableau "
       "13|2|4; 3214, 3241, 3421 with tableau 14|2|3. Shape (1,1,1,1): 4321, tableau 1|2|3|4.")


def tex_tab(tab):
    return r" \mid ".join(r"\,".join(str(v) for v in row) for row in tab)


def tex_shape(shape):
    return "(" + ", ".join(str(p) for p in shape) + ")"


@figure("d6-jdtq-classes", size=(FULL, 1.5), alt=ALT)
def draw(c):
    x, last = 0.0, None
    starts = {}
    for shape, tab, path in PATHS:
        key = tuple(shape)
        if last is not None and key != last:
            x += GROUP
        starts.setdefault(key, []).append(x)
        for k, u in enumerate(path):
            c.label((x, -k * DY), "".join(map(str, u)), pos="center", size="small")
            if k > 0:
                c.segment((x, -(k - 1) * DY - 0.09), (x, -k * DY + 0.09), width=0.6)
        c.label((x, -3 * DY - 0.05), tex_tab(tab), pos="center", size="small")
        last = key
        x += DX
    for key, xs in starts.items():
        c.label(((xs[0] + xs[-1]) / 2, DY * 0.9), tex_shape(key), pos="center", size="small")
