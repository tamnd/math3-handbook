"""F6, Chapter 10, fig:mcc-curry. A map of two variables and its curried form, as two tables, for X = {0, 1}, Y = {0, 1} and Z = {0, 1, 2}.

(a) The table of a map f : X × Y → Z, with one row for each of the four pairs (x, y). (b) The table of the curried map
f̂ : X → Z^Y, with one row for each x. Each entry is a map Y → Z, written as the pair of its values at 0 and 1. The
program checks that currying is a bijection from the 3^4 = 81 maps X × Y → Z to the 9^2 = 81 maps X → Z^Y, and that
uncurrying is its inverse.
"""

from itertools import product

from mhb.figlib import FULL, figure

X, Y, Z = range(2), range(2), range(3)
f = {(0, 0): 0, (0, 1): 1, (1, 0): 2, (1, 1): 2}


def curry(g):
    return {x: tuple(g[(x, y)] for y in Y) for x in X}


def uncurry(h):
    return {(x, y): h[x][y] for x in X for y in Y}


pairs = list(product(X, Y))
all_f = [dict(zip(pairs, v)) for v in product(Z, repeat=len(pairs))]
ZY = list(product(Z, repeat=len(Y)))
all_h = [dict(zip(X, v)) for v in product(ZY, repeat=len(X))]
assert len(all_f) == 3 ** 4 == 81 == len(all_h) == 9 ** 2
assert len({tuple(sorted(curry(g).items())) for g in all_f}) == 81
assert all(uncurry(curry(g)) == g for g in all_f) and all(curry(uncurry(h)) == h for h in all_h)
assert curry(f) == {0: (0, 1), 1: (2, 2)}

ALT = ("Left: a table with the columns x, y and f(x, y) and the rows (0, 0, 0), (0, 1, 1), (1, 0, 2) and (1, 1, 2). "
       "Right: a table with the columns x and f hat of x, and the rows 0 with the pair (0, 1) and 1 with the pair (2, 2). "
       "Below it, the count 3 to the 4 equals 81 equals 9 squared.")


@figure("f6-mcc-curry", size=(FULL, 1.5), panels=2, alt=ALT)
def curry_fig(a, b):
    xs = (0.0, 0.7, 1.6)
    for x, h in zip(xs, ("x", "y", "f(x, y)")):
        a.label((x, 1.25), h, size="small", pos="center")
    a.segment((-0.3, 1.07), (2.1, 1.07), color="muted")
    for k, (x, y) in enumerate(pairs):
        yy = 0.85 - 0.27 * k
        col = "accent" if x == 1 else "ink"
        for p, v in zip(xs, (x, y, f[(x, y)])):
            a.label((p, yy), str(v), size="small", pos="center", color=col)
    a.caption = r"$f \colon X \times Y \to Z$"
    hat = curry(f)
    xs = (0.0, 1.1)
    for x, h in zip(xs, ("x", r"\hat f(x)")):
        b.label((x, 1.25), h, size="small", pos="center")
    b.segment((-0.3, 1.07), (1.6, 1.07), color="muted")
    for k in X:
        yy = 0.85 - 0.27 * k
        col = "accent" if k == 1 else "ink"
        b.label((xs[0], yy), str(k), size="small", pos="center", color=col)
        b.label((xs[1], yy), "(%d, %d)" % hat[k], size="small", pos="center", color=col)
    b.label((0.65, 0.0), r"3^4 = 81 = 9^2", size="small", pos="center", color="muted")
    b.caption = r"$\hat f \colon X \to Z^Y$"
