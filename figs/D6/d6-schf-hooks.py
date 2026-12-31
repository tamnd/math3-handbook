"""D6, Chapter 4, fig:schf-hooks. The contents and the hook lengths of the shape (4, 3, 1).

The program computes the content j - i and the hook length (lambda_i - j) + (lambda'_j - i) + 1 of each cell, and
checks the rows of hooks 6 4 3 1, 4 2 1 and 1 and the range of contents from -2 to 3.
"""

from mhb.figlib import FULL, figure

LAM = (4, 3, 1)
CONJ = [sum(r > j for r in LAM) for j in range(LAM[0])]
CELLS = [(i, j) for i, r in enumerate(LAM) for j in range(r)]


def hook(i, j):
    return (LAM[i] - j - 1) + (CONJ[j] - i - 1) + 1


def content(i, j):
    return j - i


assert [[hook(i, j) for j in range(r)] for i, r in enumerate(LAM)] == [[6, 4, 3, 1], [4, 2, 1], [1]]
assert min(content(*q) for q in CELLS) == -2 and max(content(*q) for q in CELLS) == 3

B = 0.36
SHIFT = 4 * B + 0.9

ALT = ("The shape with rows of 4, 3 and 1 cells, twice. Left, labeled content: the rows hold 0 1 2 3, then -1 0 1, "
       "then -2. Right, labeled hook length: the rows hold 6 4 3 1, then 4 2 1, then 1.")


@figure("d6-schf-hooks", size=(FULL, 1.5), alt=ALT)
def hooks(c):
    for f, x0, word in ((content, 0.0, "content"), (hook, SHIFT, "hook length")):
        for (i, j) in CELLS:
            x, y = x0 + j * B, -i * B
            c.polygon([(x, y), (x + B, y), (x + B, y - B), (x, y - B)], width=0.6)
            c.label((x + B / 2, y - B / 2), str(f(i, j)), pos="center", size="small")
        c.text((x0 + 2 * B, -3 * B - 0.22), word, pos="center", size="small")
