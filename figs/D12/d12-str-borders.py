"""D12, Chapter 10, fig:str-borders. The chain of borders of abacabadabacaba.

A border of x is a proper prefix of x that is also a suffix of x (def:str-border). The program lists all borders of
x = abacabadabacaba by brute force and checks that they are abacaba, aba, a and the empty word. It also checks the
chain of prop:str-border-chain: each border is the longest border of the one before it. Each nonempty border is
drawn twice under x, once as a prefix and once as a suffix.
"""

from mhb.figlib import FULL, figure, style, tint

X = "abacabadabacaba"
N = len(X)
BORDERS = [k for k in range(N - 1, -1, -1) if X[:k] == X[N - k:]]


def longest(w):
    return max(k for k in range(len(w)) if w[:k] == w[len(w) - k:])


assert [X[:k] for k in BORDERS] == ["abacaba", "aba", "a", ""]
for a, b in zip(BORDERS, BORDERS[1:]):
    assert longest(X[:a]) == b
assert longest(X) == BORDERS[0]

ALT = ("The word abacabadabacaba of 15 letters in a row of boxes. Under it, three rows show its nonempty borders: "
       "abacaba, aba and a. In each row the border is drawn twice, under the first letters of the word and under "
       "the last letters. An arrow at the side leads from each border to the next one, which is the longest border "
       "of the border before it.")

S = 0.36


def row(c, x0, y, w, fill):
    for i, ch in enumerate(w):
        x = x0 + i * S
        c.polygon([(x, y), (x + S, y), (x + S, y + S), (x, y + S)], color="muted", width=0.3, fill=fill)
        c.label((x + S / 2, y + S / 2), "\\mathtt{" + ch + "}", pos="center", size="footnotesize")


@figure("d12-str-borders", size=(FULL, 2.3), alt=ALT)
def borders(c):
    row(c, 0, 0, X, "white")
    c.text((N * S + 0.2, S / 2), "x", pos="right", size="footnotesize")
    nonempty = [k for k in BORDERS if k > 0]
    for r, k in enumerate(nonempty, start=1):
        y = -r * 0.55
        fill = tint("accent", 1 - 0.25 * r)
        row(c, 0, y, X[:k], fill)
        row(c, (N - k) * S, y, X[N - k:], fill)
        c.text((N * S + 0.2, y + S / 2), f"border of length {k}", pos="right", size="footnotesize")
    for r in range(1, len(nonempty)):
        c.arrow((-0.2, -r * 0.55 + S / 2), (-0.2, -(r + 1) * 0.55 + S / 2), color="ink", width=style.CTRL)
