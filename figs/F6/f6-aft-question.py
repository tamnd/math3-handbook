"""F6, Chapter 7, fig:aft-question. A functor that preserves limits and has no left adjoint.

The ordinals form a category Ord, with one morphism from α to β when α ≤ β. Left: the opposite category Ord^op, with
the ordinals 0, 1, 2, ω, ω + 1 and an arrow from each of them to the next smaller one. It also shows the functor G
from Ord^op to the category 1 with one object *, and the missing left adjoint, dashed, which would send * to a
largest ordinal. Right: the truncations {0, 1, ..., n} of Ord^op for n ≤ 4, each with its initial object n marked.
The initial object moves up as n grows, and Ord^op itself has none. The program takes each truncation with n ≤ 8. It
checks that each nonempty subset has a greatest lower bound, its largest element, and that n is the only object with
a morphism to every object. It also checks that a set of objects is weakly initial exactly when it contains n.
"""

from itertools import combinations

from mhb.figlib import FULL, figure

from _f6 import Diagram


def leq_op(x, y):
    """The order of the opposite category: a morphism x → y exists when x ≥ y."""
    return x >= y


def glb(P, S):
    lower = [z for z in P if all(leq_op(z, y) for y in S)]
    best = [z for z in lower if all(leq_op(w, z) for w in lower)]
    return best[0] if best else None


for n in range(9):
    P = list(range(n + 1))
    subsets = [list(c) for k in range(n + 2) for c in combinations(P, k)]
    for S in subsets:
        assert glb(P, S) == (max(S) if S else 0)          # each subset has a meet: the category is complete
    initial = [x for x in P if all(leq_op(x, y) for y in P)]
    assert initial == [n]
    for W in subsets:
        weak = all(any(leq_op(w, y) for w in W) for y in P)
        assert weak == (n in W)

ALT = ("Left: a column of ordinals 0, 1, 2, omega, omega plus 1 with arrows downward, an arrow G to a single point, "
       "and a dashed arrow with a question mark back from the point. Right: five columns of dots of heights 1 to 5, "
       "with the top dot of each column marked.")


@figure("f6-aft-question", size=(FULL, 2.4), panels=2, alt=ALT)
def question(a, b):
    d = Diagram(a)
    names = ["0", "1", "2", r"\omega", r"\omega + 1"]
    ys = [0.0, 0.55, 1.1, 1.85, 2.4]
    for k, (t, y) in enumerate(zip(names, ys)):
        d.obj(f"o{k}", (0.0, y), t)
    for k in range(4, 0, -1):
        d.arr(f"o{k}", f"o{k - 1}", "", color="muted")
    a.label((-0.3, 1.475), r"\vdots", pos="center", size="small", color="muted")
    a.label((0.0, 2.85), r"\vdots", pos="center", size="small", color="muted")
    d.obj("one", (2.4, 1.2), r"\ast")
    a.label((2.4, 0.75), r"\mathbf{1}", pos="center", size="small")
    a.label((0.0, -0.5), r"\mathsf{Ord}^{\mathrm{op}}", pos="center", size="small")
    d.arr("o3", "one", "G", side="left")
    d.obj("q", (0.9, 3.0), "?", color="accent")
    d.arr("one", "q", "F", side="right", dash="dashed", color="accent")
    a.caption = "no largest ordinal"
    e = Diagram(b)
    for n in range(5):
        for k in range(n + 1):
            e.obj(f"t{n}_{k}", (0.8 * n, 0.5 * k), "", dot=True, color="accent" if k == n else "ink")
        for k in range(n, 0, -1):
            e.arr(f"t{n}_{k}", f"t{n}_{k - 1}", "", color="muted")
        b.label((0.8 * n, -0.4), f"n = {n}", pos="center", size="footnotesize")
    b.caption = "the initial object $n$"
