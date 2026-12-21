"""C3, Chapter 3, fig:luc-blocked. One step of right-looking blocked LU on a matrix of order n with the block
size b, after one earlier step.

The picture is drawn to scale with n = 12 and b = 3, so the finished part has width b = 3. The program checks
the areas: the panel has (n - b) b entries, U_12 has b (n - 2b) and the trailing block (n - 2b)^2, and with the
finished part they cover the n^2 entries."""

from mhb.figlib import WIDE, figure

N, B = 12, 3
F = B
AREA = {"final": N * N - (N - F) ** 2, "panel": (N - F) * B, "U12": B * (N - F - B), "A22": (N - F - B) ** 2}
assert sum(AREA.values()) == N * N


def rect(x0, y0, x1, y1):
    """A rectangle in matrix coordinates: columns x0..x1 and rows y0..y1 from the top."""
    return [(x0, N - y1), (x1, N - y1), (x1, N - y0), (x0, N - y0)]


ALT = ("A square matrix divided into parts. The first block row and block column, along the top and the "
       "left, are white and marked final. Below and right of them, a narrow column of width b is shaded in the "
       "accent colour and holds L_11 on top of L_21. To its right, a strip of height b is a light tint of the "
       "accent and holds U_12. The remaining square at the bottom right is grey and holds A_22 - L_21 U_12.")


@figure("c3-luc-blocked", size=(WIDE, 2.4), alt=ALT)
def blocked(c):
    c.path(rect(0, 0, N, N), color="ink", width=0.6, closed=True)
    c.region(rect(F, F, F + B, F + B), color="accent", k=0.25, edge="ink", width=0.5)
    c.region(rect(F, F + B, F + B, N), color="accent", k=0.45, edge="ink", width=0.5)
    c.region(rect(F + B, F, N, F + B), color="accent", k=0.8, edge="ink", width=0.5)
    c.region(rect(F + B, F + B, N, N), color="muted", k=0.65, edge="ink", width=0.5)
    c.label((F + B / 2, N - F - B / 2), "L_{11}", pos="center", gap=0)
    c.label((F + B / 2, (N - F - B) / 2), "L_{21}", pos="center", gap=0)
    c.label((F + B + (N - F - B) / 2, N - F - B / 2), "U_{12}", pos="center", gap=0)
    c.label((F + B + (N - F - B) / 2, (N - F - B) / 2), r"A_{22} - L_{21} U_{12}", pos="center", gap=0, size="small")
    c.label((F / 2, (N - F) / 2), "final", pos="center", math=False, color="muted", gap=0, size="footnotesize")
    c.label((N / 2, N - F / 2), "final", pos="center", math=False, color="muted", gap=0, size="footnotesize")
    c.brace((F, N + 0.2), (F + B, N + 0.2), "b", amplitude=4)
    c.brace((N + 0.2, N - F), (N + 0.2, N - F - B), "b", amplitude=4)
