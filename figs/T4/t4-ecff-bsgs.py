"""T4, Chapter 6, fig:ecff-bsgs.

Baby steps and giant steps for P = (6, 18) on y^2 = x^3 + x + 1 over F_101. The Hasse interval is [82, 122],
W = 20, 2W + 1 = 41 and m = 7. Giant steps start at 82 and add 7; baby steps j = 0, ..., 6 are drawn after the
last giant step 103. The program runs the search of alg:ecff-order: it stores jP for 0 <= j < 7 and walks
Q = (82 + 7k)P until -Q is some jP. It checks that the first success is k = 3, j = 2, so 105P = O.
"""

from mhb.figlib import FULL, figure

PR, A, B = 101, 1, 1
O = None


def add(p, q):
    if p is O:
        return q
    if q is O:
        return p
    if p[0] == q[0] and (p[1] + q[1]) % PR == 0:
        return O
    if p == q:
        m = (3 * p[0] * p[0] + A) * pow(2 * p[1], -1, PR) % PR
    else:
        m = (q[1] - p[1]) * pow(q[0] - p[0], -1, PR) % PR
    x = (m * m - p[0] - q[0]) % PR
    return (x, (m * (p[0] - x) - p[1]) % PR)


def mult(n, p):
    r, s = O, p
    while n:
        if n & 1:
            r = add(r, s)
        s, n = add(s, s), n >> 1
    return r


def neg(p):
    return O if p is O else (p[0], (-p[1]) % PR)


P = (6, 18)
assert (P[1] ** 2 - P[0] ** 3 - A * P[0] - B) % PR == 0
W, M = 20, 7
assert W * W <= 4 * PR < (W + 1) ** 2 and M * M >= 2 * W + 1 > (M - 1) ** 2
BABY = [mult(j, P) for j in range(M)]
HIT = None
for k in range(M):
    g = mult(PR + 1 - W + k * M, P)
    if neg(g) in BABY:
        HIT = (k, BABY.index(neg(g)))
        break
assert HIT == (3, 2)
assert mult(105, P) is O
GIANT = [82 + 7 * k for k in range(4)]

ALT = ("A horizontal number line from 82 to 122 with a tick at each integer and a longer one every 5. Above it, "
       "three arcs hop from 82 to 89, 89 to 96 and 96 to 103, each marked +7. Below it, from 103, small dots mark "
       "103 to 109, the baby steps j = 0 to 6, labelled j = 0, ..., 6. The dot at 105 is filled in a second colour "
       "and labelled 105P = O.")


@figure("t4-ecff-bsgs", size=(FULL, 1.35), aspect="auto", alt=ALT)
def bsgs(c):
    c.view(79, 125, -2.3, 2.3)
    c.segment((81, 0), (123, 0), color="ink", width=0.6)
    for t in range(82, 123):
        h = 0.32 if t % 5 == 0 or t in (82, 122) else 0.15
        c.segment((t, -h), (t, h), color="muted", width=0.4)
    for t in (82, 90, 100, 110, 122):
        c.label((t, -0.35), str(t), pos="below", size="scriptsize")
    for g0, g1 in zip(GIANT, GIANT[1:]):
        arc = [(g0 + 7 * t / 20, 0.3 + 1.6 * (t / 20) * (1 - t / 20) * 4 / 4) for t in range(21)]
        c.path(arc, color="series1", width=0.7, arrow="->", smooth=True)
        c.label(((g0 + g1) / 2, 0.95), "+7", pos="center", color="series1", size="scriptsize")
    for g in GIANT:
        c.point((g, 0), color="series1", r=1.8)
    for j in range(M):
        x = 103 + j
        hit = j == HIT[1]
        c.point((x, -1.1), color="series2" if hit else "muted", r=1.6 if hit else 1.1, hollow=not hit)
    c.label((109.4, -1.1), r"j = 0, \dots, 6", pos="right", color="muted", size="scriptsize")
    c.label((105, -1.25), "105P = O", pos="below", color="series2", size="scriptsize")
