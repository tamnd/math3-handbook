"""G17, Chapter 1, fig:wmet-area.

(a) The loop of x^3 y^3 x^-3 y^-3 in the grid, filled by nine squares. The square number k sits at the end of the
stick u_k, in the order of the product in the proof of prop:wmet-area-square. (b) The loop that is left without
square 1. The program checks the product in the free group: the word is the product of the conjugates u_k [x, y] u_k^-1.
"""

from mhb.figlib import FULL, figure, tint

N = 3
STEP = {"x": (1, 0), "y": (0, 1), "X": (-1, 0), "Y": (0, -1)}


def reduce(w):
    out = []
    for s in w:
        if out and out[-1] == s.swapcase():
            out.pop()
        else:
            out.append(s)
    return "".join(out)


def inverse(w):
    return w[::-1].swapcase()


def track(w):
    pts = [(0, 0)]
    for s in w:
        pts.append((pts[-1][0] + STEP[s][0], pts[-1][1] + STEP[s][1]))
    return pts


STICKS = ["x" * i + "y" * j for i in range(N - 1, -1, -1) for j in range(N)]
WORD = "x" * N + "y" * N + "X" * N + "Y" * N
assert STICKS[2] == "xxyy"
assert reduce("".join(u + "xyXY" + inverse(u) for u in STICKS)) == WORD
REST = reduce("".join(u + "xyXY" + inverse(u) for u in STICKS[1:]))
assert REST == "xxyxyyXXXYYY"

ALT = ("Two grids of small squares. On the left nine squares, numbered from below to above in each column, with the "
       "right column first. A heavy path goes two steps right and two steps up to the corner of square 3. On the "
       "right the square 1 at the lower right is missing, and the heavy loop round the other eight squares goes "
       "round this gap.")


@figure("g17-wmet-area", size=(FULL, 2.45), panels=2, share=True, alt=ALT)
def area(a, b):
    for c, sticks, word in ((a, STICKS, WORD), (b, STICKS[1:], REST)):
        c.path(track(word)[:-1], color=None, closed=True, fill=tint("accent", 0.85))
        for u in sticks:
            x, y = track(u)[-1]
            c.path([(x, y), (x + 1, y), (x + 1, y + 1), (x, y + 1)], closed=True, color="muted", width=0.5)
            c.label((x + 0.5, y + 0.5), str(STICKS.index(u) + 1), pos="center")
        main = c is b
        c.path(track(word), color="accent" if main else "ink", width=1.7 if main else 1.0)
        c.point((0, 0), r=2.4)
        c.label((0, 0), "1", pos="below left", size="footnotesize")
    a.path(track(STICKS[2]), color="accent", width=2.0)
    a.point(track(STICKS[2])[-1], r=2.4, color="accent")
    a.label((2, 1.5), "u_3", pos="left", color="accent")
    a.label((1.5, 0), "x^3", pos="below", size="footnotesize", gap=4.0)
    a.label((3, 1.5), "y^3", pos="right", size="footnotesize", gap=4.0)
    a.caption = "nine squares"
    b.caption = "eight squares"
