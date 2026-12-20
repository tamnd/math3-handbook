"""F6, Chapter 8, fig:mnd-list. The multiplication of the list monad flattens a list of lists.

Left: μ sends the list of lists [[a, b], [], [b], [a, a, b]] to the list [a, b, b, a, a, b]. It keeps the order of the
entries and forgets the brackets, and the length 6 of the result is the sum 2 + 0 + 1 + 3 of the lengths. Right: the 4
lists of nonempty lists that μ sends to [a, b, b], one for each set of cut points among the 2 gaps. The program
flattens each list of lists with at most 3 members of length at most 3 on {a, b}. It checks that the nonempty
preimages of a word of length n number 2^(n-1) for n from 1 to 5.
"""

from itertools import product

from mhb.figlib import FULL, figure


def flat(L):
    return [x for w in L for x in w]


L = [["a", "b"], [], ["b"], ["a", "a", "b"]]
assert flat(L) == ["a", "b", "b", "a", "a", "b"]
assert len(flat(L)) == sum(len(w) for w in L) == 2 + 0 + 1 + 3 == 6


def cuts(word):
    """The lists of nonempty lists whose flattening is word."""
    n = len(word)
    out = []
    for bits in product((0, 1), repeat=n - 1):
        parts, cur = [], [word[0]]
        for x, c in zip(word[1:], bits):
            if c:
                parts.append(cur)
                cur = [x]
            else:
                cur.append(x)
        parts.append(cur)
        out.append(parts)
    return out


words = [list(t) for n in range(4) for t in product("ab", repeat=n)]
for r in range(4):
    for M in product(words, repeat=r):
        assert len(flat(M)) == sum(len(w) for w in M)
for n in range(1, 6):
    for w in product("ab", repeat=n):
        cs = cuts(list(w))
        assert len(cs) == 2 ** (n - 1) and all(flat(c) == list(w) and all(c) for c in cs)
ABB = cuts(["a", "b", "b"])
assert len(ABB) == 4


def show(L):
    return "[" + ",".join("[" + ",".join(w) + "]" for w in L) + "]"


def show1(w):
    return "[" + ",".join(w) + "]"


ALT = ("Left: four boxes in a row holding ab, nothing, b and aab, with an arrow mu down to one box holding a b b a a b. "
       "Right: four lists of lists in a column, each with an arrow to [a, b, b].")


@figure("f6-mnd-list", size=(FULL, 1.8), panels=2, ratios=(1.3, 1.0), alt=ALT)
def lists(a, b):
    x = 0.0
    for w in L:
        width = 0.18 + 0.22 * len(w)
        a.rounded_rect(x, 1.0, x + width, 1.4, 0.06, color="muted")
        for i, c in enumerate(w):
            a.label((x + 0.2 + 0.22 * i, 1.2), c, pos="center", size="footnotesize")
        x += width + 0.12
    full = flat(L)
    a.rounded_rect(0.2, 0.0, 0.2 + 0.18 + 0.22 * len(full), 0.4, 0.06, color="accent")
    for i, c in enumerate(full):
        a.label((0.4 + 0.22 * i, 0.2), c, pos="center", size="footnotesize", color="accent")
    a.arrow((1.0, 0.92), (1.0, 0.48), color="ink")
    a.label((1.05, 0.7), r"\mu", pos="right", size="footnotesize")
    a.caption = "flattening"
    for i, c in enumerate(ABB):
        y = 1.4 - 0.4 * i
        b.label((0.0, y), show(c), pos="center", size="footnotesize")
        b.arrow((0.75, y), (1.35, y), color="muted")
    b.label((1.9, 0.8), show1(["a", "b", "b"]), pos="center", size="footnotesize", color="accent")
    b.caption = "the preimages of $[a,b,b]$"
