"""N1, Chapter 7, fig:der-chain-rule-gears. The chain rule as a product of stretch factors.

Three number lines for x, u = g(x) = x^2 and y = f(u) = u^(3/2). The interval [1, 1.1] goes under g to [1, 1.21],
about 2 times as long, and then under f to [1, 1.331], about 3/2 times as long again. The composition is x^3 with
the derivative 3 at 1. The program checks the end points and the ratios of the lengths.
"""

from mhb.figlib import WIDE, figure, style

A, D = 1.0, 0.1
U1 = (A + D) ** 2
Y1 = U1 ** 1.5
assert abs(U1 - 1.21) < 1e-12 and abs(Y1 - 1.331) < 1e-12
assert abs((U1 - 1) / D - 2.1) < 1e-9 and abs((Y1 - 1) / (U1 - 1) - 0.331 / 0.21) < 1e-9
assert abs((Y1 - 1) / D - 3.31) < 1e-9

S = 8.0
ROWS = (("x", 0.0, A + D, "1.1"), ("u", -1.0, U1, "1.21"), ("y", -2.0, Y1, "1.331"))


@figure("n1-chain-rule-gears", size=(WIDE, 2.2), alt="Three horizontal number lines labelled x, u and y. On each a coloured interval starts at 1: of length 0.1 on the x-line, 0.21 on the u-line and 0.331 on the y-line. Arrows labelled g and f go from one line to the next.")
def chain_rule_gears(c):
    for name, y, end, text in ROWS:
        c.segment((0.9 * S, y), (1.45 * S, y), color="ink", width=style.AXIS)
        c.label((0.9 * S, y), name, pos="left", gap=4)
        for t in (1.0, 1.1, 1.2, 1.3, 1.4):
            c.tick((t * S, y), (0, 1))
            c.label((t * S, y), f"{t:.1f}", pos="below", size="footnotesize", gap=2.6)
        c.segment((1.0 * S, y), (end * S, y), color="accent", width=style.CURVE)
        c.point((end * S, y), color="accent", r=1.4)
        c.label((end * S, y), text, pos="above", size="footnotesize", color="accent", gap=3)
    c.arrow((0.83 * S, -0.1), (0.83 * S, -0.9), label=r"g,\ \times 2", pos="left", at=0.5)
    c.arrow((0.83 * S, -1.1), (0.83 * S, -1.9), label=r"f,\ \times \tfrac32", pos="left", at=0.5)
