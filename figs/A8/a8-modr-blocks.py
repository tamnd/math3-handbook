"""A8, Chapter 11, fig:modr-blocks. The blocks of S_4 at p = 2 and p = 3, read off the decomposition matrix.

The program joins an ordinary character to a simple module when the entry of D is nonzero, and finds the connected
components of this graph. The components are the blocks: one block at p = 2, and three blocks at p = 3, namely
{1, sgn, chi_2}, {chi_3} and {chi_3'}.
"""

from mhb.figlib import FULL, figure, tint

CHARS = ["1", r"\operatorname{sgn}", r"\chi_2", r"\chi_3", r"\chi_3'"]
D = {2: [[1, 0], [1, 0], [0, 1], [1, 1], [1, 1]],
     3: [[1, 0, 0, 0], [0, 1, 0, 0], [1, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]}
SIMPLES = {2: ["1", "V_0"], 3: ["1", r"\operatorname{sgn}", "W", "W'"]}


def components(M):
    n, m = len(M), len(M[0])
    parent = list(range(n + m))

    def find(a):
        while parent[a] != a:
            a = parent[a]
        return a

    for i in range(n):
        for j in range(m):
            if M[i][j]:
                parent[find(i)] = find(n + j)
    groups = {}
    for v in range(n + m):
        groups.setdefault(find(v), []).append(v)
    return sorted(groups.values())


BLOCKS = {p: components(D[p]) for p in (2, 3)}
assert BLOCKS[2] == [[0, 1, 2, 3, 4, 5, 6]]
assert BLOCKS[3] == [[0, 1, 2, 5, 6], [3, 7], [4, 8]]

ALT = ("Two panels. Left, p = 2: the five characters 1, sgn, chi_2, chi_3, chi_3' in a top row and the simple "
       "modules 1 and V_0 in a bottom row, joined by lines where the decomposition number is nonzero, all inside "
       "one tinted box. Right, p = 3: the same characters above the simples 1, sgn, W, W'; three tinted boxes, "
       "around 1, sgn, chi_2 with the simples 1 and sgn, around chi_3 with W, and around chi_3' with W'.")


def panel(c, x0, p, col):
    M, n, m = D[p], 5, len(D[p][0])
    top = [(x0 + 1.1 * i, 2.4) for i in range(n)]
    if p == 2:
        bot = [(x0 + 1.65 + 1.1 * j, 0.7) for j in range(m)]
    else:
        bot = [(top[i][0], 0.7) for i in (0, 1, 3, 4)]
    for comp in BLOCKS[p]:
        pts = [top[v] if v < n else bot[v - n] for v in comp]
        xs = [q[0] for q in pts]
        c.rounded_rect(min(xs) - 0.45, 0.0, max(xs) + 0.45, 3.15, 0.2, color=col, width=0.6, fill=tint(col, 0.85))
    for i in range(n):
        for j in range(m):
            if M[i][j]:
                c.segment(top[i], bot[j], color="muted", width=0.6)
    for i, q in enumerate(top):
        c.point(q, CHARS[i], pos="above", r=1.6, size="footnotesize")
    for j, q in enumerate(bot):
        c.point(q, SIMPLES[p][j], pos="below", r=1.6, color=col, lcolor="ink", size="footnotesize")
    c.label((x0 + 2.2, -0.45), f"p = {p}", pos="center", size="footnotesize")


@figure("a8-modr-blocks", size=(FULL, 1.75), alt=ALT)
def blocks(c):
    c.view(-0.3, 13.1, -0.7, 3.5)
    panel(c, 0.5, 2, "series1")
    panel(c, 7.5, 3, "series2")
