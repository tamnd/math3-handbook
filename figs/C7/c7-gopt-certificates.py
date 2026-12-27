"""C7, Chapter 1, fig:gopt-certificates. Two certificates for the question about a perfect matching.

Left: a bipartite graph with a perfect matching. Right: a bipartite graph in which the persons 1, 2 and 3 know only the
jobs a and b. The program checks both statements by complete search, and that the jobs a, b and the person 4 cover all
edges of the right graph."""

from itertools import permutations

from mhb.figlib import WIDE, figure

LEFT = ["1a", "1b", "2a", "2c", "3b", "3c", "3d", "4c", "4d"]
RIGHT = ["1a", "1b", "2a", "2b", "3a", "3b", "4b", "4c", "4d"]
M = ["1b", "2a", "3d", "4c"]


def perfect(edges):
    return [p for p in permutations("abcd") if all(f"{i + 1}{j}" in edges for i, j in enumerate(p))]


assert ("b", "a", "d", "c") in perfect(LEFT) and set(M) <= set(LEFT)
assert not perfect(RIGHT)
assert {e[1] for e in RIGHT if e[0] in "123"} == {"a", "b"}
assert all(e[1] in "ab" or e[0] == "4" for e in RIGHT)

ALT = ("Two bipartite graphs, each with the persons 1 to 4 on the left and the jobs a to d on the right. First graph: "
       "the edges 1a, 1b, 2a, 2c, 3b, 3c, 3d, 4c and 4d; the edges 1b, 2a, 3d and 4c are thick and form a perfect "
       "matching. Second graph: the edges 1a, 1b, 2a, 2b, 3a, 3b, 4b, 4c and 4d; the persons 1, 2, 3 and the jobs a, b "
       "are filled squares, and the six edges between them are thick; person 4 and the jobs c and d are dots.")


def draw(c, edges, thick, squares):
    at = {str(i): (0, 4 - i) for i in range(1, 5)} | {j: (3.4, 3 - k) for k, j in enumerate("abcd")}
    for e in edges:
        c.segment(at[e[0]], at[e[1]], color="accent" if e in thick else "muted", width=1.8 if e in thick else 0.6)
    for v, (x, y) in at.items():
        pos = "left" if v.isdigit() else "right"
        if v in squares:
            h = 0.11
            c.polygon([(x - h, y - h), (x + h, y - h), (x + h, y + h), (x - h, y + h)], fill="ink", width=0.4)
            c.label((x, y), v, pos=pos, gap=5)
        else:
            c.point((x, y), v, pos=pos, r=2)


@figure("c7-gopt-certificates", size=(WIDE, 1.75), panels=2, alt=ALT)
def certificates(a, b):
    draw(a, LEFT, M, "")
    draw(b, RIGHT, [e for e in RIGHT if e[0] in "123"], "123ab")
