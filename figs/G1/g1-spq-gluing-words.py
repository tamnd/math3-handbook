"""G1, Chapter 3, fig:spq-gluing-words. Four surfaces as squares with glued edges.

An edge word is read counterclockwise from the lower left corner: bottom, right, top, left. A letter x means that the
arrow points along the reading, and x^-1 that it points against it. Edges with the same letter are glued so that the
arrows match; a letter that occurs once marks a free edge (drawn grey, without arrows). The program finds the classes
of the corners that the gluing makes (by union and find) and the Euler number V - E + F, and checks the values 0
(torus), 0 (Klein bottle), 1 (projective plane) and 0 (Moebius band). It also checks the rule for one-sided surfaces:
the word is one-sided when some letter occurs twice with the same exponent.
"""

import numpy as np

from mhb.figlib import FULL, figure

WORDS = {
    "torus": [("a", 1), ("b", 1), ("a", -1), ("b", -1)],
    "Klein bottle": [("a", 1), ("b", 1), ("a", -1), ("b", 1)],
    "projective plane": [("a", 1), ("b", 1), ("a", 1), ("b", 1)],
    "Möbius band": [("c", 1), ("a", 1), ("d", 1), ("a", 1)],
}
CORNERS = [(0, 0), (1, 0), (1, 1), (0, 1)]


def euler(word):
    parent = list(range(4))

    def find(i):
        while parent[i] != i:
            i = parent[i]
        return i
    ends = {}
    for k, (x, e) in enumerate(word):
        tail, head = (k, (k + 1) % 4) if e == 1 else ((k + 1) % 4, k)
        ends.setdefault(x, []).append((tail, head))
    for pairs in ends.values():
        for t, h in pairs[1:]:
            parent[find(t)] = find(pairs[0][0])
            parent[find(h)] = find(pairs[0][1])
    V = len({find(i) for i in range(4)})
    return V - len(ends) + 1


def one_sided(word):
    return any(word[i] == word[j] for i in range(4) for j in range(i + 1, 4))


assert [euler(w) for w in WORDS.values()] == [0, 0, 1, 0]
assert [one_sided(w) for w in WORDS.values()] == [False, True, True, True]
ALT = ("Four squares in a row, each with arrows on its edges. Torus: one arrow right on the bottom and the top (a), two "
       "arrows up on the left and the right (b). Klein bottle: the same, but the two arrows on the left point down. "
       "Projective plane: a points right on the bottom and left on the top, b points up on the right and down on the "
       "left. Moebius band: the right edge a points up, the left edge a points down, and the bottom and top edges are "
       "grey and free.")


def draw(c, word, name):
    c.view(-0.35, 1.35, -0.42, 1.25)
    c.region(CORNERS, color="accent", k=0.88)
    marks = {"a": 1, "b": 2}
    for k, (x, e) in enumerate(word):
        p, q = np.array(CORNERS[k], float), np.array(CORNERS[(k + 1) % 4], float)
        if x not in marks:
            c.segment(p, q, color="muted", width=0.8)
            continue
        color = "accent" if x == "a" else "ink"
        c.segment(p, q, color=color, width=1.3)
        d = (q - p) * e
        mid = (p + q) / 2
        n = marks[x]
        for j in range(n):
            m = mid + d * 0.14 * (j - (n - 1) / 2)
            c.arrow(m - 0.07 * d, m + 0.07 * d, color=color, width=1.3)
        out = {0: "below", 1: "right", 2: "above", 3: "left"}[k]
        c.label(mid, x, pos=out, color=color, size="footnotesize", gap=5)
    c.caption = name


@figure("g1-spq-gluing-words", size=(FULL, 1.75), panels=4, alt=ALT)
def gluing(a, b, c, d):
    for cv, (name, word) in zip((a, b, c, d), WORDS.items()):
        draw(cv, word, name)
