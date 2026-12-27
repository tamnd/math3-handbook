"""F14, Chapter 12, fig:dlgn-contents. The diagram (4, 2, 1) with its contents and with its hook lengths.

The program computes both fillings and checks that the hook lengths have the product 144 and give 35 standard tableaux.
"""

from math import factorial, prod

from mhb.figlib import FULL, figure, style, tint

SHAPE = (4, 2, 1)
BOXES = [(i, j) for i, r in enumerate(SHAPE) for j in range(r)]
CONTENT = {(i, j): j - i for i, j in BOXES}
HOOK = {(i, j): SHAPE[i] - j + sum(r > j for r in SHAPE[i + 1:]) for i, j in BOXES}


def tableaux(s):
    if not sum(s):
        return 1
    return sum(tableaux(s[:i] + (s[i] - 1,) + s[i + 1:]) for i in range(len(s))
               if s[i] > (s[i + 1] if i + 1 < len(s) else 0))


assert prod(HOOK.values()) == 144 and factorial(7) // 144 == 35 == tableaux(SHAPE)
assert [HOOK[b] for b in BOXES] == [6, 4, 2, 1, 3, 1, 1]
assert [CONTENT[b] for b in BOXES] == [0, 1, 2, 3, -1, 0, -2]

ALT = ("The same diagram twice, with rows of 4, 2 and 1 boxes. On the left the boxes contain their contents: 0, 1, 2, 3 in the "
       "first row, minus 1 and 0 in the second, minus 2 in the third. The boxes with the content 0 are shaded. On the right the "
       "boxes contain their hook lengths: 6, 4, 2, 1, then 3, 1, then 1. The hook of the first box, the first row and the first "
       "column, is shaded.")


@figure("f14-dlgn-contents", size=(FULL * 0.85, 1.55), alt=ALT)
def draw(a):
    for x0, fill, shaded, name in ((0.0, CONTENT, lambda i, j: i == j, r"c(i, j) = j - i"),
                                   (6.0, HOOK, lambda i, j: i == 0 or j == 0, r"h(i, j)")):
        for i, j in BOXES:
            x, y = x0 + j, -i
            a.polygon([(x, y), (x + 1, y), (x + 1, y - 1), (x, y - 1)],
                      fill=tint("accent", 0.8) if shaded(i, j) else "white", color="ink", width=style.VECTOR)
            v = fill[i, j]
            a.label((x + 0.5, y - 0.5), f"{v}" if v >= 0 else f"-{-v}", pos="center", size="small")
        a.label((x0 + 2.9, -2.5), name, pos="center", size="small")
