"""G17, Chapter 3, fig:grow-letters.

(a) The letters of the word yxyxxy and of its sorted form xxxyyy, joined by lines. The order of equal letters is kept,
so two lines cross exactly where a letter x passes a letter y. (b) The two words as paths in the (p, q)-plane with the
squares between them. The program counts the crossings and the squares, and it multiplies the matrices of H(Z).
"""

from mhb.figlib import FULL, figure, tint

WORD = "yxyxxy"
TARGET = [WORD[:i].count(s) + (WORD.count("x") if s == "y" else 0) for i, s in enumerate(WORD)]
SORTED = "".join(sorted(WORD))
CROSS = []
for i in range(len(WORD)):
    for j in range(i + 1, len(WORD)):
        if TARGET[i] > TARGET[j]:
            assert WORD[i] == "y" and WORD[j] == "x"
            t = (j - i) / ((j - i) + (TARGET[i] - TARGET[j]))
            CROSS.append((i + t * (TARGET[i] - i), t))
assert len(CROSS) == 5


def element(word):
    p = q = r = 0   # the matrix with the entries p, q, r; multiplication by x adds 1 to p, by y adds p to r
    for s in word:
        if s == "x":
            p += 1
        else:
            q, r = q + 1, r + p
    return p, q, r


def track(word):
    pts = [(0, 0)]
    for s in word:
        pts.append((pts[-1][0] + (s == "x"), pts[-1][1] + (s == "y")))
    return pts


assert element(WORD) == (3, 3, 9 - 5) and element(SORTED) == (3, 3, 9)
# the squares between the paths: below the step of WORD over the column p
SQUARES = [(p, q) for (p, h), (p2, _) in zip(track(WORD), track(WORD)[1:]) if p2 > p for q in range(h)]
assert len(SQUARES) == 5
COLOR = {"x": "accent", "y": "ink"}
HEIGHT = 3.0
ALT = ("On the left the letters y x y x x y stand above the letters x x x y y y. Lines join equal letters, and five "
       "small circles mark the crossings of the lines. On the right two paths go from 0 to the point (3, 3), one along "
       "the lower and right side of a square and one in steps above it. Five shaded unit squares lie between them.")


@figure("g17-grow-letters", size=(FULL, 2.3), panels=2, share=False, ratios=(1.25, 1), alt=ALT)
def letters(a, b):
    for i, s in enumerate(WORD):
        a.path([(i, HEIGHT), (TARGET[i], 0)], color=COLOR[s], width=1.2)
        a.label((i, HEIGHT), s, pos="above", color=COLOR[s], gap=3)
        a.label((TARGET[i], 0), s, pos="below", color=COLOR[s], gap=3)
    for x, t in CROSS:
        a.point((x, HEIGHT * (1 - t)), hollow=True, r=2.6)
    for p, q in SQUARES:
        b.path([(p, q), (p + 1, q), (p + 1, q + 1), (p, q + 1)], closed=True, color="muted", width=0.5,
               fill=tint("accent", 0.85))
    b.axes(0, 3, 0, 3, xlabel="p", ylabel="q", xticks=[1, 2, 3], yticks=[1, 2, 3], over=0.4)
    b.path(track(SORTED), color="ink", width=1.6)
    b.path(track(WORD), color="accent", width=1.6)
    b.label((3, 1.5), "x^3y^3", pos="right", gap=4)
    b.label((1, 2), "yxyxxy", pos="above left", color="accent", gap=4)
    b.point((0, 0), r=2.2)
    b.point((3, 3), r=2.2)
