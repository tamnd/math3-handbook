"""A9, Chapter 12, fig:wchf-rho. The Weyl vector of A_2, B_2 and G_2.

The program finds the positive roots by reflections, takes half their sum, and checks that it is the sum of the two
fundamental weights.
"""

import math

from mhb.figlib import FULL, figure, tint

R3 = math.sqrt(3)
SYSTEMS = {"A_2": ((1.0, 0.0), (-0.5, R3 / 2), 1.0, (1, 1)),
           "B_2": ((1.0, -1.0), (0.0, 1.0), 0.72, (1.5, 2)),
           "G_2": ((1.0, 0.0), (-1.5, R3 / 2), 0.53, (5, 3))}


def dot(u, v):
    return u[0] * v[0] + u[1] * v[1]


def data(a1, a2):
    simple = (a1, a2)
    roots = {(1, 0), (0, 1)}
    while True:
        more = set(roots)
        for r in roots:
            v = (r[0] * a1[0] + r[1] * a2[0], r[0] * a1[1] + r[1] * a2[1])
            for i, a in enumerate(simple):
                k = round(2 * dot(v, a) / dot(a, a))
                more.add((r[0] - k * (i == 0), r[1] - k * (i == 1)))
        if more == roots:
            break
        roots = more
    pos = sorted(r for r in roots if min(r) >= 0)
    det = a1[0] * a2[1] - a1[1] * a2[0]
    w1 = tuple(dot(a1, a1) / 2 * t / det for t in (a2[1], -a2[0]))
    w2 = tuple(dot(a2, a2) / 2 * t / det for t in (-a1[1], a1[0]))
    rho = (sum(r[0] for r in pos) / 2, sum(r[1] for r in pos) / 2)
    vec = tuple(rho[0] * p + rho[1] * q for p, q in zip(a1, a2))
    assert all(abs(vec[i] - w1[i] - w2[i]) < 1e-9 for i in (0, 1))
    return pos, rho, w1, w2, vec


DATA = {n: data(s[0], s[1]) for n, s in SYSTEMS.items()}
assert [len(DATA[n][0]) for n in SYSTEMS] == [3, 4, 6] and all(DATA[n][1] == SYSTEMS[n][3] for n in SYSTEMS)
ALT = ("Three panels for A_2, B_2 and G_2 with the 3, 4 and 6 positive roots as thin arrows from one point. The fundamental "
       "chamber is a shaded wedge of 60, 45 and 30 degrees. Two dashed lines on its walls end in dots at omega_1 and omega_2. A thick "
       "arrow inside the wedge is rho, the corner of the parallelogram on the two dashed lines. In A_2 it lies on a root.")


@figure("a9-wchf-rho", size=(FULL, 2.9), alt=ALT)
def weyl_vectors(c):
    for k, (name, (a1, a2, s, _)) in enumerate(SYSTEMS.items()):
        pos, rho, w1, w2, vec = DATA[name]
        ox = (0.0, 2.35, 5.2)[k]

        def at(v):
            return ox + s * v[0], s * v[1]

        far = (1.7, 2.3, 2.3)[k]
        t1, t2 = (math.atan2(w[1], w[0]) for w in (w1, w2))
        c.polygon([(ox, 0)] + [(ox + far * math.cos(t1 + (t2 - t1) * n / 24), far * math.sin(t1 + (t2 - t1) * n / 24))
                               for n in range(25)], fill=tint("accent", 0.88), color=tint("accent", 0.88), width=0.3)
        for r in pos:
            v = tuple(r[0] * p + r[1] * q for p, q in zip(a1, a2))
            c.arrow((ox, 0), at(v), color="ink", width=0.7)
        for w in (w1, w2):
            c.segment((ox, 0), at(w), color="accent", width=1.1, dash="dashed")
            c.point(at(w), r=2.2, color="accent")
            c.segment(at(w), at(vec), color="muted", width=0.4)
        c.arrow((ox, 0), at(vec), color="accent", width=2.2)
        c.label(at(vec), r"\rho", pos="above right" if k else "above", size="small", gap=4, color="accent")
        c.label(at(w1), r"\omega_1", pos="below right" if k == 1 else "right", size="footnotesize", gap=4, color="accent")
        c.label(at(w2), r"\omega_2", pos="above left" if k else "above left", size="footnotesize", gap=3, color="accent")
        c.label(at(a1), r"\alpha_1", pos="below", size="footnotesize", gap=4)
        c.label(at(a2), r"\alpha_2", pos="left", size="footnotesize", gap=4)
        c.label((ox + 0.1, -1.25), name, pos="center", size="small")
