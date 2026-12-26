"""C9, Chapter 3, fig:symc-chacha. The state of ChaCha20, a column round and a diagonal round.

The program lists the four quarter rounds of each kind as RFC 8439 does, and asserts that each kind uses every word one
time and that a diagonal is a column after row i has moved by i places to the left.
"""

from mhb.figlib import figure, style, tint

COLUMNS = [(0, 4, 8, 12), (1, 5, 9, 13), (2, 6, 10, 14), (3, 7, 11, 15)]
DIAGONALS = [(0, 5, 10, 15), (1, 6, 11, 12), (2, 7, 8, 13), (3, 4, 9, 14)]
for kind in (COLUMNS, DIAGONALS):
    assert sorted(w for q in kind for w in q) == list(range(16))
for j in range(4):
    assert DIAGONALS[j] == tuple(4 * i + (j + i) % 4 for i in range(4))
NAMES = ["const"] * 4 + ["key"] * 8 + ["block"] + ["nonce"] * 3
SHADES = (0.45, 0.65, 0.85, 1.0)

ALT = ("Three squares of four by four words. In the first the top row says const, the next two rows say key, and the "
       "last row says block, nonce, nonce, nonce. In the second the words 0 to 15 are shaded by columns. In the third "
       "they are shaded by diagonals, so that 0, 5, 10 and 15 share the darkest shade.")


def square(c, words, kind=None):
    c.view(-0.1, 4.1, -0.1, 4.1)
    for w in range(16):
        x, y = w % 4, 3 - w // 4
        fill = "white"
        if kind:
            k = next(i for i, q in enumerate(kind) if w in q)
            fill = tint("accent", SHADES[k]) if SHADES[k] < 1 else "white"
        c.polygon([(x, y), (x + 1, y), (x + 1, y + 1), (x, y + 1)], fill=fill, color="muted", width=style.CONSTR)
        c.text((x + 0.5, y + 0.5), str(words[w]), size="footnotesize" if kind else "scriptsize")


@figure("c9-symc-chacha", size=(5.0, 1.75), panels=3, alt=ALT)
def chacha(a, b, d):
    square(a, NAMES)
    square(b, range(16), COLUMNS)
    square(d, range(16), DIAGONALS)
    a.caption, b.caption, d.caption = "start", "column round", "diagonal round"
