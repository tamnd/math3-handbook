"""N13, Chapter 1, fig:hmx-rising-sun. The graph of F(x) = int_0^x f - 2x and its shadows.

The step function f has the values 0, 0, 1, 4, 0, 0, 3, 0 on [0, 8). The function F is linear on each step, with the
values 0, -2, -4, -5, -3, -5, -7, -6, -8 at 0, ..., 8. A point is in the shadow if a later point is higher. The shadows
are (1.5, 4) and (5.5, 7), of total length 4, and the integral of f over them is 8 = 2 * 4. The program finds the
shadows with the rule of the text and checks them on a fine grid.
"""

from mhb.figlib import FULL, figure

TABLE, ALPHA = (0, 0, 1, 4, 0, 0, 3, 0), 2
F = [0]
for v in TABLE:
    F.append(F[-1] + v - ALPHA)
assert F == [0, -2, -4, -5, -3, -5, -7, -6, -8]


def height(x):
    j = min(int(x), 7)
    return F[j] + (TABLE[j] - ALPHA) * (x - j)


SHADOWS = ((1.5, 4), (5.5, 7))
for i in range(1, 1600):
    x = i / 200
    if x in (1.5, 4, 5.5, 7):
        continue
    dark = max(height(k / 200) for k in range(i, 1601)) > height(x)
    assert dark == any(a < x < b for a, b in SHADOWS)
assert sum(b - a for a, b in SHADOWS) == 4
assert all(height(a) == height(b) for a, b in SHADOWS)


def integral(a, b):
    return sum(v * max(0, min(b, j + 1) - max(a, j)) for j, v in enumerate(TABLE))


assert [integral(a, b) for a, b in SHADOWS] == [5, 3] and 5 + 3 == ALPHA * 4

ALT = ("The graph of a piecewise linear function that falls from 0 at 0 to -8 at 8 with two peaks, at 4 and at 7. Dashed "
       "horizontal light rays come from the right. They touch the peaks and meet the graph again at 1.5 and at 5.5. "
       "The two valleys below the rays are shaded, and their intervals (1.5, 4) and (5.5, 7) are thick on the axis.")


@figure("n13-hmx-rising-sun", size=(FULL * 0.95, 2.2), aspect="auto", alt=ALT)
def rising(c):
    for a, b in SHADOWS:
        inner = [(k, F[k]) for k in range(9) if a < k < b]
        c.region([(a, height(a)), *inner, (b, height(b))], color="accent", k=0.3)
        c.segment((a, 0), (b, 0), color="accent", width=2.4)
        c.helper((a, 0), (a, height(a)))
        c.helper((b, 0), (b, height(b)))
        c.arrow((9.3, height(b)), (a + 0.08, height(b)), color="muted", width=0.7, dash="dashed")
    c.axes(0, 9.3, -8, 0, xlabel="x", ylabel="", xticks=[], yticks=[-8, -6, -3], over=0.3, zero="0")
    for a, b in SHADOWS:
        c.label((a, 0), f"{a}", pos="above", size="scriptsize", gap=3)
        c.label((b, 0), f"{b}", pos="above", size="scriptsize", gap=3)
    c.curve(list(enumerate(F)), color="ink", width=1.2)
    c.label((0.9, height(0.9)), "F", pos="below left", size="scriptsize", gap=3)
