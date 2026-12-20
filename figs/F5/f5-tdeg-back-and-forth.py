"""F5, Chapter 11, fig:tdeg-back-and-forth. The first 10 steps of BackForth for the even numbers and the multiples
of 3.

The top row holds 0, ..., 17 with the even numbers shaded, and the bottom row 0, ..., 11 with the multiples of 3
shaded. Each match (x, y) is a line from x down to y, solid for a forth step and dashed for a back step, with its
step number. The program runs back_forth, the mirror of BackForth in simple.go, with the maps F and G, and checks
the matches and the chain of step 3.
"""

from f5tdeg import back_forth

from mhb.figlib import FULL, figure, tint


def f(x):
    return x + x // 2


def g(y):
    return 2 * y if y % 3 == 0 else 2 * y + 1


for x in range(200):
    assert (x % 2 == 0) == (f(x) % 3 == 0) and (x % 3 == 0) == (g(x) % 2 == 0)
assert len({f(x) for x in range(200)}) == 200 and len({g(x) for x in range(200)}) == 200
MATCHES = back_forth(f, g, 10)
assert [(x, y, b) for x, y, b, _ in MATCHES] == [
    (0, 0, False), (3, 1, True), (1, 4, False), (5, 2, True), (2, 3, False), (11, 5, True), (4, 6, False),
    (15, 7, True), (6, 9, False), (17, 8, True)]
assert MATCHES[2][3] == [1, 4] and f(1) == 1 and f(3) == 4
TOP, BOT = range(18), range(12)
assert max(x for x, *_ in MATCHES) == TOP[-1] and max(y for _, y, *_ in MATCHES) < BOT[-1]

ALT = ("Two rows of numbered cells. The top row, 0 to 17, has the even numbers shaded; the bottom row, 0 to 11, has "
       "the multiples of 3 shaded. Ten lines join matched pairs, each with its step number: 1 joins 0 to 0, 2 "
       "joins 3 to 1, 3 joins 1 to 4, 4 joins 5 to 2, 5 joins 2 to 3, 6 joins 11 to 5, 7 joins 4 to 6, 8 joins 15 "
       "to 7, 9 joins 6 to 9 and 10 joins 17 to 8. Odd steps are solid, even steps dashed.")

CW, YT, YB, H = 0.5, 2.0, 0.0, 0.4


def row(c, cells, y, shaded):
    for x in cells:
        c.polygon([(x * CW, y), ((x + 1) * CW, y), ((x + 1) * CW, y + H), (x * CW, y + H)], color="ink",
                  width=0.4, fill=tint("accent", 0.8) if shaded(x) else None)
        c.label(((x + 0.5) * CW, y + H / 2), str(x), pos="center", size="scriptsize")


@figure("f5-tdeg-back-and-forth", size=(FULL, 1.8), alt=ALT)
def back_and_forth(c):
    c.view(-1.3, 9.2, -0.4, 2.8)
    row(c, TOP, YT, lambda x: x % 2 == 0)
    row(c, BOT, YB, lambda y: y % 3 == 0)
    c.label((-0.1, YT + H / 2), "A", pos="left")
    c.label((-0.1, YB + H / 2), "B", pos="left")
    for k, (x, y, back, _) in enumerate(MATCHES):
        p, q = ((x + 0.5) * CW, YT), ((y + 0.5) * CW, YB + H)
        c.segment(p, q, color="muted" if back else "accent", width=0.6, dash="dashed" if back else "solid")
        t = 0.3 if k % 2 == 0 else 0.7
        c.label((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])), str(k + 1), pos="center", size="scriptsize",
                halo=True, color="accent" if not back else "ink")
