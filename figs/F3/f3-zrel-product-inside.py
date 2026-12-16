"""F3, Chapter 2, fig:zrel-product-inside. For A = {a, b} and B = {c}, the eight subsets of A u B, with the four that
occur in a pair (a, c) or (b, c) marked, and the product A x B as a small part of P(P(A u B)), which has 256 elements.

The program lists the subsets, forms the Kuratowski pairs, and checks that each pair is a set of subsets of A u B,
that is, an element of P(P(A u B)).
"""

from itertools import combinations

from mhb.figlib import FULL, figure, tint

U = ["a", "b", "c"]
SUBS = [frozenset(s) for k in range(4) for s in combinations(U, k)]
PAIRS = [frozenset({frozenset({x}), frozenset({x, y})}) for x in "ab" for y in "c"]
USED = set().union(*PAIRS)
assert len(SUBS) == 8 and 2 ** len(SUBS) == 256
assert all(m in SUBS for p in PAIRS for m in p) and len(USED) == 4


def name(s):
    return r"\emptyset" if not s else r"\{" + ", ".join(sorted(s)) + r"\}"


ALT = ("Two panels. Left: a box labelled P of A union B lists the eight subsets of {a, b, c}, in two columns. The four "
       "sets {a}, {b}, {a, c} and {b, c} are in the accent colour: they are the sets that occur in the pairs. Right: a "
       "large box labelled P of P of A union B, with 256 elements, holds a shaded box labelled A times B with the two "
       "pairs {{a}, {a, c}} and {{b}, {b, c}}. Outside the shaded box but inside the large box are two other "
       "elements in grey, {{a}} and {the empty set, {a, b, c}}, which are not pairs.")


@figure("f3-zrel-product-inside", size=(FULL, 1.9), panels=2, ratios=(0.8, 1.2), alt=ALT)
def product_inside(l, r):
    l.rounded_rect(-0.1, -2.15, 2.5, 0.35, 0.15, color="ink", width=0.6)
    l.label((-0.1, 0.35), r"\mathcal{P}(A \cup B)", pos="above right")
    for i, s in enumerate(SUBS):
        x, y = (0.55, -0.25 - 0.5 * i) if i < 4 else (1.85, -0.25 - 0.5 * (i - 4))
        l.label((x, y), name(s), pos="center", color="accent" if s in USED else "ink", size="small")
    l.caption = r"the subsets of $A \cup B$"
    r.rounded_rect(0.0, -2.15, 4.0, 0.35, 0.15, color="ink", width=0.6)
    r.label((0.0, 0.35), r"\mathcal{P}(\mathcal{P}(A \cup B)),\ 256 \text{ elements}", pos="above right")
    r.rounded_rect(0.2, -1.35, 2.6, 0.1, 0.12, color="accent", width=0.6, fill=tint("accent", 0.85))
    r.label((0.2, 0.1), r"A \times B", pos="below right", color="accent", size="small")
    r.label((1.4, -0.65), r"\{\{a\}, \{a, c\}\}", pos="center", size="small")
    r.label((1.4, -1.05), r"\{\{b\}, \{b, c\}\}", pos="center", size="small")
    r.label((3.3, -0.55), r"\{\{a\}\}", pos="center", color="muted", size="small")
    r.label((2.6, -1.75), r"\{\emptyset, \{a, b, c\}\}", pos="center", color="muted", size="small")
    r.caption = r"$A \times B$, cut out by separation"
