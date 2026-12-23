"""T5, Chapter 11, fig:lqfm-quaternion. The levels of the division algebra with i^2 = 5, j^2 = 2 over Q_2.

The program multiplies in the basis 1, i, j, ij and computes the valuation w of the norm.
"""

from mhb.figlib import FULL, figure

A, B = 5, 2


def mul(x, y):
    (a0, a1, a2, a3), (b0, b1, b2, b3) = x, y
    return (a0 * b0 + A * a1 * b1 + B * a2 * b2 - A * B * a3 * b3, a0 * b1 + a1 * b0 - B * a2 * b3 + B * a3 * b2,
            a0 * b2 + a2 * b0 + A * a1 * b3 - A * a3 * b1, a0 * b3 + a3 * b0 + a1 * b2 - a2 * b1)


def w(x):
    n = x[0] ** 2 - A * x[1] ** 2 - B * x[2] ** 2 + A * B * x[3] ** 2
    return (n & -n).bit_length() - 1


ONE, I, J = (1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0)
IJ = mul(I, J)
assert mul(I, I) == (A, 0, 0, 0) and mul(J, J) == (B, 0, 0, 0) and IJ == (0, 0, 0, 1) and mul(J, I) == (0, 0, 0, -1)
assert mul(mul(I, J), IJ) == mul(I, mul(J, IJ))
LEVELS = [(("1", ONE), ("i", I)), (("j", J), ("ij", IJ))]
for k in range(2, 5):
    LEVELS.append(tuple(((f"{2 ** (k // 2)}" + s).replace("21", "2").replace("41", "4"),
                         tuple(2 ** (k // 2) * t for t in v)) for s, v in LEVELS[k % 2]))
assert all(w(v) == k for k, row in enumerate(LEVELS) for _, v in row)
assert all(mul(v, J) == next(u for _, u in LEVELS[k + 1] if u[2 - 2 * (k % 2) + s] != 0)
           for k in range(4) for s, (_, v) in enumerate(LEVELS[k]))

ALT = ("Five levels with the numbers w = 0 to 4. On level 0 are 1 and i, on level 1 are j and ij, on level 2 are 2 and "
       "2i, on level 3 are 2j and 2ij, on level 4 are 4 and 4i. Arrows from each element go one level up, for the "
       "multiplication by j. Two longer dashed arrows from level 0 to level 2 are the multiplication by 2.")


@figure("t5-lqfm-quaternion", size=(4.3, 2.5), aspect="auto", alt=ALT)
def plot(c):
    c.view(-3.0, 8.4, -0.55, 5.05)
    c.text((-2.2, 4.75), "level $w$", size="footnotesize", color="muted", gap=0)
    for k, row in enumerate(LEVELS):
        c.segment((-1.7, k), (8.2, k), color="light", width=0.5)
        c.label((-2.2, k), str(k), pos="center", size="footnotesize", color="muted", gap=0)
        for s, (name, _) in enumerate(row):
            x = 1.2 + 4.0 * s + (1.4 if k % 2 else 0)
            c.label((x, k), name, pos="center", size="small", gap=0, halo=True)
            if k < 4:
                d = 1.4 if k % 2 == 0 else -1.4
                c.arrow((x + 0.22 * d, k + 0.22), (x + 0.78 * d, k + 0.78), color="ink", width=0.9)
                if s == 0 and k == 0:
                    c.label((x + 0.5 * d + 0.25, k + 0.42), r"\cdot\, j", pos="right", size="scriptsize", gap=0)
    for s in range(2):
        x = 1.2 + 4.0 * s
        c.arrow((x - 0.0, 0.3), (x, 1.7), color="accent", width=0.9, dash="dashed")
    c.label((1.0, 1.0), r"\cdot\, 2", pos="left", size="scriptsize", color="accent", gap=0, halo=True)
