"""F3, Chapter 5, fig:oar-hereditary-base. The bump of 35 from base 2 to base 3 as one tree with three readings.

35 = 2^(2^2 + 1) + 2 + 1. The tree has a root with three children, one for each term b^e. The first term has the
exponent 2^2 + 1, whose terms are b^2 (with the exponent 2 = b^1) and 1. The program evaluates the tree with base 2,
base 3 and checks 35 and 3^28 + 4, then draws it with b at each power node.
"""

from mhb.figlib import FULL, figure

# a notation is a list of terms (coefficient, exponent notation); the empty list is 0
ONE = [(1, [])]
B = [(1, ONE)]                         # b = b^1
EXP = [(1, B), (1, [])]                # b^b + 1, read with b = 2: 2^2 + 1 = 5
NOTE = [(1, EXP), (1, ONE), (1, [])]   # b^(b^b + 1) + b + 1


def value(note, b):
    return sum(c * b ** value(e, b) for c, e in note)


assert value(NOTE, 2) == 35
assert value(NOTE, 3) == 3 ** 28 + 4
def count(note):
    return sum(1 + count(e) for _, e in note)


assert count(NOTE) == 8
assert 2.2e13 < value(NOTE, 3) < 2.4e13

# hand-placed nodes: (x, y, label); edges by index
NODES = [(3.0, 0.0, r"\bullet"),          # 0 root
         (1.0, -1.0, r"b^{\,\cdot}"),     # 1 first term b^(...)
         (3.5, -1.0, r"b^{\,\cdot}"),     # 2 b^1
         (5.0, -1.0, "1"),                # 3 1
         (0.2, -2.0, r"b^{\,\cdot}"),     # 4 b^(b)
         (1.8, -2.0, "1"),                # 5 the +1 in the exponent
         (3.5, -2.0, "1"),                # 6 exponent of b^1
         (0.2, -3.0, r"b^{\,\cdot}"),     # 7 b^1 inside
         (0.2, -4.0, "1")]                # 8
EDGES = [(0, 1), (0, 2), (0, 3), (1, 4), (1, 5), (2, 6), (4, 7), (7, 8)]
assert len(EDGES) == len(NODES) - 1

ALT = ("A tree for 35 written as 2 to the power 2 squared plus 1, plus 2, plus 1. The root has three children: a power "
       "of the base, the base itself, and 1. Below the first power hangs its exponent, a power of the base plus 1, "
       "and so on. To the right, three readings of the same tree: with base 2 it is 35, with base 3 it is 3 to the "
       "28 plus 4, about 2.3 times 10 to the 13, and with omega it is omega to the omega to the omega plus 1, plus "
       "omega plus 1.")


@figure("f3-oar-hereditary-base", size=(FULL, 2.4), alt=ALT)
def hereditary_base(c):
    for i, j in EDGES:
        c.segment(NODES[i][:2], NODES[j][:2], color="muted")
    for k, (x, y, lab) in enumerate(NODES):
        leaf = lab == "1"
        c.point((x, y), r=1.6, hollow=leaf, color="ink" if leaf else "accent")
        # a node with two children has an edge down to the right, so its label goes to the left
        fork = sum(1 for i, _ in EDGES if i == k) >= 2
        if lab not in (r"\bullet",):
            c.label((x, y), "1" if leaf else "b", pos="left" if fork else "right", size="footnotesize")
    c.label(NODES[0][:2], r"b^{b^b + 1} + b + 1", pos="above")
    rows = [(r"b = 2:", r"2^{2^2 + 1} + 2 + 1 = 35"),
            (r"b = 3:", r"3^{3^3 + 1} + 3 + 1 = 3^{28} + 4"),
            (r"b = \omega:", r"\omega^{\omega^\omega + 1} + \omega + 1")]
    for k, (head, body) in enumerate(rows):
        y = -1.2 - 1.0 * k
        c.label((6.5, y), head, pos="right", color="accent")
        c.label((8.0, y), body, pos="right")
