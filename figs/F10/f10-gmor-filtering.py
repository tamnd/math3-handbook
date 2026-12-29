"""F10, Chapter 7, fig:gmor-filtering. The three filtering conditions, and the test on the graph category.

The category G has the objects V, E and the arrows 1_V, 1_E, s, t: V -> E. A functor A: G -> Set is given by the sets
A(V), A(E) and the maps A(s), A(t). The category of elements has the objects (c, x) with x in A(c), and an arrow
u: (c, x) -> (c', x') for u: c -> c' with A(u)(x) = x'. The program tests (F1) some A(c) is not empty, (F2) any two
objects have a common source, (F3) for parallel u, v: (c, x) -> (c', x') there is w: (d, b) -> (c, x) with uw = vw.
It finds that G(V, -) passes all three and that the constant functor 1 fails (F3) at the pair s, t only.
"""

from mhb.figlib import FULL, figure

OBJ = ["V", "E"]
ARR = {"1V": ("V", "V"), "1E": ("E", "E"), "s": ("V", "E"), "t": ("V", "E")}


def comp(u, w):
    """u after w, for w: d -> c and u: c -> c'."""
    if u in ("1V", "1E"):
        return w
    if w in ("1V", "1E"):
        return u
    raise ValueError


def elements(A):
    return [(c, x) for c in OBJ for x in A[c]]


def arrows(A, src, tgt):
    return [u for u, (c, d) in ARR.items() if c == src[0] and d == tgt[0] and A[u](src[1]) == tgt[1]]


def tests(A):
    el = elements(A)
    f1 = bool(el)
    f2 = all(any(arrows(A, b, p) and arrows(A, b, q) for b in el) for p in el for q in el)
    bad = []
    for p in el:
        for q in el:
            us = arrows(A, p, q)
            for u in us:
                for v in us:
                    if u != v and not any(comp(u, w) == comp(v, w) for b in el for w in arrows(A, b, p)):
                        bad.append((u, v))
    return f1, f2, bad


HOM_V = {"V": ["1V"], "E": ["s", "t"], "1V": lambda x: x, "1E": lambda x: x,
         "s": lambda x: {"1V": "s"}[x], "t": lambda x: {"1V": "t"}[x]}
ONE = {"V": ["*"], "E": ["*"], "1V": lambda x: x, "1E": lambda x: x, "s": lambda x: x, "t": lambda x: x}
assert tests(HOM_V) == (True, True, [])
assert tests(ONE)[:2] == (True, True) and {frozenset(p) for p in tests(ONE)[2]} == {frozenset(("s", "t"))}

ALT = ("Two rows. The upper row has three small pictures. F 1: a single dot a. F 2: a dot b with arrows to two dots a "
       "and a prime. F 3: a dot b with an arrow h to a dot a, and two parallel arrows u and v from a to a dot a "
       "prime. The lower row has two pictures. For the functor G of V and minus: a dot V 1 with arrows s and t to "
       "two dots E s and E t, marked passes. For the constant functor 1: a dot V with two parallel arrows s and t "
       "to a dot E, marked fails F 3.")


@figure("f10-gmor-filtering", size=(FULL * 0.95, 2.4), alt=ALT)
def filtering(c):
    c.view(-0.4, 9.6, -2.9, 1.5)
    # (F1)
    c.point((0.6, 0.5), label="a", pos="above", gap=4)
    c.text((0.6, -0.4), "(F1)", size="footnotesize")
    # (F2)
    b2, a2, a2p = (2.6, 0.5), (4.0, 1.1), (4.0, -0.1)
    c.points([b2, a2, a2p], labels=["b", "a", "a'"], pos=["left", "right", "right"], gap=4)
    c.arrow((2.75, 0.57), (3.85, 1.03), color="accent")
    c.arrow((2.75, 0.43), (3.85, -0.03), color="accent")
    c.text((3.3, -0.6), "(F2)", size="footnotesize")
    # (F3)
    b3, a3, a3p = (5.6, 0.5), (7.0, 0.5), (8.8, 0.5)
    c.points([b3, a3, a3p], labels=["b", "a", "a'"], pos=["below", "below", "below"], gap=4)
    c.arrow((5.75, 0.5), (6.85, 0.5), color="accent", label="h", pos="above", at=0.5)
    c.arrow((7.15, 0.62), (8.65, 0.62), label="u", pos="above", at=0.5)
    c.arrow((7.15, 0.38), (8.65, 0.38), label="v", pos="below", at=0.5)
    c.text((7.2, -0.6), "(F3): $uh = vh$", size="footnotesize")
    # the test on G
    v1, es, et = (0.8, -2.0), (2.6, -1.4), (2.6, -2.6)
    c.points([v1, es, et], labels=["(V, 1_V)", "(E, s)", "(E, t)"], pos=["left", "right", "right"], gap=4,
             size="footnotesize")
    c.arrow((0.95, -1.95), (2.45, -1.45), label="s", pos="above", at=0.5)
    c.arrow((0.95, -2.05), (2.45, -2.55), label="t", pos="below", at=0.5)
    c.text((4.6, -2.0), "$\\mathbb{G}(V, -)$: passes", size="footnotesize")
    vv, ee = (6.4, -2.0), (8.2, -2.0)
    c.points([vv, ee], labels=["V", "E"], pos=["left", "right"], gap=4, size="footnotesize")
    c.arrow((6.55, -1.88), (8.05, -1.88), label="s", pos="above", at=0.5, color="accent")
    c.arrow((6.55, -2.12), (8.05, -2.12), label="t", pos="below", at=0.5, color="accent")
    c.text((7.3, -2.8), "$1$: fails (F3)", size="footnotesize")
