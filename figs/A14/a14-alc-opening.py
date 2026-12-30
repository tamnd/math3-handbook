"""A14, Chapter 6, fig:alc-opening. A homomorphism h: A -> B, the natural map of A onto A/ker h, and the induced
isomorphism onto h(A), with the class that fixes the relation for groups, rings and modules. Checked on h: Z/12 -> Z/4,
x -> x mod 4: the induced map on the classes of ker h is well defined and injective, and composed with the natural map
it gives h."""

from mhb.figlib import figure

N, M = 12, 4


def h(x):
    return x % M


CLASSES = {}
for x in range(N):
    CLASSES.setdefault(h(x), set()).add(x)
INDUCED = {frozenset(k): {h(x) for x in k} for k in CLASSES.values()}
assert all(len(v) == 1 for v in INDUCED.values())                       # well defined
assert len({next(iter(v)) for v in INDUCED.values()}) == len(INDUCED)   # injective
assert all(next(iter(INDUCED[frozenset(CLASSES[h(x)])])) == h(x) for x in range(N))
assert CLASSES[0] == {0, 4, 8}                                          # the class of 0 is the subgroup 4Z/12Z

ALT = ("A triangle of arrows. At the top left is A, at the top right is B, and an arrow h goes from A to B. An arrow "
       "nu goes down from A to the quotient A over ker h. A dashed arrow, marked as an isomorphism, goes from the "
       "quotient up to h(A) inside B. On the right, three lines: for groups the class of 1 is a normal subgroup, for "
       "rings the class of 0 is an ideal, and for modules the class of 0 is a submodule.")


@figure("a14-alc-opening", size=(4.4, 1.7), alt=ALT)
def opening(c):
    A, B, Q = (0, 1.4), (2.6, 1.4), (1.3, 0)
    c.label(A, "A", pos="center")
    c.label(B, r"h(A) \subseteq B", pos="center")
    c.label(Q, r"A/\ker h", pos="center")
    c.arrow((0.3, 1.4), (1.85, 1.4), label="h", pos="above", at=0.5)
    c.arrow((0.15, 1.2), (0.95, 0.2), label=r"\nu", pos="left", at=0.5)
    c.arrow((1.65, 0.2), (2.45, 1.2), color="accent", dash="dashed", label=r"\cong", pos="right", at=0.5)
    rows = [("groups:", "class of 1, a normal subgroup"), ("rings:", "class of 0, an ideal"),
            ("modules:", "class of 0, a submodule")]
    for k, (a, b) in enumerate(rows):
        y = 1.3 - 0.55 * k
        c.text((3.7, y), a, pos="right", size="scriptsize", color="accent")
        c.text((4.55, y), b, pos="right", size="scriptsize")
