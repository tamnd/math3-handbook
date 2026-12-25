"""A10, Chapter 4, fig:drvf-tower. The images of M_k in M_0 for the maps 2 on Z and on Z/8.

Each row k has the elements of M_0 in a line, with the image of M_k filled. The program computes the images and checks
that they shrink at each step on the left and are 0 from the third step on at the right.
"""

from mhb.figlib import FULL, figure

N = 8
left = [[n for n in range(-N, N + 1) if n % 2 ** k == 0] for k in range(5)]
right = [sorted({(2 ** k * a) % 8 for a in range(8)}) for k in range(5)]
assert all(len(a) > len(b) for a, b in zip(left, left[1:]))
assert [len(r) for r in right] == [8, 4, 2, 1, 1]

ALT = ("Two panels with five rows each, for k from 0 to 4. Left: the integers from minus 8 to 8. In row k the "
       "multiples of 2 to the k are filled, so half of the points vanish at each step. Right: the eight elements of "
       "Z modulo 8. Eight, then four, then two points are filled, and from row 3 on only 0.")

DY = 0.52


@figure("a10-drvf-tower", size=(FULL, 2.3), alt=ALT)
def tower(c):
    u, v, x0 = 0.24, 0.32, 3.1
    for k in range(5):
        y = -k * DY
        c.label((-8 * u - 0.55, y), f"k={k}", pos="center", color="muted", size="footnotesize")
        for n in range(-N, N + 1):
            on = n in left[k]
            c.point((n * u, y), color="accent" if on else "muted", hollow=not on, r=1.9 if on else 1.2)
        for a in range(8):
            on = a in right[k]
            c.point((x0 + a * v, y), color="accent" if on else "muted", hollow=not on, r=1.9 if on else 1.2)
    c.label((0, 0.32), "0", pos="center", size="footnotesize")
    c.label((8 * u, 0.32), "8", pos="center", size="footnotesize")
    c.label((-8 * u, 0.32), "-8", pos="center", size="footnotesize")
    c.label((x0, 0.32), "0", pos="center", size="footnotesize")
    c.label((x0 + 7 * v, 0.32), "7", pos="center", size="footnotesize")
    c.label((-4 * u, 0.62), r"\mathbb{Z}", pos="center")
    c.label((x0 + 3.5 * v, 0.62), r"\mathbb{Z}/8", pos="center")
