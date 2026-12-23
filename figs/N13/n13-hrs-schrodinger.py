"""N13, Chapter 11, fig:hrs-schrodinger. The modulus of two solutions of u_t = i u_xx on the line.

The packet with the center a and the frequency k is
u(x, t) = (1 + 2 i t)^(-1/2) exp(-(x - a - 2 k t)^2 / (2 (1 + 2 i t))) exp(i (k x - k^2 t)).
The program checks the equation by differences, and the value at the meeting point.
"""

import cmath

import numpy as np

from mhb.figlib import FULL, figure


def packet(x, t, a, k):
    z = 1 + 2j * t
    return np.exp(-((x - a - 2 * k * t) ** 2) / (2 * z) + 1j * (k * x - k * k * t)) / np.sqrt(z)


def two(x, t):
    return packet(x, t, -6, 1.5) + packet(x, t, 6, -1.5)


def one(x, t, a, k):
    """The same formula with numbers, which is faster for the picture."""
    z = 1 + 2j * t
    return cmath.exp(-((x - a - 2 * k * t) ** 2) / (2 * z) + 1j * (k * x - k * k * t)) / cmath.sqrt(z)


assert abs(one(1.3, 0.7, -6, 1.5) - packet(1.3, 0.7, -6, 1.5)) < 1e-14
H = 1e-3
for x, t in ((0.3, 0.7), (-4.0, 0.2), (2.0, 2.5)):
    for u in (lambda x, t: packet(x, t, 0, 0), two):
        ut = (u(x, t + H) - u(x, t - H)) / (2 * H)
        uxx = (u(x + H, t) - 2 * u(x, t) + u(x - H, t)) / H**2
        assert abs(ut - 1j * uxx) < 1e-3
xs = np.linspace(-14, 14, 1401)
start = np.exp(-((xs + 6) ** 2) / 2 + 1.5j * xs) + np.exp(-((xs - 6) ** 2) / 2 - 1.5j * xs)
assert np.max(np.abs(two(xs, 0) - start)) < 1e-12
assert round(abs(two(0.0, 2.0)), 3) == 0.985 == round(2 * 17**-0.25, 3)
assert abs(np.max(np.abs(two(xs, 2.0))) - abs(two(0.0, 2.0))) < 1e-9
for t in (0.0, 1.0, 3.0):
    assert abs(np.sum(np.abs(two(xs * 4, t)) ** 2) * 0.08 / (2 * np.sqrt(np.pi)) - 1) < 1e-3

def bands(f, xs, y0, y1, level, n=400):
    """The set f > level over the columns xs, as polygons. In a column it is a list of intervals, found on n steps and then by
    halving. An interval that meets exactly one interval of the next column continues in the same polygon."""
    ys = [y0 + (y1 - y0) * k / n for k in range(n + 1)]

    def cut(x, a, b):
        up = f(x, a) > level
        for _ in range(12):
            m = (a + b) / 2
            a, b = (m, b) if (f(x, m) > level) == up else (a, m)
        return (a + b) / 2

    def column(x):
        on = [f(x, y) > level for y in ys]
        out, start = [], y0 if on[0] else None
        for k in range(n):
            if on[k] != on[k + 1]:
                c = cut(x, ys[k], ys[k + 1])
                if on[k]:
                    out.append((start, c))
                else:
                    start = c
        return out + ([(start, y1)] if on[n] else [])

    done, live, half = [], [], (xs[1] - xs[0]) / 2
    for x in xs:
        new, keep = [], []
        ivs = column(x)
        for iv in ivs:
            old = [p for p in live if p[-1][1] < iv[1] and iv[0] < p[-1][2]]
            if len(old) == 1 and sum(1 for w in ivs if old[0][-1][1] < w[1] and w[0] < old[0][-1][2]) == 1:
                old[0].append((x, *iv))
                keep.append(old[0])
            else:
                new.append([(max(x - half, xs[0]), *iv), (x, *iv)])
        for p in live:
            if not any(p is q for q in keep):
                p.append((min(p[-1][0] + half, xs[-1]), p[-1][1], p[-1][2]))
                done.append(p)
        live = keep + new
    done += live
    return [[(x, a) for x, a, _ in p] + [(x, b) for x, _, b in reversed(p)] for p in done]


ALT = ("Two maps with x to the right and t from 0 to 4 upward. Left: a dark spot at x = 0, t = 0 that gets wider and paler. Right: "
       "two dark spots at x = -6 and x = 6 for t = 0 run to the middle. From t = 1 on there is a fan of narrow stripes around "
       "x = 0.")


LEVELS = [0.1 * k for k in range(1, 10)]


@figure("n13-hrs-schrodinger", size=(FULL * 0.95, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def schrodinger(a, b):
    xs = [-12 + 0.1 * k for k in range(241)]
    for c, u, name in ((a, lambda x, t: abs(one(x, t, 0, 0)), "one Gaussian"),
                       (b, lambda x, t: abs(one(x, t, -6, 1.5) + one(x, t, 6, -1.5)), "two packets")):
        c.view(-13.5, 13.5, -0.55, 4.5)
        for m, level in enumerate(LEVELS):
            for p in bands(u, xs, 0.0, 4.0, level, 100):
                c.region(p, color="accent", k=0.9 - 0.1 * m)
        c.path([(-12, 0), (12, 0), (12, 4), (-12, 4)], color="ink", width=0.5, closed=True)
        for x in (-12, -6, 0, 6, 12):
            c.tick((x, 0))
            c.label((x, 0), str(x), pos="below", size="footnotesize", gap=3)
        for t in (0, 2, 4):
            c.tick((-12, t), (1, 0))
            c.label((-12, t), str(t), pos="left", size="footnotesize", gap=3)
        c.label((12, 0), "x", pos="right", size="footnotesize", gap=4)
        c.label((-12, 4), "t", pos="above", size="footnotesize", gap=4)
        c.caption = name
