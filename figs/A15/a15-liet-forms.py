"""A15, Chapter 9, fig:liet-forms. The values of x^2 - y^2 and x^2 - 2y^2 on the plane over F_5."""

from mhb.figlib import FULL, figure, tint

FORMS = [(1, "x^2 - y^2", 9), (2, "x^2 - 2y^2", 1)]
for k, _, zeros in FORMS:
    assert sum((x * x - k * y * y) % 5 == 0 for x in range(5) for y in range(5)) == zeros
ALT = ("Two squares of 25 cells with the coordinates x from 0 to 4 to the right and y from 0 to 4 upwards. Each cell has the value of the form. Left, for x squared "
       "minus y squared, nine cells with the value 0 are colored: the two diagonals of the plane, y = x and y = -x. Right, for x squared minus 2 y squared, only the "
       "cell of the origin has the value 0.")


@figure("a15-liet-forms", size=(FULL * 0.92, 2.3), alt=ALT)
def forms(c):
    for i, (k, name, _) in enumerate(FORMS):
        x0 = 7.2 * i
        for x in range(5):
            for y in range(5):
                v = (x * x - k * y * y) % 5
                a, b = x0 + x, y
                c.polygon([(a, b), (a + 1, b), (a + 1, b + 1), (a, b + 1)], fill=tint("accent", 0.7) if v == 0 else None, color="muted", width=0.6)
                c.label((a + 0.5, b + 0.5), str(v), pos="center", size="small", color="ink")
        for t in range(5):
            c.label((x0 + t + 0.5, -0.35), str(t), pos="center", size="scriptsize", color="muted")
            c.label((x0 - 0.35, t + 0.5), str(t), pos="center", size="scriptsize", color="muted")
        c.label((x0 + 5.35, -0.35), "x", pos="center", size="small")
        c.label((x0 - 0.35, 5.35), "y", pos="center", size="small")
        c.label((x0 + 2.5, 5.45), name, pos="center", size="small")
