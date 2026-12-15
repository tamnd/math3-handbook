"""F2, Chapter 1, fig:plf-truth-function-growth. The number 2^n of rows of a truth table against the number 2^(2^n) of truth functions, for n up to 5, on a log scale.

The program checks that the second number is 2 to the power of the first.
"""

import math

from mhb.figlib import HALF, figure

TEX = {"¬": r"\neg", "∧": r"\wedge", "∨": r"\vee", "→": r"\to", "↔": r"\leftrightarrow", "⊥": r"\bot"}


def official(t):
    """The official string of a formula given as a nested tuple: a variable, ("¬", a) or (c, a, b)."""
    if isinstance(t, str):
        return t
    if t[0] == "¬":
        return "¬" + official(t[1])
    return "(" + official(t[1]) + " " + t[0] + " " + official(t[2]) + ")"


def tex(t, outer=False):
    """The formula in LaTeX, with the outer parentheses left out unless outer is true."""
    def go(u):
        if isinstance(u, str):
            return TEX.get(u, u)
        if u[0] == "¬":
            return r"\neg " + go(u[1])
        return "(" + go(u[1]) + " " + TEX[u[0]] + " " + go(u[2]) + ")"
    s = go(t)
    return s[1:-1] if not outer and not isinstance(t, str) and t[0] != "¬" else s


def value(t, v):
    """The value of the formula under the assignment v, by recursion on the tuple."""
    if isinstance(t, str):
        return 0 if t == "⊥" else v[t]
    if t[0] == "¬":
        return 1 - value(t[1], v)
    a, b = value(t[1], v), value(t[2], v)
    return {"∧": min(a, b), "∨": max(a, b), "→": max(1 - a, b), "↔": int(a == b)}[t[0]]


def layout(t, x0=0.0, dx=1.0, dy=1.0):
    """The nodes of the formation tree as (subtree, (x, y), parent index), the leaves dx apart from left to right and
    each level dy below the one above; a node with two children sits midway between them."""
    nodes = []
    nxt = [x0]

    def go(u, depth, parent):
        i = len(nodes)
        nodes.append([u, None, parent])
        if isinstance(u, str):
            x = nxt[0]
            nxt[0] += dx
        else:
            xs = [nodes[go(c, depth + 1, i)][1][0] for c in u[1:]]
            x = sum(xs) / len(xs)
        nodes[i][1] = (x, -depth * dy)
        return i

    go(t, 0, None)
    return nodes


NS = [1, 2, 3, 4, 5]
ROWS = [2 ** n for n in NS]
FUNCS = [2 ** (2 ** n) for n in NS]
assert FUNCS == [4, 16, 256, 65536, 4294967296]
# the number of truth functions is 2 to the number of rows
assert all(f == 2 ** r for f, r in zip(FUNCS, ROWS))

ALT = ("A graph with n from 1 to 5 on the horizontal axis and a logarithmic vertical axis from 1 to 10 to the 10. "
       "One line of points, the number of rows of a truth table, 2 to the n, rises slowly from 2 to 32. The other "
       "line, the number of truth functions of n variables, 2 to the 2 to the n, rises from 4 to 16, 256, 65536 and "
       "about 4.3 times 10 to the 9.")


@figure("f2-plf-truth-function-growth", size=(HALF, 2.1), alt=ALT)
def growth(c):
    W, H, top = 5.0, 4.0, 10.0

    def m(n, y):
        return ((n - 1) / 4 * W, math.log10(y) / top * H)

    c.segment((0, 0), (W, 0), color="ink", width=0.5)
    c.segment((0, 0), (0, H), color="ink", width=0.5)
    for k in (0, 2, 4, 6, 8, 10):
        y = m(1, 10 ** k)[1]
        c.segment((0, y), (W, y), color="light", width=0.4)
        c.label((-0.1, y), f"10^{{{k}}}", pos="left", color="muted", size="footnotesize")
    for n in NS:
        c.label((m(n, 1)[0], -0.1), str(n), pos="below", color="muted", size="footnotesize")
    c.label((W / 2, -0.75), "n", pos="center")
    c.polyline([m(n, r) for n, r in zip(NS, ROWS)], color="ink", width=0.8)
    c.polyline([m(n, f) for n, f in zip(NS, FUNCS)], color="accent", width=1.2)
    for n, r, f in zip(NS, ROWS, FUNCS):
        c.point(m(n, r), color="ink")
        c.point(m(n, f), color="accent")
    c.label((m(4.6, 2 ** 5)[0], m(4.6, 2 ** 5)[1] + 0.3), "2^n", pos="center")
    c.label((m(3.6, 10 ** 6)[0] - 0.3, m(3.6, 10 ** 6)[1]), "2^{2^n}", pos="center", color="accent")
