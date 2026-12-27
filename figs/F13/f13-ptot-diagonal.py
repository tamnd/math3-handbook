"""F13, Chapter 5, fig:ptot-diagonal. The table of the provably total programs, and the function on the diagonal plus 1.
"""

from mhb.figlib import FULL, figure, tint

ROWS = [("0", lambda n: 0), ("n + 1", lambda n: n + 1), ("2n", lambda n: 2 * n), ("n^2", lambda n: n * n),
        ("2^n", lambda n: 2 ** n)]
K = len(ROWS)
D = [f(n) + 1 for n, (_, f) in enumerate(ROWS)]
assert D == [1, 3, 5, 10, 17]
assert all(D[n] != f(n) for n, (_, f) in enumerate(ROWS))

HI = 2.35
ALT = ("A table with the columns 0 to 4. The rows are the programs e 0 to e 4, for the functions 0, n + 1, 2n, n squared and "
       "2 to the n, and a last row of dots. The cells on the diagonal are shaded. They hold 0, 2, 4, 9 and 16. A separate row "
       "at the bottom is the function d, with the values 1, 3, 5, 10 and 17.")


@figure("f13-ptot-diagonal", size=(FULL, HI), alt=ALT)
def diagonal(c):
    W, H = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, W, 0, H)
    x0, dx, dy, top = 4.6, 1.45, 0.72, H - 0.35
    left = 0.6

    def x(n):
        return x0 + dx * (n + 0.5)

    c.label((left, top), r"\text{program}", pos="right", size="footnotesize", gap=0)
    c.label((left + 1.9, top), r"\text{function}", pos="right", size="footnotesize", gap=0)
    for n in range(K):
        c.label((x(n), top), f"n = {n}" if n == 0 else str(n), pos="center", size="footnotesize")
    c.segment((left, top - 0.3), (x0 + dx * (K + 0.6), top - 0.3), width=0.5)
    for i, (name, f) in enumerate(ROWS):
        y = top - 0.3 - dy * (i + 0.5)
        c.label((left + 0.2, y), f"e_{i}", pos="right", size="small", gap=0)
        c.label((left + 1.9, y), name, pos="right", size="small", gap=0)
        for n in range(K):
            if n == i:
                c.polygon([(x(n) - dx / 2, y - dy / 2), (x(n) + dx / 2, y - dy / 2), (x(n) + dx / 2, y + dy / 2),
                           (x(n) - dx / 2, y + dy / 2)], fill=tint("accent", 0.75), color="accent", width=0.6)
            c.label((x(n), y), str(f(n)), pos="center", size="small")
        c.label((x(K) - 0.25, y), r"\cdots", pos="center", size="small", color="muted")
    y = top - 0.3 - dy * (K + 0.35)
    c.label((x(0), y), r"\vdots", pos="center", size="small", color="muted")
    c.label((left + 0.35, y), r"\vdots", pos="center", size="small", color="muted")
    y -= 0.45
    c.segment((left, y), (x0 + dx * (K + 0.6), y), width=0.5)
    y -= 0.38
    c.label((left + 0.2, y), "d", pos="right", size="small", color="accent", gap=0)
    c.text((left + 1.9, y), "diagonal plus 1", pos="right", size="small", color="accent", gap=0)
    for n in range(K):
        c.label((x(n), y), str(D[n]), pos="center", size="small", color="accent")
    c.label((x(K) - 0.25, y), r"\cdots", pos="center", size="small", color="muted")
