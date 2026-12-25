"""T5, Chapter 12, fig:lhmk-lind-reichardt. The real curve 2y^2 = x^4 - 17 and a zero at each of some places."""

from math import sqrt

from mhb.figlib import FULL, figure

ZEROS = {3: (1, 1, 1), 5: (0, 2, 1), 7: (3, 3, 0), 11: (1, 5, 1), 13: (4, 3, 1), 17: (6, 6, 0)}
for p, (x, y, z) in ZEROS.items():
    assert (2 * y * y - x ** 4 + 17 * z ** 4) % p == 0
    assert any(d % p for d in (4 * y, 4 * x ** 3, 68 * z ** 3))
assert (17 - 1) % 16 == 0

ROWS = [(r"\infty", r"(\sqrt2, \sqrt2, 0)", r"$2$ is a square"), ("2", r"(\sqrt[4]{17}, 0, 1)", r"$17$ is a fourth power")]
WHY = {3: "zero of the conic", 5: r"$-34$ is a square", 7: r"$2$ is a square", 11: "zero of the conic",
       13: r"$-17$ is a fourth power", 17: r"$2$ is a square"}
assert any((x * x + 34) % 5 == 0 for x in range(5)) and any((x ** 4 + 17) % 13 == 0 for x in range(13))
assert all(any((x * x - 2) % p == 0 for x in range(p)) for p in (7, 17))
ROWS += [(str(p), rf"({x}, {y}, {z}) \bmod {p}", WHY[p]) for p, (x, y, z) in ZEROS.items()]

ALT = ("On the left the real curve 2y^2 = x^4 - 17 with two branches that open to the left and to the right. On the right a "
       "table with a zero for each place: infinity and 2 with exact zeros, and the primes 3, 5, 7, 11, 13 and 17 with "
       "zeros modulo the prime, each with the reason for its existence.")


@figure("t5-lhmk-lind-reichardt", size=(FULL, 2.6), aspect="auto", alt=ALT)
def plot(c):
    c.view(-3.6, 14.2, -6.4, 7.0)
    c.arrow((-3.4, 0), (3.5, 0), color="muted", width=0.7)
    c.arrow((0, -6.0), (0, 6.3), color="muted", width=0.7)
    c.label((3.5, 0), "x", pos="above", size="footnotesize", gap=3)
    c.label((0, 6.3), "y", pos="right", size="footnotesize", gap=3)
    a = 17 ** 0.25
    for s in (1, -1):
        pts = []
        for k in range(-60, 61):
            t = k / 60
            x = a + 0.97 * t * t
            y = sqrt(max(x ** 4 - 17, 0) / 2) * (1 if t > 0 else -1)
            pts.append((s * x, y))
        c.polyline(pts, color="accent", width=1.1)
    c.label((0.15, -4.4), "2y^2 = x^4 - 17", pos="center", size="footnotesize", color="accent", gap=0, halo=True)
    c.text((4.9, 6.2), "$v$", pos="center", size="footnotesize", gap=0)
    c.text((5.9, 6.2), "a zero", pos="right", size="footnotesize", gap=0)
    c.text((9.9, 6.2), "reason", pos="right", size="footnotesize", gap=0)
    c.segment((4.4, 5.45), (14.1, 5.45), color="ink", width=0.7)
    for i, (v, zero, why) in enumerate(ROWS):
        y = 4.6 - 1.45 * i
        c.label((4.9, y), v, pos="center", size="footnotesize", gap=0)
        c.label((5.9, y), zero, pos="right", size="footnotesize", gap=0)
        c.text((9.9, y), why, pos="right", size="footnotesize", gap=0)
