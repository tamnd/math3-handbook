"""D14, Chapter 4, fig:phie-alternation. The game tree of the machine that checks if the number of ones is divisible by
3.

The program runs the rule of the example on x = 1011 with the right guesses, and checks by the full game that a claim
is accepted exactly if it is right.
"""

from mhb.figlib import FULL, figure, tint

X = "1011"


def ones(i, j):
    return X[i - 1:j - 1].count("1") % 3


def accepted(i, j, r):
    if j <= i + 1:
        return ones(i, j) == r
    h = (i + j) // 2
    return any(accepted(i, h, g) and accepted(h, j, (r - g) % 3) for g in range(3))


N = len(X) + 1
assert all(accepted(i, j, r) == (ones(i, j) == r) for i in range(1, N) for j in range(i, N + 1) for r in range(3))


def game(i, j, r):
    """The claim with its right guess and its two new claims; a leaf has no guess."""
    if j <= i + 1:
        return ((i, j, r), None, [])
    h = (i + j) // 2
    return ((i, j, r), ones(i, h), [game(i, h, ones(i, h)), game(h, j, (r - ones(i, h)) % 3)])


T = game(1, 5, 0)
assert T[1] == 1 and [k[0] for k in T[2]] == [(1, 3, 1), (3, 5, 2)] and [k[1] for k in T[2]] == [1, 1]
assert [g[0] for k in T[2] for g in k[2]] == [(1, 2, 1), (2, 3, 0), (3, 4, 1), (4, 5, 1)]

ALT = ("A game tree for the word 1011. At the top is the claim 1, 5, 0 in a box. An edge with the guess r 1 equals 1 "
       "goes down to a round node with the sign for all. It has two edges down, to the claims 1, 3, 1 and 3, 5, 2. "
       "Each of them has again an edge with the guess r 1 equals 1 to a round node with the sign for all, and this "
       "has two edges to leaves. The four leaves are the claims 1, 2, 1 and 2, 3, 0 and 3, 4, 1 and 4, 5, 1. Below "
       "them are the letters that they read: x 1 is 1, x 2 is 0, x 3 is 1 and x 4 is 1. At the left stand the names "
       "of the five rows: existential, universal, existential, universal, leaves.")


@figure("d14-phie-alternation", size=(FULL, 3.2), alt=ALT)
def alternation(c):
    dy = 1.15

    def draw(t, x, y, w):
        (i, j, r), guess, kids = t
        if kids:
            u = (x, y - dy)
            c.segment((x, y), u, width=0.8)
            c.label((x + 0.1, y - 0.55 * dy), rf"r_1 = {guess}", pos="right", size="footnotesize")
            for s, k in zip((-1, 1), kids):
                c.segment(u, (x + s * w, y - 2 * dy), width=0.8)
                draw(k, x + s * w, y - 2 * dy, w / 2)
            c.circle(u, 0.26, color="accent", width=0.9, fill=tint("accent", 0.8))
            c.label(u, r"\forall", pos="center", size="footnotesize")
        else:
            c.label((x, y - 0.35), rf"x_{i} = {X[i - 1]}", pos="below", size="footnotesize")
        c.rounded_rect(x - 0.68, y - 0.27, x + 0.68, y + 0.27, 0.08, width=0.8, fill="white")
        c.label((x, y), rf"({i}, {j}, {r})", pos="center", size="footnotesize")

    draw(T, 0.0, 4 * dy, 2.3)
    for k, word in enumerate(("existential", "universal", "existential", "universal", "leaves")):
        c.text((-6.0, (4 - k) * dy), word, pos="right", size="footnotesize", color="muted")
    c.view(-6.1, 4.4, -0.95, 4.95)
