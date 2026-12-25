"""N9, Chapter 7, fig:psv-drum. Six modes J_m(j_{m,k} r) cos(m t) of the unit disc in the order of their tones.

The sign changes on the circles r = j_{m,i}/j_{m,k} with i < k and on m diameters. The program finds the zeros by
bisection and asserts the ratios 1, 1.5933, 2.1355, 2.2954, 2.6531 and 2.9173, and that no other ratio lies below the last.
"""

import math

from mhb.figlib import FULL, figure

MODES = ((0, 1), (1, 1), (2, 1), (0, 2), (3, 1), (1, 2))


def bessel(m, x, n=64):
    return sum(math.cos(m * s - x * math.sin(s)) for s in (2 * math.pi * i / n for i in range(n))) / n


def zeros(m, end=12.0):
    out = []
    for i in range(1, int(2 * end)):
        a, b = i / 2, (i + 1) / 2
        if (bessel(m, a) > 0) != (bessel(m, b) > 0):
            up = bessel(m, b) > 0
            for _ in range(50):
                c = (a + b) / 2
                a, b = (a, c) if (bessel(m, c) > 0) == up else (c, b)
            out.append((a + b) / 2)
    return out


Z = [zeros(m) for m in range(8)]
RATIO = {mk: Z[mk[0]][mk[1] - 1] / Z[0][0] for mk in MODES}
assert [f"{RATIO[mk]:.4f}" for mk in MODES] == ["1.0000", "1.5933", "2.1355", "2.2954", "2.6531", "2.9173"]
assert sorted(z / Z[0][0] for zs in Z for z in zs)[:6] == [RATIO[mk] for mk in MODES]


def arc(r, a, b):
    n = max(2, int(40 * (b - a)))
    return [(r * math.cos(a + (b - a) * i / n), r * math.sin(a + (b - a) * i / n)) for i in range(n + 1)]


ALT = ("Six discs in two rows. The first has one sign. The second is divided by one vertical diameter, the third by two "
       "diameters, the fourth by one circle, the fifth by three diameters, and the sixth by a diameter and a circle. "
       "Below them stand the numbers 1, 1.5933, 2.1355, 2.2954, 2.6531 and 2.9173.")


@figure("n9-psv-drum", size=(FULL * 0.95, 3.4), aspect="equal", alt=ALT)
def drum(c):
    for i, (m, k) in enumerate(MODES):
        x0, y0 = 3.0 * (i % 3), -2.75 * (i // 3)
        c.circle((x0, y0), 1.0, color=None, fill="accent!12", layer=0)
        radii = [0.0] + [z / Z[m][k - 1] for z in Z[m][:k]]
        for q in range(k):
            for w in range(max(1, 2 * m)):
                if (q + w) % 2:
                    continue
                a, b = (0, 2 * math.pi) if m == 0 else (math.pi * (2 * w - 1) / (2 * m), math.pi * (2 * w + 1) / (2 * m))
                pts = arc(radii[q + 1], a, b) + (arc(radii[q], a, b)[::-1] if radii[q] else [] if m == 0 else [(0, 0)])
                c.region([(x0 + x, y0 + y) for x, y in pts], color="accent", k=0.45)
        for r in radii[1:-1]:
            c.circle((x0, y0), r, color="ink", width=0.7)
        for w in range(m):
            a = math.pi * (2 * w + 1) / (2 * m)
            c.segment((x0 - math.cos(a), y0 - math.sin(a)), (x0 + math.cos(a), y0 + math.sin(a)), color="ink", width=0.7)
        c.circle((x0, y0), 1.0, color="ink", width=0.8)
        c.label((x0, y0 - 1), "1" if i == 0 else f"{RATIO[m, k]:.4f}", pos="below", size="footnotesize", gap=4)
