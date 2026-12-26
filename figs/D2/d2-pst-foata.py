"""D2, Chapter 3, fig:pst-foata. Foata's bijection on w = 315426, one letter at a time.

Row i shows the word u built from w_1 ... w_{i-1}, cut into blocks by the rule of alg:pst-foata for the next letter
x = w_i, then the word after the last letter of each block moves to its front, with x appended. On the right are
inv of the new word and maj of w_1 ... w_i, which agree. The method: the program runs the algorithm, checks the two
numbers in every row, checks that the final word is 534126, and checks that the map is a bijection of the
permutations of [5] with inv(F(w)) = maj(w).
"""

from itertools import permutations

from mhb.figlib import FULL, figure, style, tint

W = [3, 1, 5, 4, 2, 6]


def inv(w):
    return sum(w[i] > w[j] for i in range(len(w)) for j in range(i + 1, len(w)))


def maj(w):
    return sum(i + 1 for i in range(len(w) - 1) if w[i] > w[i + 1])


def step(u, x):
    """The blocks of u for the letter x, and the new word."""
    big = u[-1] > x
    blocks, start = [], 0
    for i, y in enumerate(u):
        if (y > x) == big:
            blocks.append(u[start:i + 1])
            start = i + 1
    return blocks, [b[-1:] + b[:-1] for b in blocks]


def foata(w):
    u = [w[0]]
    for x in w[1:]:
        _, new = step(u, x)
        u = [y for b in new for y in b] + [x]
    return u


ROWS = []
u = [W[0]]
for i in range(1, len(W)):
    blocks, new = step(u, W[i])
    u = [y for b in new for y in b] + [W[i]]
    assert inv(u) == maj(W[:i + 1])
    ROWS.append((W[i], blocks, new, inv(u)))
assert u == [5, 3, 4, 1, 2, 6] and inv(u) == maj(W) == 8
assert sorted(tuple(foata(list(w))) for w in permutations(range(1, 6))) == sorted(permutations(range(1, 6)))
assert all(inv(foata(list(w))) == maj(w) for w in permutations(range(1, 6)))

ALT = ("Five rows. Each row starts with the next letter x, then the current word cut into blocks drawn as boxes, an "
       "arrow, and the word after the last letter of each block moved to its front, with that letter shaded and x "
       "added at the end. The rows end with the words 31, 315, 5314, 53412 and 534126, and the numbers 1, 1, 4, 8 "
       "and 8 for inv and maj.")


def word(c, x0, y, blocks, mark):
    x = x0
    for b in blocks:
        c.rounded_rect(x - 0.05, y - 0.27, x + 0.4 * len(b) + 0.05, y + 0.27, 0.08, color="muted",
                       width=style.CTRL)
        for k, v in enumerate(b):
            if mark and k == 0 and len(b) > 1:
                c.polygon([(x + 0.02, y - 0.22), (x + 0.38, y - 0.22), (x + 0.38, y + 0.22), (x + 0.02, y + 0.22)],
                          fill=tint("accent", 0.6), color=None)
            c.label((x + 0.2, y), str(v), pos="center", size="footnotesize")
            x += 0.4
        x += 0.15
    return x


@figure("d2-pst-foata", size=(FULL, 2.4), alt=ALT)
def foata_fig(c):
    c.text((0.0, 0.6), "$x$", pos="center", size="footnotesize", color="muted")
    c.text((1.8, 0.6), "blocks of $u$", pos="center", size="footnotesize", color="muted")
    c.text((6.0, 0.6), "new $u$", pos="center", size="footnotesize", color="muted")
    c.text((9.3, 0.6), "inv = maj", pos="center", size="footnotesize", color="muted")
    for r, (x, blocks, new, k) in enumerate(ROWS):
        y = -r * 0.7
        c.label((0.0, y), str(x), pos="center", size="footnotesize")
        end = word(c, 0.6, y, blocks, False)
        c.arrow((4.0, y), (4.6, y), color="muted", width=style.CTRL)
        end = word(c, 4.9, y, new, True)
        c.label((end + 0.2, y), str(x), pos="center", size="footnotesize", color="accent")
        c.label((9.3, y), str(k), pos="center", size="footnotesize")
