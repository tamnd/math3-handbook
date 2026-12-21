"""A8, Chapter 6, fig:mck-gl2-classes. The 480 elements of GL_2 over Z/5 in the four families of classes.

The program builds the 480 invertible 2 by 2 matrices over Z/5 and their conjugacy classes by brute force. It sorts
each class into a family by its characteristic polynomial: scalar, one block (one eigenvalue, not scalar), split (two
eigenvalues in Z/5) and elliptic (no eigenvalue). It checks that the families have 4, 4, 6 and 10 classes, of sizes
1, 24, 30 and 20, so 4, 96, 180 and 200 elements, and 24 = q^2 - 1 classes in all. The bands are drawn with these
widths, and the ticks inside a band separate its classes.
"""

import itertools

from mhb.figlib import FULL, figure, tint

Q = 5
G = [m for m in itertools.product(range(Q), repeat=4) if (m[0] * m[3] - m[1] * m[2]) % Q]
assert len(G) == (Q * Q - 1) * (Q * Q - Q) == 480


def mul(a, b):
    return ((a[0] * b[0] + a[1] * b[2]) % Q, (a[0] * b[1] + a[1] * b[3]) % Q,
            (a[2] * b[0] + a[3] * b[2]) % Q, (a[2] * b[1] + a[3] * b[3]) % Q)


def inv(a):
    d = pow((a[0] * a[3] - a[1] * a[2]) % Q, -1, Q)
    return ((a[3] * d) % Q, (-a[1] * d) % Q, (-a[2] * d) % Q, (a[0] * d) % Q)


def family(m):
    tr, det = (m[0] + m[3]) % Q, (m[0] * m[3] - m[1] * m[2]) % Q
    roots = [x for x in range(Q) if (x * x - tr * x + det) % Q == 0]
    if m[1] == 0 and m[2] == 0 and m[0] == m[3]:
        return 0
    if len(roots) == 1:
        return 1
    return 2 if roots else 3


seen, CLASSES = set(), []
for g in G:
    if g not in seen:
        k = {mul(mul(x, g), inv(x)) for x in G}
        seen |= k
        CLASSES.append((family(g), len(k)))
assert len(CLASSES) == Q * Q - 1
FAM = [sorted(n for f, n in CLASSES if f == i) for i in range(4)]
assert FAM == [[1] * 4, [24] * 4, [30] * 6, [20] * 10]
WIDTH = [sum(f) for f in FAM]
assert WIDTH == [4, 96, 180, 200] and sum(WIDTH) == len(G)

ALT = ("A horizontal bar of 480 elements in four bands. A thin band of 4 scalar elements, a band of 96 elements in "
       "one block with 4 classes, a band of 180 split elements with 6 classes and a band of 200 elliptic elements "
       "with 10 classes. Ticks inside each band separate the classes. The labels under the bands are 4 times 1, "
       "4 times 24, 6 times 30 and 10 times 20.")
NAMES = ["scalar", "one block", "split", "elliptic"]
COUNTS = [r"4 \cdot 1", r"4 \cdot 24", r"6 \cdot 30", r"10 \cdot 20"]
COLS = ["series1", "series2", "series3", "series4"]


@figure("a8-mck-gl2-classes", size=(FULL, 1.3), alt=ALT)
def classes(c):
    unit, h = 13.0 / len(G), 0.9
    x = 0.0
    for i in range(4):
        x1 = x + WIDTH[i] * unit
        c.polygon([(x, 0), (x1, 0), (x1, h), (x, h)], color="ink", width=0.5, fill=tint(COLS[i], 0.7))
        t = x
        for n in FAM[i][:-1]:
            t += n * unit
            c.segment((t, 0.15), (t, h - 0.15), color=COLS[i], width=0.6)
        mid = (x + x1) / 2 if i else x
        c.text((mid, h + 0.3), NAMES[i], pos="center", size="footnotesize")
        c.label((mid, -0.35), COUNTS[i], pos="center", size="footnotesize")
        x = x1
