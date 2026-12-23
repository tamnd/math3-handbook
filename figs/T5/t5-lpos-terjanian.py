"""T5, Chapter 10, fig:lpos-terjanian. The 18 variables of Terjanian's form in six blocks with their factors.

The program checks the values of the block h modulo 4 and modulo 16 for all residues.
"""

import itertools

from mhb.figlib import FULL, figure


def h(x, y, z):
    return (x * y * z * (x + y + z) + x * x * y * y + y * y * z * z + z * z * x * x - x ** 4 - y ** 4 - z ** 4)


for v in itertools.product(range(4), repeat=3):
    if any(x % 2 for x in v):
        assert h(*v) % 4 == 3
for v in itertools.product(range(0, 16, 2), repeat=3):
    assert h(*v) % 16 == 0

ALT = ("Two rows with three blocks each. Each block has three dots for three variables. The upper blocks have the "
       "variables x_1 to x_9 and the factor 1. The lower blocks have the variables x_10 to x_18 and the factor 4. A plus "
       "sign stands between the blocks.")


@figure("t5-lpos-terjanian", size=(FULL, 2.2), aspect="auto", alt=ALT)
def plot(c):
    c.view(-1.5, 12.0, -0.5, 4.2)
    for row, (factor, y) in enumerate((("1", 2.4), ("4", 0.0))):
        for k in range(3):
            x0 = 4.2 * k
            c.region([(x0, y - 0.2), (x0 + 3.3, y - 0.2), (x0 + 3.3, y + 1.4), (x0, y + 1.4)],
                     color="accent" if row == 0 else "muted", edge="accent" if row == 0 else "muted", width=0.9)
            for i in range(3):
                c.point((x0 + 0.65 + i, y + 0.9), color="ink", r=2.0)
                c.label((x0 + 0.65 + i, y + 0.3), f"x_{{{9 * row + 3 * k + i + 1}}}", pos="center", size="footnotesize",
                        gap=0)
            if k < 2:
                c.label((x0 + 3.75, y + 0.6), "+", pos="center", size="footnotesize", gap=0)
        c.label((-0.75, y + 0.6), rf"{factor}\,\cdot", pos="center", size="normalsize", gap=0)
