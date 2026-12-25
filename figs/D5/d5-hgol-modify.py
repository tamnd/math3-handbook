"""D5, Chapter 3, fig:hgol-modify. Extending, puncturing and shortening, on a generator matrix of the [7,4,3] code.

G is [I | A] with the rows of A the four vectors of weight at least 2 of F_2^3. The program computes the parameters of
the four codes by listing their words: [7,4,3], extended [8,4,4], punctured at position 7 [6,4,2], and shortened at
position 1 [6,3,3]. The new column is tinted, and the cells that go away are gray.
"""

from itertools import product

from mhb.figlib import FULL, figure, tint

G = ["1000011", "0100101", "0010110", "0001111"]


def params(rows):
    words = {tuple(sum(a * int(r[j]) for a, r in zip(m, rows)) % 2 for j in range(len(rows[0])))
             for m in product((0, 1), repeat=len(rows))}
    assert len(words) == 2 ** len(rows)
    return [len(rows[0]), len(rows), min(sum(w) for w in words if any(w))]


EXT = [r + str(r.count("1") % 2) for r in G]
PUN = [r[:-1] for r in G]
SHO = [r[1:] for r in G if r[0] == "0"]
PARAMS = [params(m) for m in (G, EXT, PUN, SHO)]
assert PARAMS == [[7, 4, 3], [8, 4, 4], [6, 4, 2], [6, 3, 3]]

ALT = ("Four grids of bits. The first is a generator matrix of the [7,4,3] code with 4 rows and 7 columns. The second "
       "has an eighth, tinted column that makes each row sum zero, and is marked [8,4,4]. In the third the last "
       "column is gray, and it is marked [6,4,2]. In the fourth the first column and the first row are gray, and it is "
       "marked [6,3,3].")


@figure("d5-hgol-modify", size=(FULL, 1.75), alt=ALT)
def modify(c):
    def grid(x0, rows, words, par, new=(), gone=lambda i, j: False):
        n = len(rows[0])
        for i, r in enumerate(rows):
            for j, b in enumerate(r):
                x, y, off = x0 + j, -i, gone(i, j)
                c.polygon([(x, y), (x + 1, y), (x + 1, y + 1), (x, y + 1)], color="light", width=0.4,
                          fill=tint("accent", 0.75) if j in new else "light" if off else "white")
                c.label((x + 0.5, y + 0.5), b, pos="center", size="scriptsize", gap=0, color="muted" if off else "ink")
        c.text((x0 + n / 2, 1.2), words, pos="above", size="scriptsize", color="ink")
        c.label((x0 + n / 2, -3.2), "[" + ", ".join(map(str, par)) + "]", pos="below", size="footnotesize")

    grid(0, G, "the code", PARAMS[0])
    grid(8.3, EXT, "extended", PARAMS[1], new=(7,))
    grid(17.6, G, "punctured at 7", PARAMS[2], gone=lambda i, j: j == 6)
    grid(25.9, G, "shortened at 1", PARAMS[3], gone=lambda i, j: i == 0 or j == 0)
