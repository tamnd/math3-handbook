"""G17, Chapter 3, fig:grow-grigorchuk.

The numbers log_2 b(n) for n = 1, ..., 16 in Z^2, in the lamplighter group L_2 and in the group of Grigorchuk, (a) over
log_2 n and (b) over n. The program computes the balls. The dashed line has the slope log_2 of the golden ratio.
"""

import math

from mhb.figlib import FULL, figure

N = 16


def balls(one, generators, times):
    """The numbers b(0), ..., b(N) of the group with the product `times`."""
    seen, sphere, out = {one}, [one], [1]
    for _ in range(N):
        new = []
        for g in sphere:
            for s in generators:
                h = times(g, s)
                if h not in seen:
                    seen.add(h)
                    new.append(h)
        sphere = new
        out.append(out[-1] + len(new))
    return out


LEVEL = 8   # the group of Grigorchuk acts on the words with LEVEL letters; this is enough for n <= 16


def tree_map(kind):
    """The permutation of the words with LEVEL letters for a, b, c or d, as bytes. The first letter is the top bit."""
    size = 1 << LEVEL
    if kind == "a":
        return bytes(w ^ (size >> 1) for w in range(size))
    quiet = {"b": 2, "c": 1, "d": 0}[kind]   # the number of ones, modulo 3, after which the map does nothing
    out = []
    for w in range(size):
        k = 0
        while k < LEVEL and w >> (LEVEL - 1 - k) & 1:
            k += 1
        flip = k + 1 < LEVEL and k % 3 != quiet   # the word is 1^k 0 u, and the first letter of u changes
        out.append(w ^ (1 << (LEVEL - 2 - k)) if flip else w)
    return bytes(out)


Z2 = [2 * n * n + 2 * n + 1 for n in range(N + 1)]
L2 = balls((0, N), [(1, 0), (0, 1), (0, -1)], lambda g, h: (g[0] ^ (h[0] << g[1]), g[1] + h[1]))
GR = balls(bytes(range(1 << LEVEL)), [tree_map(k) for k in "abcd"], lambda g, s: g.translate(s))
SPHERES = [1, 4, 6, 12, 17, 28, 40, 68, 95, 156, 216, 356, 488, 772, 1054, 1660, 2240]
assert GR == [sum(SPHERES[:n + 1]) for n in range(N + 1)]
assert L2[:10] == [1, 4, 10, 22, 44, 84, 155, 278, 490, 850]
SLOPE = math.log2((1 + math.sqrt(5)) / 2)
assert round(SLOPE, 3) == 0.694
GROUPS = [(L2, "series3", "L_2"), (GR, "series4", r"\mathfrak{G}"), (Z2, "series1", r"\mathbb{Z}^2")]
ALT = ("Two pictures of three rows of dots. On the left, over the logarithm of n, the dots of Z2 lie near a line, and "
       "the dots of the lamplighter group and of the group of Grigorchuk bend upwards. On the right, over n, the dots "
       "of the lamplighter group follow a dashed line, and the two other rows bend downwards.")


@figure("g17-grow-grigorchuk", size=(FULL, 2.6), panels=2, share=False, aspect="free", alt=ALT)
def grigorchuk(a, b):
    a.view(-0.02, 4.75, -0.3, 16.2)
    b.view(-0.1, 19.0, -0.3, 16.2)
    ticks = dict(yticks=[4, 8, 12], ylabel=r"\log_2 b(n)", zero="")
    a.axes(0, 4, 0, 14.6, xlabel=r"\log_2 n", xticks=[1, 2, 3, 4], over=0.4, **ticks)
    b.axes(0, 16, 0, 14.6, xlabel="n", xticks=[4, 8, 12, 16], over=1.2, **ticks)
    end = math.log2(L2[N]) + 0.8
    b.path([(3, end - 13 * SLOPE), (16, end)], color="muted", width=0.9, dash="dashed")
    for ball, color, name in GROUPS:
        for c, f in ((a, math.log2), (b, float)):
            pts = [(f(n), math.log2(ball[n])) for n in range(1, N + 1)]
            c.scatter(pts, color=color, r=1.6)
            c.label(pts[-1], name, pos="right", color=color, gap=4)
