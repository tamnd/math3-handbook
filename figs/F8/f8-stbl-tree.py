"""F8, Chapter 12, fig:stbl-tree. A phi-tree of height 3 for x < y in the integers: the search for a number from 1 to 8.

The program computes the questions by halving. It checks that each of the 8 paths has exactly one solution from 1 to 8,
that the 7 questions are the numbers 2 to 8, and that the marked path belongs to 6.
"""

from itertools import product

from mhb.figlib import FULL, figure

H = 3
ALL = list(range(1, 2 ** H + 1))


def solutions(s):
    """The numbers from 1 to 8 that give the answers s, with 0 for "yes, x < b" and 1 for "no"."""
    xs = ALL
    for i, d in enumerate(s):
        b = ask(s[:i])
        xs = [x for x in xs if (x < b) == (d == "0")]
    return xs


def ask(s):
    xs = solutions(s)
    return xs[len(xs) // 2]


INNER = ["".join(t) for n in range(H) for t in product("01", repeat=n)]
LEAF = ["".join(t) for t in product("01", repeat=H)]
assert sorted(ask(s) for s in INNER) == [2, 3, 4, 5, 6, 7, 8]
assert [solutions(t) for t in LEAF] == [[x] for x in ALL]
PATH = next(t for t in LEAF if solutions(t) == [6])
assert PATH == "101" and (not 6 < ask("")) and 6 < ask("1") and (not 6 < ask("10"))

ALT = ("A binary tree of questions. The root asks whether x is less than 5. Below it on the left is the question x less "
       "than 3 and on the right x less than 7, then x less than 2, 4, 6 and 8. The last row has the numbers 1 to 8. The "
       "path no, yes, no to the number 6 is marked in color.")


@figure("f8-stbl-tree", size=(FULL * 0.85, 2.3), alt=ALT)
def tree(c):
    def at(s):
        k = int(s, 2) if s else 0
        return ((k + 0.5) * 8.8 / 2 ** len(s), -len(s) * 1.05)

    for s in INNER:
        for d in "01":
            on = PATH.startswith(s + d)
            (x0, y0), (x1, y1) = at(s), at(s + d)
            c.segment((x0, y0 - 0.25), (x1, y1 + 0.25), color="accent" if on else "muted", width=1.6 if on else 0.7)
    for (s, d, word) in (("", "0", "yes"), ("", "1", "no")):
        (x0, y0), (x1, y1) = at(s), at(s + d)
        x = (x0 + x1) / 2
        c.text((x, (y0 + y1) / 2 + 0.3), word, size="footnotesize",
               color="accent" if PATH.startswith(s + d) else "muted")
    for s in INNER:
        c.label(at(s), "x < %d" % ask(s), pos="center", size="small", color="accent" if PATH.startswith(s) else "ink")
    for t in LEAF:
        c.label(at(t), "%d" % solutions(t)[0], pos="center", size="small", color="accent" if t == PATH else "ink")
