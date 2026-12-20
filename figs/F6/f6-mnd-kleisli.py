"""F6, Chapter 8, fig:mnd-kleisli. The Kleisli composite of two partial maps, for the maybe monad on X = {0, 1, 2, 3}.

Left: f: X → X + 1 sends 0, 1, 3 to 1, 3, 0 and 2 to the new point ⋆, and g: X → X + 1 sends 0, 2, 3 to 2, 3, 1 and 1
to ⋆. The map T(g) extends g by ⋆ ↦ ⋆, and μ merges the two new points. Right: the composite μ ∘ T(g) ∘ f is the
composite of the partial maps. It is defined at 2 of the 4 points, with 1 ↦ 1 and 3 ↦ 2. The program computes the
composite both ways and checks that they agree. It checks the identity laws of the Kleisli category on all 625 maps
from X to X + 1, and the associative law for f between any two of them.
"""

from itertools import product

from mhb.figlib import FULL, figure

from _f6 import Diagram

N = 4
STAR = N                      # the new point of X + 1


def kleisli(f, g):
    """μ ∘ T(g) ∘ f for maps f, g: X → X + 1."""
    Tg = list(g) + [STAR]      # T(g): X + 1 → X + 2, with both new points written STAR
    return tuple(Tg[y] for y in f)


def partial(f, g):
    return tuple(None if f[x] is None else g[f[x]] for x in range(N))


f = (1, 3, STAR, 0)
g = (2, STAR, 3, 1)
h = kleisli(f, g)
assert h == (STAR, 1, STAR, 2)
to_partial = lambda k: tuple(None if y == STAR else y for y in k)
assert partial(to_partial(f), to_partial(g)) == to_partial(h)
assert sum(y != STAR for y in h) == 2
maps = list(product(range(N + 1), repeat=N))
assert len(maps) == 625
unit = tuple(range(N))
for k in maps:
    assert kleisli(unit, k) == k and kleisli(k, unit) == k
    assert partial(to_partial(k), to_partial(f)) == to_partial(kleisli(k, f))
for k in maps:
    for l in maps:
        assert kleisli(kleisli(k, f), l) == kleisli(k, kleisli(f, l))

ALT = ("Left: three columns of the points 0, 1, 2, 3, the second and third with an extra point star. Arrows f go from "
       "the first column to the second and arrows g from the second to the third, with star sent to star. Right: two "
       "columns, with arrows from 1 to 1, from 3 to 2, and from 0 and 2 to star.")


@figure("f6-mnd-kleisli", size=(FULL, 1.9), panels=2, ratios=(1.6, 1.0), alt=ALT)
def kleisli_fig(a, b):
    d = Diagram(a, size="footnotesize", label_size="scriptsize")
    ys = [1.5 - 0.4 * i for i in range(N)] + [-0.2]
    cols = [0.0, 1.5, 3.0]
    for c, x in enumerate(cols):
        for i in range(N + (1 if c else 0)):
            d.obj(f"{c}{i}", (x, ys[i]), r"\star" if i == STAR else str(i), color="accent" if i == STAR else "ink")
    for i in range(N):
        d.arr(f"0{i}", f"1{f[i]}", "", color="ink")
    for i in range(N):
        d.arr(f"1{i}", f"2{g[i]}", "", color="ink")
    d.arr(f"1{STAR}", f"2{STAR}", "", color="accent", dash="dashed")
    a.label((0.75, 1.95), "f", pos="center", size="footnotesize")
    a.label((2.25, 1.95), r"T(g)", pos="center", size="footnotesize")
    a.caption = r"$f$ and $T(g)$"
    e = Diagram(b, size="footnotesize", label_size="scriptsize")
    for c, x in enumerate([0.0, 1.5]):
        for i in range(N + c):
            e.obj(f"{c}{i}", (x, ys[i]), r"\star" if i == STAR else str(i), color="accent" if i == STAR else "ink")
    for i in range(N):
        e.arr(f"0{i}", f"1{h[i]}", "", color="accent" if h[i] != STAR else "muted")
    b.label((0.75, 1.95), r"\mu \circ T(g) \circ f", pos="center", size="footnotesize")
    b.caption = "the composite"
