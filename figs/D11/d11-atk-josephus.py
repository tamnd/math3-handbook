"""D11, Chapter 1, fig:atk-josephus. The Josephus circle of ten people, and the survivor J(n) for n up to 40.

Left: ten people round a circle; next to each person who leaves is the turn at which that person leaves, and the
survivor, 5, is in the accent. Right: the points (n, J(n)). The method: the program plays the game with a list, as
examples/D11/smallcases does, checks J(10) = 5 and the order 2, 4, 6, 8, 10, 3, 7, 1, 9, and checks J(n) = 2l + 1
for n = 2^m + l with 0 <= l < 2^m for every n up to 40.
"""

import math

from mhb.figlib import FULL, figure


def play(n):
    """The order in which the people leave, and the survivor."""
    ring, out, i = list(range(1, n + 1)), [], 0
    while len(ring) > 1:
        i = (i + 1) % len(ring)
        out.append(ring.pop(i))
        i %= len(ring)
    return out, ring[0]


def formula(n):
    top = 1 << (n.bit_length() - 1)
    return 2 * (n - top) + 1


ORDER, SURVIVOR = play(10)
assert ORDER == [2, 4, 6, 8, 10, 3, 7, 1, 9] and SURVIVOR == 5
J = {n: play(n)[1] for n in range(1, 41)}
assert all(J[n] == formula(n) for n in J)

ALT = ("Left: ten numbered dots round a circle, 1 at the top and the numbers going clockwise. Small numbers next to "
       "the dots give the turn at which each person leaves: 2 leaves first, then 4, 6, 8, 10, 3, 7, 1 and 9. The dot 5 "
       "is in the accent colour. Right: a plot of J(n) against n for n from 1 to 40. The points climb in steps of 2 "
       "and fall back to 1 at n = 1, 2, 4, 8, 16 and 32, like the teeth of a saw.")


@figure("d11-atk-josephus", size=(FULL, 2.3), panels=2, share=False, ratios=(0.8, 1.2), alt=ALT)
def josephus(a, b):
    a.circle((0, 0), 1.0, color="muted", width=0.5)
    for k in range(1, 11):
        t = math.radians(90 - 36 * (k - 1))
        p = (math.cos(t), math.sin(t))
        win = k == SURVIVOR
        a.point(p, r=2.6, color="accent" if win else "ink")
        a.label(p, str(k), pos=math.degrees(t), color="accent" if win else "ink")
        if not win:
            a.label((0.72 * p[0], 0.72 * p[1]), str(ORDER.index(k) + 1), pos="center", color="muted",
                    size="footnotesize")
    a.caption = "ten people"
    sx = 0.1
    b.axes(0, 40 * sx, 0, 4.0, xlabel="n", ylabel="J(n)", xticks=[8 * sx * i for i in range(6)],
           xticklabels=[str(8 * i) for i in range(6)], yticks=[0.5, 1.5, 2.5, 3.5], yticklabels=["5", "15", "25", "35"])
    for n, j in J.items():
        b.point((n * sx, j * 0.1), r=1.3, color="accent")
    b.caption = "the survivor"
