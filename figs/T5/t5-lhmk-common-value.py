"""T5, Chapter 12, fig:lhmk-common-value. The square classes that x^2 + 3y^2 and 5z^2 + 7w^2 represent at five places.

The program lists the values of both forms on vectors of small integers and reduces them to square classes.
"""

from itertools import product

from mhb.figlib import FULL, figure

FORMS = [(1, 3), (5, 7)]
NAMES = ["x^2 + 3y^2", "5z^2 + 7w^2"]
CLASSES = {0: [1, -1], 2: [1, 3, 5, 7, 2, 6, 10, 14], 3: [1, 2, 3, 6], 5: [1, 2, 5, 10], 7: [1, 3, 7, 21]}


def square_class(n, v):
    if v == 0:
        return 1 if n > 0 else -1
    k = 0
    while n % v == 0:
        n, k = n // v, k + 1
    if v == 2:
        return (n % 8) * (2 if k % 2 else 1)
    unit = 1 if any((x * x - n) % v == 0 for x in range(1, v)) else CLASSES[v][1]
    return unit * (v if k % 2 else 1)


TAKEN = {(i, v): {square_class(a * x * x + b * y * y, v) for x, y in product(range(60), repeat=2) if (x, y) != (0, 0)}
         for i, (a, b) in enumerate(FORMS) for v in CLASSES}
THREE = {v: square_class(3, v) for v in CLASSES}
for (i, v), taken in TAKEN.items():
    assert taken <= set(CLASSES[v]) and THREE[v] in taken
SIZES = {key: len(taken) for key, taken in TAKEN.items()}
assert [SIZES[0, v] for v in CLASSES] == [1, 4, 2, 2, 4] and [SIZES[1, v] for v in CLASSES] == [1, 4, 4, 2, 2]

ALT = ("Two rows of boxes for x^2 + 3y^2 and 5z^2 + 7w^2, in blocks for the places infinity, 2, 3, 5 and 7. Each box is a "
       "square class. Filled boxes are classes that the form represents. The class of 3 has a thick frame at each place, "
       "and its box is filled in both rows.")


@figure("t5-lhmk-common-value", size=(FULL, 1.75), aspect="auto", alt=ALT)
def plot(c):
    c.view(-5.0, 24.6, -0.2, 5.0)
    x0 = 0.0
    for i, name in enumerate(NAMES):
        c.label((-0.3, 2.1 - 1.6 * i), name, pos="left", size="footnotesize", gap=0)
    for v, classes in CLASSES.items():
        c.label((x0 + len(classes) / 2, 4.55), rf"v = {v or chr(92) + 'infty'}", pos="center", size="footnotesize", gap=0)
        for k, s in enumerate(classes):
            x = x0 + k
            c.label((x + 0.5, 3.35), str(s), pos="center", size="scriptsize", color="ink" if s == THREE[v] else "muted",
                    gap=0)
            for i in range(2):
                y = 1.6 - 1.6 * i
                box = [(x, y), (x + 1, y), (x + 1, y + 1), (x, y + 1)]
                if s in TAKEN[i, v]:
                    c.region(box, color="accent", k=0.45)
                c.polygon(box, color="muted", width=0.5)
        for i in range(2):
            x, y = x0 + classes.index(THREE[v]), 1.6 - 1.6 * i
            c.polygon([(x, y), (x + 1, y), (x + 1, y + 1), (x, y + 1)], color="ink", width=1.6)
        x0 += len(classes) + 0.6
