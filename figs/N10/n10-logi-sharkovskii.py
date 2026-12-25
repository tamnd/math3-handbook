"""N10, Chapter 7, fig:logi-sharkovskii. The Sharkovskii order of the positive integers, read row by row.

The odd numbers from 3 up come first, then their doubles, then 4 times them, and so on, and the powers of 2 close
the order downwards: 3, 5, 7, ..., 2*3, 2*5, ..., 4*3, 4*5, ..., ..., 16, 8, 4, 2, 1. A number earlier in the order
forces every later one as a period (thm:logi-sharkovskii). The program checks that the entries drawn are in the
order by the rule n = 2^a m with m odd, and that each positive integer up to 64 has exactly one place.
"""

from mhb.figlib import FULL, figure, style


def key(n):
    """The place of n in the order: (0, a, m) for n = 2^a m with m > 1 odd, and (1, -a) for n = 2^a."""
    a = 0
    while n % 2 == 0:
        n //= 2
        a += 1
    return (0, a, n) if n > 1 else (1, -a)


ROWS = [[3, 5, 7, 9, 11], [6, 10, 14, 18, 22], [12, 20, 28, 36, 44], [16, 8, 4, 2, 1]]
SHOW = [["3", "5", "7", "9", "11"], [r"2\cdot 3", r"2\cdot 5", r"2\cdot 7", r"2\cdot 9", r"2\cdot 11"],
        [r"4\cdot 3", r"4\cdot 5", r"4\cdot 7", r"4\cdot 9", r"4\cdot 11"], ["16", "8", "4", "2", "1"]]
flat = [n for r in ROWS for n in r]
assert all(key(a) < key(b) for a, b in zip(flat, flat[1:]))
assert len({key(n) for n in range(1, 65)}) == 64
DX, DY = 1.25, 0.62

ALT = ("Four rows of numbers joined by small triangles pointing right. First row: 3, 5, 7, 9, 11 and dots. Second "
       "row: 2 times 3, 2 times 5, and so on. Third row: 4 times 3, 4 times 5, and so on. A row of dots stands for "
       "the rows of 8, 16 and higher powers of 2 times the odd numbers. Last row: dots, then 16, 8, 4, 2, 1. Dashed "
       "arrows lead from the end of the first row to the start of the second, from the second to the third and from "
       "the third to the row of dots.")


@figure("n10-logi-sharkovskii", size=(FULL, 1.9), alt=ALT)
def order(c):
    rows = SHOW[:3] + [None] + [SHOW[3]]
    for i, row in enumerate(rows):
        y = -i * DY
        if row is None:
            c.label((2.5 * DX, y), r"\vdots", pos="center")
            continue
        last = i == len(rows) - 1
        xs = [(k + 1) * DX for k in range(5)] if last else [k * DX for k in range(5)]
        for k, (x, s) in enumerate(zip(xs, row)):
            c.label((x, y), s, pos="center", color="accent" if last else "ink")
            if k < 4:
                c.label((x + DX / 2, y), r"\triangleright", pos="center", color="muted")
        if last:
            c.label((0, y), r"\cdots", pos="center")
            c.label((DX / 2, y), r"\triangleright", pos="center", color="muted")
        else:
            c.label((4.5 * DX, y), r"\triangleright", pos="center", color="muted")
            c.label((5 * DX, y), r"\cdots", pos="center")
        if i < len(rows) - 2:
            c.path([(5.35 * DX, y - 0.12), (-0.35 * DX, y - DY + 0.12)], color="light", width=style.CTRL,
                   dash="dashed", arrow="->")
