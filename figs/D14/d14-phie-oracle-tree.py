"""D14, Chapter 4, fig:phie-oracle-tree. The questions of the binary search for the independence number, n = 5.

The program builds the tree with the rule of the text, and computes the independence number of the 5-cycle and the
path of its answers.
"""

import itertools
import math

from mhb.figlib import WIDE, figure

N = 5


def tree(lo, hi):
    if lo == hi:
        return lo
    s = lo + (hi - lo) // 2 + 1
    return (s, tree(lo, s - 1), tree(s, hi))


def leaves(t, d=0):
    return [(t, d)] if isinstance(t, int) else leaves(t[1], d + 1) + leaves(t[2], d + 1)


T = tree(0, N)
assert T == (3, (2, (1, 0, 1), 2), (5, (4, 3, 4), 5))
assert [v for v, _ in leaves(T)] == list(range(N + 1))
assert max(d for _, d in leaves(T)) == math.ceil(math.log2(N + 1)) == 3
ALPHA = max(len(s) for r in range(N + 1) for s in itertools.combinations(range(N), r)
            if not any((a + 1) % N in s for a in s))
assert ALPHA == 2

ALT = ("A tree that is read from top to bottom. The root asks if alpha is at least 3. Its left edge, for no, goes to "
       "the question if alpha is at least 2, and its right edge, for yes, to the question if alpha is at least 5. "
       "The left question has for no the question if alpha is at least 1, with the leaves 0 and 1, and for yes the "
       "leaf 2. The right question has for no the question if alpha is at least 4, with the leaves 3 and 4, and for "
       "yes the leaf 5. A thick path goes from the root to the left and then to the right, to the leaf 2.")


@figure("d14-phie-oracle-tree", size=(WIDE, 2.7), alt=ALT)
def oracle_tree(c):
    x_leaf = [0.0, 1.5, 2.9, 4.8, 6.3, 7.7]

    def draw(t, y, on):
        """Draw the tree t at the height y and return its place; on: the path of the 5-cycle runs through it."""
        if isinstance(t, int):
            p = (x_leaf[t], y)
            todo.append((p, t, on))
            return p
        s, no, yes = t
        a = draw(no, y - 1.5, on and ALPHA < s)
        b = draw(yes, y - 1.5, on and ALPHA >= s)
        p = ((a[0] + b[0]) / 2, y)
        for q, word, right in ((a, "no", on and ALPHA < s), (b, "yes", on and ALPHA >= s)):
            c.segment(p, q, color="accent" if right else "ink", width=2.2 if right else 0.8)
            m = (0.45 * p[0] + 0.55 * q[0], 0.45 * p[1] + 0.55 * q[1])
            c.text((m[0] + (-0.12 if word == "no" else 0.12), m[1] + 0.08), word,
                   pos="left" if word == "no" else "right", size="footnotesize")
        todo.append((p, s, None))
        return p

    todo = []
    draw(T, 4.5, True)
    for (x, y), v, on in todo:
        if on is None:
            c.rounded_rect(x - 0.68, y - 0.27, x + 0.68, y + 0.27, 0.12, width=0.8, fill="white")
            c.label((x, y), rf"\alpha \geq {v}\,?", pos="center", size="footnotesize")
        else:
            c.circle((x, y), 0.28, color="accent" if on else "ink", width=1.8 if on else 0.8, fill="white")
            c.label((x, y), str(v), pos="center", size="footnotesize")
    c.view(-0.6, 8.3, -0.4, 4.9)
