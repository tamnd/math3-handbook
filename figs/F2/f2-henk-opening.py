"""F2, Chapter 7, fig:henk-opening. The term model of the theory {f(f(f(c))) = c} in the language with one constant c
and one unary function symbol f. The closed terms f^n(c) fall into three classes, by n modulo 3, and f maps each
class to the next one.

The program computes the classes of the terms f^0(c) up to f^8(c) with a small union-find: it joins f^3(c) to c and
then closes under f (if s and t are joined, so are f(s) and f(t)), and checks that the classes are the residues of n
modulo 3 and that f maps class n to class n + 1 modulo 3.
"""

from mhb.figlib import FULL, figure

N = 9
parent = list(range(N))


def find(i):
    while parent[i] != i:
        i = parent[i]
    return i


def union(i, j):
    a, b = find(i), find(j)
    if a != b:
        parent[max(a, b)] = min(a, b)
        return True
    return False


union(3, 0)
changed = True
while changed:
    changed = False
    for i in range(N - 1):
        for j in range(N - 1):
            if find(i) == find(j) and union(i + 1, j + 1):
                changed = True
CLASSES = {}
for i in range(N):
    CLASSES.setdefault(find(i), []).append(i)
assert sorted(CLASSES.values()) == [[0, 3, 6], [1, 4, 7], [2, 5, 8]]
for i in range(N - 1):
    assert find(i + 1) == find((i + 1) % 3)


def term(n):
    if n == 0:
        return "c"
    if n == 1:
        return "f(c)"
    return rf"f^{{{n}}}(c)"


ALT = ("Three rounded boxes in a row. The first box holds c, f cubed of c, f to the sixth of c, and dots. The second box "
       "holds f of c, f to the fourth of c, f to the seventh of c, and dots. The third box holds f squared of c, f to "
       "the fifth of c, f to the eighth of c, and dots. An arrow labelled f goes from the first box to the second, "
       "another from the second to the third, and a third arrow, below the boxes, goes from the third box back to the "
       "first. Under the boxes: the theory f cubed of c equals c.")

H_IN = 1.85


@figure("f2-henk-opening", size=(FULL, H_IN), alt=ALT)
def opening(c):
    W, H = (FULL - 0.12) * 2.54, (H_IN - 0.12) * 2.54
    c.view(0, W, 0, H)
    bw, gap = 2.6, 1.6
    x0 = (W - 3 * bw - 2 * gap) / 2
    top, bot = H - 0.1, 1.45
    xs = [x0 + k * (bw + gap) for k in range(3)]
    for k, x in enumerate(xs):
        c.rounded_rect(x, bot, x + bw, top, 0.2, color="accent", width=0.6)
        for r, n in enumerate(CLASSES[k]):
            c.label((x + bw / 2, top - 0.42 - 0.5 * r), term(n), pos="center", size="small")
        c.label((x + bw / 2, bot + 0.3), r"\vdots", pos="center", size="small", color="muted")
    ym = (top + bot) / 2
    for k in range(2):
        c.arrow((xs[k] + bw + 0.1, ym), (xs[k + 1] - 0.1, ym), color="ink", label="f", pos="above", at=0.5)
    yb = bot - 0.45
    c.path([(xs[2] + bw / 2, bot - 0.08), (xs[2] + bw / 2, yb), (xs[0] + bw / 2, yb), (xs[0] + bw / 2, bot - 0.08)],
           color="ink", arrow="->")
    c.label((W / 2, yb), "f", pos="below", size="small")
    c.label((W / 2, 0.15), r"T = \{ f(f(f(c))) = c \}", pos="center", size="small", color="muted")
