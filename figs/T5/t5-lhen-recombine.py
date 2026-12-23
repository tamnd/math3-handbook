"""T5, Chapter 3, fig:lhen-recombine. Factors of x^6 - x^5 + 2x^4 + x^2 - x + 2 modulo 5, modulo 5^6 and over Z.

Polynomials are lists of coefficients, the constant term first. The program checks the three products and that the
factors modulo 5 have no root there.
"""

from mhb.figlib import FULL, figure, tint

F = [2, -1, 1, 0, 2, -1, 1]
MOD5 = [[2, 0, 1], [3, 0, 1], [2, -1, 1]]
LIFT = [[-1068, 0, 1], [1068, 0, 1], [2, -1, 1]]
OVERZ = [[1, 0, 0, 0, 1], [2, -1, 1]]


def mul(*fs):
    out = [1]
    for f in fs:
        new = [0] * (len(out) + len(f) - 1)
        for i, a in enumerate(out):
            for j, b in enumerate(f):
                new[i + j] += a * b
        out = new
    return out


assert mul(*OVERZ) == F
assert all((a - b) % 5 == 0 for a, b in zip(mul(*MOD5), F)) and all((a - b) % 5 ** 6 == 0 for a, b in zip(mul(*LIFT), F))
assert all((a - b) % 5 == 0 for f, g in zip(MOD5, LIFT) for a, b in zip(f, g))
assert all((f[0] + f[1] * x + f[2] * x * x) % 5 for f in MOD5 for x in range(5))
assert 2 * 4 ** 6 < 5 ** 6

ALT = ("Three rows of boxes joined by lines. Top, modulo 5: x^2 + 2, x^2 + 3 and x^2 - x + 2. Middle, modulo 5^6: "
       "x^2 - 1068, x^2 + 1068 and x^2 - x + 2. Bottom, over the integers: x^4 + 1 below the first two boxes and "
       "x^2 - x + 2 below the third.")


@figure("t5-lhen-recombine", size=(FULL, 2.2), aspect="auto", alt=ALT)
def plot(c):
    c.view(-1.9, 11.0, -0.6, 4.6)
    xs, half, h = [1.6, 5.2, 8.8], 1.45, 0.42
    top, mid, low = 4.0, 2.0, 0.0
    for x in xs:
        c.segment((x, top - h), (x, mid + h), color="muted", width=0.8)
    for x, x1 in ((xs[0], 3.0), (xs[1], 3.8), (xs[2], xs[2])):
        c.segment((x, mid - h), (x1, low + h), color="muted", width=0.8)
    boxes = [(x, top, t) for x, t in zip(xs, (r"x^2 + 2", r"x^2 + 3", r"x^2 - x + 2"))]
    boxes += [(x, mid, t) for x, t in zip(xs, (r"x^2 - 1068", r"x^2 + 1068", r"x^2 - x + 2"))]
    boxes += [(3.4, low, r"x^4 + 1"), (xs[2], low, r"x^2 - x + 2")]
    for x, y, t in boxes:
        c.rounded_rect(x - half, y - h, x + half, y + h, 0.15, color="accent", width=0.9,
                       fill=tint("accent", 0.6 if y == low else 0.85))
        c.label((x, y), t, pos="center", size="footnotesize")
    for y, t in ((top, r"\text{mod }5"), (mid, r"\text{mod }5^6"), (low, r"\text{over }\mathbb{Z}")):
        c.label((-1.0, y), t, pos="center", size="footnotesize", color="muted")
