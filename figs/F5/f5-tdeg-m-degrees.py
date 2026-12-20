"""F5, Chapter 11, fig:tdeg-m-degrees. Some m-degrees and the reductions between them.

A line goes up from deg_m(A) to deg_m(B) when A <=_m B, and lines that follow by transitivity are left out. The
program checks the reductions between the decidable sets with part 3 of prop:tdeg-m-order on 0, ..., 99: the map
to a member or a non-member of the target set.
"""

from mhb.figlib import FULL, figure, tint

N = range(100)
EMPTY, ALLN, EVEN = set(), set(N), {x for x in N if x % 2 == 0}


def reduces(a, b):
    """Part 3 of prop:tdeg-m-order: a decidable a reduces to b when b has a member for a and a non-member for the
    rest of N, as far as they are needed."""
    return (not a or bool(b)) and (a == ALLN or b != ALLN)


assert reduces(EMPTY, EVEN) and reduces(ALLN, EVEN)
assert not reduces(EMPTY, ALLN) and not reduces(ALLN, EMPTY) and not reduces(EVEN, EMPTY)

ALT = ("A diagram of seven nodes in five rows. At the bottom are the m-degrees of the empty set and of N, side by "
       "side. Both have a line up to the degree of the even numbers. From there lines go up to K on the left and "
       "to the complement of K on the right. Both have a line up to their join, and the join has a line up to Tot "
       "at the top.")

NODES = {
    "empty": ((-1.0, 0.0), r"\emptyset"),
    "all": ((1.0, 0.0), r"\mathbb{N}"),
    "even": ((0.0, 1.0), r"\text{evens}"),
    "K": ((-1.0, 2.0), "K"),
    "coK": ((1.0, 2.0), r"\overline{K}"),
    "join": ((0.0, 3.0), r"K \oplus \overline{K}"),
    "tot": ((0.0, 4.0), r"\mathrm{Tot}"),
}
EDGES = [("empty", "even"), ("all", "even"), ("even", "K"), ("even", "coK"), ("K", "join"), ("coK", "join"),
         ("join", "tot")]


@figure("f5-tdeg-m-degrees", size=(FULL * 0.55, 2.4), alt=ALT)
def mdeg(c):
    c.view(-2.2, 2.2, -0.4, 4.4)
    for p, q in EDGES:
        (x0, y0), (x1, y1) = NODES[p][0], NODES[q][0]
        c.arrow((x0, y0 + 0.25), (x1, y1 - 0.25), color="muted", width=0.5)
    for key, ((x, y), tex) in NODES.items():
        w = 0.75 if key == "join" else 0.45
        c.rounded_rect(x - w, y - 0.22, x + w, y + 0.22, 0.1, color="ink", width=0.5,
                       fill=tint("accent", 0.88) if key in ("K", "coK") else "white")
        c.label((x, y), tex, pos="center", size="footnotesize")
