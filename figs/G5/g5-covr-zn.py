"""G5, Chapter 4, fig:covr-zn. The map z -> z^3 as a covering of the circle.

(a) The upper circle is drawn in space as the coil c(s) = (r(s) cos 6 pi s, r(s) sin 6 pi s, Z0 + K cos 2 pi (s - F))
with r(s) = 1 + DR sin 2 pi (s - F) sin^2 3 pi s and F = 1/12, for s in [0, 1]; the point s stands for z = exp(2 pi i s), and p(c(s)) = exp(6 pi i s) =
z^3 is the point of the base circle below it, after the radius is set to 1. The arc U is the set of the angles in
(-95, -35) degrees; its preimage is the three arcs of the s with 3 s - k in (-95/360, -35/360). The points over 1 are
s = 0, 1/3, 2/3. (b) The upper circle seen from above, cut into its three thirds, and the base circle. The view of (a)
is an orthographic projection from azimuth -62 degrees and elevation 24 degrees. The program checks that the coil
closes up, that it has no double point, that p o c(s) = z^3, that the three arcs over U are disjoint, and that the
points 1, zeta, zeta^2 with zeta = exp(2 pi i / 3) lie over 1.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

Z0, K, DR, F = 1.75, 0.55, 0.22, 1 / 12
AZ, EL = math.radians(-62), math.radians(24)
E = np.array([math.cos(EL) * math.cos(AZ), math.cos(EL) * math.sin(AZ), math.sin(EL)])
A = np.array([-math.sin(AZ), math.cos(AZ), 0.0])
B = np.cross(E, A)
U0, U1 = -95 / 360, -35 / 360       # the arc U, as fractions of a turn


def coil(s):
    r = 1 + DR * math.sin(2 * math.pi * (s - F)) * math.sin(3 * math.pi * s) ** 2
    return np.array([r * math.cos(6 * math.pi * s), r * math.sin(6 * math.pi * s),
                     Z0 + K * math.cos(2 * math.pi * (s - F))])


def base(t):
    return np.array([math.cos(2 * math.pi * t), math.sin(2 * math.pi * t), 0.0])


def screen(q):
    return np.array([q @ A, q @ B])


def front(q):
    return q[0] * E[0] + q[1] * E[1] >= 0


SS = np.linspace(0, 1, 1201)
assert np.allclose(coil(0), coil(1))
pts = np.array([coil(s) for s in SS[:-1]])
for i in range(0, len(pts), 7):
    d = np.linalg.norm(pts - pts[i], axis=1)
    near = np.abs((np.arange(len(pts)) - i + 600) % 1200 - 600) < 20
    assert d[~near].min() > 0.05
for s in SS:
    z = complex(math.cos(2 * math.pi * s), math.sin(2 * math.pi * s))
    q = coil(s)
    w = complex(q[0], q[1]) / abs(complex(q[0], q[1]))
    assert abs(w - z ** 3) < 1e-9
SHEETS = [((U0 + k) / 3, (U1 + k) / 3) for k in (1, 2, 3)]
for (a0, a1), (b0, _) in zip(SHEETS, SHEETS[1:]):
    assert a0 < a1 < b0
for k in range(3):
    assert np.allclose(coil(k / 3)[:2], base(0)[:2])

ALT = ("Two panels. In the first, a coil above a flat circle: the coil goes three times round before it closes, and "
       "three points 1, zeta and zeta squared on it lie straight above the point 1 of the circle. A short arc U of the circle is "
       "thick, and so are the three short arcs of the coil above it. In the second, a circle seen from above is cut "
       "into three thirds by the points 1, zeta and zeta squared, and an arrow z to z cubed goes to a second circle with the point 1.")


def split(c, pts, thick, color):
    """Draw a curve in space, thick in front of the axis and thin behind it."""
    cur, state = [], None
    for q in pts:
        fr = front(q)
        if state is not None and fr != state:
            c.path(cur + [screen(q)], color=color, width=thick if state else thick * 0.45)
            cur = []
        cur.append(screen(q))
        state = fr
    c.path(cur, color=color, width=thick if state else thick * 0.45)


@figure("g5-covr-zn", size=(FULL * 0.8, 2.5), panels=2, ratios=(1.0, 1.25), share=False, alt=ALT)
def plot(a, b):
    split(a, [coil(s) for s in SS], 0.9, "ink")
    split(a, [base(t) for t in np.linspace(0, 1, 241)], 0.9, "ink")
    for s0, s1 in SHEETS:
        a.path([screen(coil(s)) for s in np.linspace(s0, s1, 30)], color="accent", width=2.0)
    a.path([screen(base(t)) for t in np.linspace(U0, U1, 30)], color="accent", width=2.0)
    a.label(screen(base((U0 + U1) / 2)), "U", pos="below", color="accent")
    one = base(0)
    names = ("1", "\\zeta", "\\zeta^2")
    for k in range(3):
        q = coil(k / 3)
        a.segment(screen(q), screen(one), color="muted", width=0.4, dash="dashed")
        a.point(screen(q), names[k], pos="right", r=1.6, halo=True)
    a.point(screen(one), "1", pos="below right", r=1.6)
    a.label(screen(base(0.5)), "S^1", pos="left")
    a.arrow(screen(base(0.5)) + np.array([-0.55, 1.9]), screen(base(0.5)) + np.array([-0.55, 0.5]), width=0.7,
            label="p", pos="left", at=0.5)
    styles = (("ink", "solid"), ("accent", "solid"), ("ink", "dashed"))
    for k, (col, dash) in enumerate(styles):
        b.arc((0, 0), 1, 120 * k, 120 * (k + 1), color=col, width=1.2, dash=dash)
        b.point((math.cos(2 * math.pi * k / 3), math.sin(2 * math.pi * k / 3)), names[k],
                pos=(0, 120, 240)[k], r=1.6)
    b.circle((3.2, 0), 1, color="ink", width=1.2)
    b.point((4.2, 0), "1", pos="right", r=1.6)
    b.arrow((1.45, 0), (2.05, 0), width=0.7, label="z^3", pos="above", at=0.5)
