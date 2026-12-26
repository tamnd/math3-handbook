"""P5, Chapter 5, fig:srcd-huffman. The joins for the five letters, with two choices at equal chances.

Each panel is given by its list of joins. The program checks that each join takes two nodes with the least chances,
that the new chances are 0.2, 0.4, 0.6 and 1, and that the lengths are those of the codes A and B.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure

CHANCE = {"a": 4, "b": 2, "c": 2, "d": 1, "e": 1}          # in tenths
JOINS = {"A": [("d", "e"), ("c", "de"), ("a", "b"), ("ab", "cde")],
         "B": [("d", "e"), ("c", "de"), ("b", "cde"), ("a", "bcde")]}
LENGTHS = {"A": [2, 2, 2, 3, 3], "B": [1, 2, 3, 4, 4]}


def chance(node):
    return sum(CHANCE[x] for x in node)


def columns(joins):
    cols = [list("abcde")]
    for u, v in joins:
        now = cols[-1]
        rest = [w for w in now if w not in (u, v)]
        assert max(chance(u), chance(v)) <= min([chance(w) for w in rest], default=10)
        cols.append(sorted(rest + [u + v]))
    return cols


for key, joins in JOINS.items():
    assert [chance(u + v) for u, v in joins] == [2, 4, 6, 10]
    assert [sum(x in u + v for u, v in joins) for x in "abcde"] == LENGTHS[key]
    columns(joins)


def height(node):
    return -sum(Fraction("abcde".index(x)) for x in node) / len(node) * Fraction(3, 4)


STEP, HALF = 1.45, 0.34


def panel(c, joins):
    cols = columns(joins)
    for k, col in enumerate(cols):
        for node in col:
            x, y = STEP * k, float(height(node))
            new = k > 0 and node not in cols[k - 1]
            c.label((x, y), f"{chance(node) / 10:g}", pos="center", size="footnotesize",
                    color="accent" if new else "ink")
            if k == 0:
                c.label((x - 0.42, y), node, pos="left", size="footnotesize")
            else:
                for u in (joins[k - 1] if new else (node,)):
                    c.segment((x - STEP + HALF, float(height(u))), (x - HALF, y), width=1.0 if new else 0.6,
                              color="accent" if new else "muted")


ALT = ("Two panels with five columns of chances. The first column in both panels has the letters a to e with 0.4, 0.2, "
       "0.2, 0.1, 0.1. In both panels d and e join to 0.2, and then c joins this node to 0.4. In the left panel a and b "
       "join to 0.6, and the last join is 0.6 and 0.4. In the right panel b joins the node 0.4 of c, d, e to 0.6, and "
       "the last join is a and this node. Both last columns have 1.")


@figure("p5-srcd-huffman", size=(FULL, 1.9), panels=2, alt=ALT)
def huffman(a, b):
    panel(a, JOINS["A"])
    panel(b, JOINS["B"])
    a.caption, b.caption = "code A", "code B"
