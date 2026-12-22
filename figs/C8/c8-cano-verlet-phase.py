"""C8, Chapter 8, fig:cano-verlet-phase. The pendulum by Störmer-Verlet and by explicit Euler with h = 0.2.

(a) 200 steps of Störmer-Verlet from q = 0.5, 1, 1.5, 2, 2.5 with p = 0. (b) 100 steps of explicit Euler from q = 1.
The program asserts that the energy stays within 0.02 of its start in (a), and that the energy in (b) is first larger
than 1 at t = 14.6.
"""

import math

from canokit import energy, explicit_euler, run, verlet

from mhb.figlib import figure, style

RUNS = [run(verlet, q, 0.0, 0.2, 200) for q in (0.5, 1.0, 1.5, 2.0, 2.5)]
for r in RUNS:
    assert max(abs(energy(*z) - energy(*r[0])) for z in r) < 0.02
OUT = run(explicit_euler, 1.0, 0.0, 0.2, 100)
assert next(k for k, z in enumerate(OUT) if energy(*z) > 1) == 73
SEP = [2 * math.cos(q / 2) for q in (math.pi * k / 60 for k in range(-60, 61))]

ALT = ("Left: rows of points on five closed curves about the origin, all inside the dashed separatrix. Right: points on a "
       "spiral that starts inside the separatrix, crosses it and leaves the picture region of the closed curves to the "
       "side.")


@figure("c8-cano-verlet-phase", size=(5.3, 2.4), panels=2, share=True, ratios=(1.0, 1.0), alt=ALT)
def phase(a, b):
    for c in (a, b):
        c.view(-4.3, 4.3, -3.2, 3.7)
        c.axes(-3.6, 3.6, -2.8, 2.8, xlabel="q", ylabel="p", xticks=(-math.pi, math.pi), xticklabels=("", r"\pi"),
               yticks=(-2, 2), zero="", bare=("y2", "y-2"))
        c.label((-math.pi, 0), r"-\pi", pos="below left", size="footnotesize", gap=2)
        for s in (1, -1):
            c.path([(math.pi * (k - 60) / 60, s * v) for k, v in enumerate(SEP)], color="muted", width=style.VECTOR,
                   dash="dashed")
    for r in RUNS:
        for z in r[1:]:
            a.point(z, color="accent", r=0.7)
        a.point(r[0], color="ink", r=1.7)
    for z in OUT[1:]:
        if -3.8 < z[0] < 4.2 and -3.1 < z[1] < 3.5:
            b.point(z, color="accent", r=0.9)
    b.point(OUT[0], color="ink", r=1.7)
