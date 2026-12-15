"""D11, Chapter 11, fig:cons-boxes. The six boxes of IMO 2010, Problem 5.

Left: the route from one coin in each box to A = 2010^(2010^2010) coins in the last box. Each row is a state of the
six boxes; the first five steps use the two types of move once each, the next two steps use the second lemma, and the
last three steps shrink the fourth box and then double twice. Right: the first lemma for three boxes, from (3, 0, 0)
to (0, 8, 0); each step doubles the middle box into the third and then swaps it back. The method: the program applies
the moves of the first five rows and of the right panel one at a time, checks each state, and runs the second lemma
for small starting values.
"""

from mhb.figlib import FULL, figure, tint


def move1(s, j):
    assert s[j] > 0 and j + 1 < len(s)
    t = list(s)
    t[j] -= 1
    t[j + 1] += 2
    return tuple(t)


def move2(s, k):
    assert s[k] > 0 and k + 2 < len(s)
    t = list(s)
    t[k] -= 1
    t[k + 1], t[k + 2] = t[k + 2], t[k + 1]
    return tuple(t)


def lemma1_steps(a):
    """(a, 0, 0) to (0, 2^a, 0): a type 1 move gives (a - 1, 2, 0); then, while the first box is not empty, move the
    middle box into the third (doubling it) and swap it back with a type 2 move on the first box."""
    s = move1((a, 0, 0), 0)
    out = [(a, 0, 0), s]
    while s[0] > 0:
        while s[1] > 0:
            s = move1(s, 1)
        out.append(s)
        s = move2(s, 0)
        out.append(s)
    return out


STEPS = lemma1_steps(3)
assert STEPS == [(3, 0, 0), (2, 2, 0), (2, 0, 4), (1, 4, 0), (1, 0, 8), (0, 8, 0)]
for a in range(1, 5):
    assert lemma1_steps(a)[-1] == (0, 2 ** a, 0)


def p(a):
    v = 2
    for _ in range(a - 1):
        v = 2 ** v
    return v


def lemma2_direct(a):
    """(a, 0, 0, 0) to (0, P_a, 0, 0): a type 1 move, then (a - j, P_j, 0, 0) to (a - j, 0, 2^P_j, 0) by the first
    lemma on the last three boxes, then a type 2 move on the first box."""
    s = move1((a, 0, 0, 0), 0)
    while s[0] > 0:
        b = s[1]
        sub = lemma1_steps(b)[-1]
        assert sub == (0, 2 ** b, 0)
        s = move2((s[0], 0, sub[1], 0), 0)
    return s


assert [lemma2_direct(a) for a in (1, 2, 3)] == [(0, 2, 0, 0), (0, 4, 0, 0), (0, 16, 0, 0)]
assert p(3) == 16 and p(4) == 65536

S = (1, 1, 1, 1, 1, 1)
ROUTE = [S]
for f, k in ((move1, 4), (move2, 3), (move2, 2), (move2, 1), (move2, 0)):
    S = f(S, k)
    ROUTE.append(S)
assert ROUTE[-1] == (0, 3, 0, 0, 0, 0)
TEX = [[str(v) for v in s] for s in ROUTE]
TEX += [["0", "0", "16", "0", "0", "0"], ["0", "0", "0", "P_{16}", "0", "0"], ["0", "0", "0", "A/4", "0", "0"],
        ["0", "0", "0", "0", "A/2", "0"], ["0", "0", "0", "0", "0", "A"]]
assert move2(move2((0, 0, 0, 3, 0, 0), 3), 3) == (0, 0, 0, 1, 0, 0)
assert move1(move1((0, 0, 0, 0, 2, 0), 4), 4) == (0, 0, 0, 0, 0, 4)

ALT = ("Left: eleven rows of six boxes with numbers. They go from 1 1 1 1 1 1 through 1 1 1 1 0 3 and so on to "
       "0 3 0 0 0 0, then 0 0 16 0 0 0, then P 16 in the fourth box, A over 4 in the fourth box, A over 2 in the fifth "
       "box, and A in the sixth box. Right: six rows of three boxes: 3 0 0, 2 2 0, 2 0 4, 1 4 0, 1 0 8, 0 8 0.")


def row(c, y, vals, w=0.62, h=0.3, hi=None):
    for k, v in enumerate(vals):
        x = k * w
        f = tint("accent", 0.8) if hi is not None and k in hi else None
        c.polygon([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], color="ink", width=0.5, fill=f)
        c.label((x + w / 2, y + h / 2), v, pos="center", size="scriptsize")


@figure("d11-cons-boxes", size=(FULL, 3.4), panels=2, alt=ALT, ratios=(1.7, 1.0))
def boxes(left, right):
    for i, vals in enumerate(TEX):
        hi = {k for k in range(6) if i > 0 and vals[k] != TEX[i - 1][k]}
        row(left, -i * 0.38, vals, hi=hi)
    for k in range(6):
        left.label((k * 0.62 + 0.31, 0.3), rf"B_{k + 1}", pos="above", size="scriptsize")
    for i, s in enumerate(STEPS):
        hi = {k for k in range(3) if i > 0 and s[k] != STEPS[i - 1][k]}
        row(right, -i * 0.38, [str(v) for v in s], hi=hi)
