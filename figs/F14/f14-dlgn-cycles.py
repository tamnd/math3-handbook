"""F14, Chapter 12, fig:dlgn-cycles. Two permutations of four strands, closed on the right, with their loops.

The program follows the closed strands and checks that the numbers of the loops are the numbers of the cycles, 2 and 3.
"""

from mhb.figlib import FULL, figure, style

from _strings14 import down, strand, turn

W = ({1: 2, 2: 4, 4: 1, 3: 3}, {1: 4, 4: 1, 2: 2, 3: 3})
NAMES = (r"(1\ \ 2\ \ 4)(3)", r"(1\ \ 4)(2)(3)")
D, H, GAP = 0.42, 1.5, 0.5
LOOK = (("accent", None), ("ink", "dashed"), ("muted", "dash dot"))


def cycles(w):
    out, left = [], sorted(w)
    while left:
        c = [left[0]]
        while w[c[-1]] != c[0]:
            c.append(w[c[-1]])
        out.append(c)
        left = [i for i in left if i not in c]
    return out


assert [len(cycles(w)) for w in W] == [2, 3]
assert [sorted(map(len, cycles(w))) for w in W] == [[1, 3], [1, 1, 2]]

ALT = ("Two pictures of four strands with the numbers 1 to 4 above. In the first picture strand 1 goes to place 2, strand 2 to "
       "place 4, strand 4 to place 1, and strand 3 to place 3. In the second picture strands 1 and 4 change places, and 2 and 3 "
       "go straight down. In both, each place below is joined to the same place above by an arc on the right. The first "
       "picture has two closed loops and the value t squared, the second has three closed loops and the value t cubed.")


@figure("f14-dlgn-cycles", size=(FULL, 2.55), alt=ALT)
def draw(a):
    for k, w in enumerate(W):
        x0 = 5.2 * k
        right = x0 + 6 * D + GAP

        def back(i):
            return right + (4 - i) * D * 0.8

        for c, (color, dash) in zip(cycles(w), LOOK):
            for i in c:
                x, y = x0 + (i - 1) * D, x0 + (w[i] - 1) * D
                kw = {"dash": dash} if dash else {}
                strand(a, down([(x, H), (y, 0)], 60), color=color, **kw)
                deep = 0.24 + 0.17 * (4 - i)
                strand(a, turn(x, back(i) - 0.9, H, deep), color=color, **kw)
                strand(a, [(back(i) - 0.9, H), (back(i) - 0.9, 0)], color=color, **kw)
                strand(a, turn(x, back(i) - 0.9, 0, -deep), color=color, **kw)
                a.point((x, H), size=1.8)
                a.point((x, 0), size=1.8)
        for i in w:
            a.label((x0 + (i - 1) * D, H), str(i), pos="below left", size="tiny")
        a.label((x0 + 1.55, -0.95), NAMES[k], pos="below", size="small")
        a.label((right + 0.35, H / 2), f"t^{len(cycles(w))}", pos="right", size="small")
