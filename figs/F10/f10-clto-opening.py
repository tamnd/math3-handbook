"""F10, Chapter 10, fig:clto-opening. The flat functor of the point of a three-element set.

Top row: the finite sets [0], [1], [2], [3] as columns of dots, with three maps u1: [0] -> [1], u2: [1] -> [2]
(1 -> 2) and u3: [2] -> [3] (1 -> 1, 2 -> 3), drawn as thin arrows from each point to its image. Bottom row: the sets
A([n]) = FinSet([n], [3]) with 3^n elements, as blocks of dots, and the maps A(u) = (- o u), which go the other way.
The program builds A on all maps between the sets [0], ..., [3], checks that it is a contravariant functor, and
checks the counts 1, 3, 9, 27.
"""

from itertools import product

from mhb.figlib import FULL, figure

N = 3
SETS = list(range(N + 1))


def maps(m, n):
    """All maps [m] -> [n], as tuples of values in 1..n."""
    return list(product(range(1, n + 1), repeat=m))


def compose(v, u):
    """The map v after u."""
    return tuple(v[i - 1] for i in u)


def A(n):
    return maps(n, N)


def A_of(u, x):
    """A(u) sends x: [n] -> [3] to x o u: [m] -> [3]."""
    return compose(x, u)


for m in SETS:
    assert [A_of(tuple(range(1, m + 1)), x) for x in A(m)] == A(m)            # identities go to identities
    for n in SETS:
        for k in SETS:
            for u in maps(m, n):
                for v in maps(n, k):
                    for x in A(k):
                        assert A_of(compose(v, u), x) == A_of(u, A_of(v, x))  # A(v u) = A(u) A(v)
assert [len(A(n)) for n in SETS] == [1, 3, 9, 27]

U = {1: (), 2: (2,), 3: (1, 3)}                                               # u_n : [n-1] -> [n]
for n, u in U.items():
    assert len(u) == n - 1 and all(1 <= t <= n for t in u)

ALT = ("Top row: four columns with zero, one, two and three dots, labelled [0] to [3], and arrows u 1, u 2, u 3 "
       "between neighbouring columns, with thin lines from each dot to its image. Bottom row: blocks of 1, 3, 9 and "
       "27 dots, the maps into a set of three elements, with arrows from each block to the block on its left.")

XS = [0.0, 1.4, 2.8, 4.4]                                                     # centres of the columns
TOP = 1.95


def ytop(n, k):
    return TOP + 0.24 * ((n + 1) / 2 - k)


def block(n):
    """Places of the 3^n dots of A([n]), in rows."""
    cols = {0: 1, 1: 3, 2: 3, 3: 9}[n]
    pts = []
    for j in range(3 ** n):
        r, q = divmod(j, cols)
        pts.append((XS[n] + 0.1 * (q - (cols - 1) / 2), 0.25 - 0.1 * r))
    return pts


@figure("f10-clto-opening", size=(FULL * 0.9, 2.3), alt=ALT)
def opening(c):
    c.view(-2.1, 5.2, -0.55, 2.6)
    for n in SETS:
        c.rounded_rect(XS[n] - 0.22, TOP - 0.45, XS[n] + 0.22, TOP + 0.45, 0.1, color="muted", width=0.5)
        for k in range(1, n + 1):
            c.point((XS[n], ytop(n, k)), r=1.8)
        c.label((XS[n], TOP + 0.45), f"[{n}]", pos="above", size="footnotesize")
    for n, u in U.items():
        for k, t in enumerate(u, start=1):
            c.arrow((XS[n - 1] + 0.06, ytop(n - 1, k)), (XS[n] - 0.06, ytop(n, t)), color="muted", width=0.5)
        c.arrow((XS[n - 1] + 0.3, TOP - 0.6), (XS[n] - 0.3, TOP - 0.6), label=f"u_{n}", pos="below", at=0.5)
    for n in SETS:
        pts = block(n)
        assert len(pts) == 3 ** n
        x0 = min(p[0] for p in pts) - 0.1
        x1 = max(p[0] for p in pts) + 0.1
        y0 = min(p[1] for p in pts) - 0.1
        c.rounded_rect(x0, y0, x1, 0.37, 0.08, color="muted", width=0.5)
        c.scatter(pts, color="accent", r=1.3)
        c.label(((x0 + x1) / 2, y0), f"{3 ** n}", pos="below", size="footnotesize")
    for n in range(1, N + 1):
        a = min(p[0] for p in block(n)) - 0.15
        b = max(p[0] for p in block(n - 1)) + 0.15
        c.arrow((a, 0.25), (b, 0.25), color="accent", label=f"A(u_{n})", pos="above", at=0.5)
    c.text((-2.05, TOP), "the sets", pos="right", size="footnotesize")
    c.label((-2.05, 0.15), "\\mathsf{FinSet}([n], [3])", pos="right", size="footnotesize")
