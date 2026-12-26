"""D14, Chapter 7, fig:shrp-matchings. A bipartite graph with 3 + 3 vertices, its matrix and its perfect matchings.

The program finds the perfect matchings from the matrix and checks that there are three.
"""

from itertools import permutations

from mhb.figlib import FULL, figure, tint

M = [[1, 1, 1], [1, 0, 1], [1, 1, 0]]
FOUND = [s for s in permutations(range(3)) if all(M[i][s[i]] for i in range(3))]
assert FOUND == [(0, 2, 1), (1, 2, 0), (2, 0, 1)]

ALT = ("Five drawings in a row. First a bipartite graph with the dots x1, x2, x3 at the left and y1, y2, y3 at the right. "
       "Black lines join x1 to all three dots at the right, x2 to y1 and y3, and x3 to y1 and y2. Next its matrix on a grey field, with the "
       "rows 1 1 1, 1 0 1 and 1 1 0. Then three copies of the graph with thin grey edges. In each copy thick coloured "
       "lines show a perfect matching: x1y1, x2y3, x3y2 in the first copy, x1y2, x2y3, x3y1 in the second, and x1y3, x2y1, "
       "x3y2 in the third.")


@figure("d14-shrp-matchings", size=(FULL, 1.45), alt=ALT)
def matchings(c):
    def graph(x0, chosen, names):
        left = [(x0, 2 - i) for i in range(3)]
        right = [(x0 + 1.5, 2 - i) for i in range(3)]
        for i in range(3):
            for j in range(3):
                if M[i][j] and chosen is None:
                    c.segment(left[i], right[j], width=1.0)
                elif M[i][j] and chosen[i] != j:
                    c.segment(left[i], right[j], color="light", width=0.8)
        if chosen is not None:
            for i in range(3):
                c.segment(left[i], right[chosen[i]], color="accent", width=2.0)
        c.points(left + right, r=2.2)
        if names:
            for i in range(3):
                c.label(left[i], f"x_{i + 1}", pos="left", size="footnotesize")
                c.label(right[i], f"y_{i + 1}", pos="right", size="footnotesize")

    graph(0, None, True)
    x0 = 3.05
    c.rounded_rect(x0 - 0.38, -0.42, x0 + 1.58, 2.42, 0.15, color=None, fill=tint("ink", 0.92))
    for i in range(3):
        for j in range(3):
            c.label((x0 + 0.6 * j, 2 - i), str(M[i][j]), pos="center", size="footnotesize",
                    color="ink" if M[i][j] else "muted")
    for k, s in enumerate(FOUND):
        graph(5.6 + 2.35 * k, s, False)
    c.view(-0.55, 12.0, -0.5, 2.5)
