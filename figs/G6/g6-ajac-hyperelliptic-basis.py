"""G6, Chapter 7, fig:ajac-hyperelliptic-basis. The cycles c_1 to c_4 on y^2 = x^5 - 1, and the crossing of two.

(a) The curve c_k is the image of |w| = 1 under x = m_k + r_k (w + 1/w)/2, y = r_k (w - 1/w) s_k(x)/2. The panel shows
the x-coordinates of the image of |w| = 1.32, a homotopic loop: an ellipse with the foci zeta^{k-1} and zeta^k. The
sheets are told apart by the function i sqrt(1 - x^5), which is holomorphic in the unit disc and beyond it off the
outward rays through the roots; a part with y = i sqrt(1 - x^5) is solid, a part with y = -i sqrt(1 - x^5) dashed.
(b) The curves c_1 and c_2 themselves near (zeta, 0), in the chart y.
The program chooses the signs of s_k so that c_k . c_{k+1} = 1 by eq:ajac-directions, and checks that then
c_{k+1} is the image of c_k under (x, y) -> (zeta x, y), that y changes the sheet twice on each loop, and that the
loops of (a) for c_1 and c_2 have one common point on the surface.
"""

import cmath
import math

import numpy as np

from mhb.figlib import FULL, figure

ZETA = cmath.exp(2j * math.pi / 5)
E = [ZETA ** k for k in range(5)]
RAD = 1.32
SIGN = {1: 1, 2: 1, 3: 1, 4: 1}


def root_s(k, x):
    """The square root s_k of q_k along the segment k, continued from its midpoint to x, times SIGN[k]."""
    z = [E[j] for j in range(5) if j not in (k - 1, k)]
    m = (E[k - 1] + E[k]) / 2
    s = cmath.sqrt((m - z[0]) * (m - z[1]) * (m - z[2]))
    for w in z:                                       # each factor stays in a half plane, so the root continues
        s *= cmath.sqrt((x - w) / (m - w))
    return SIGN[k] * s


def point(k, w):
    m, r = (E[k - 1] + E[k]) / 2, (E[k] - E[k - 1]) / 2
    x = m + r * (w + 1 / w) / 2
    y = r * (w - 1 / w) / 2 * root_s(k, x)
    assert abs(y * y - (x ** 5 - 1)) < 1e-9
    return x, y


def direction(k, w, h=1e-6):
    return (point(k, w * cmath.exp(1j * h))[1] - point(k, w * cmath.exp(-1j * h))[1]) / (2 * h)


for k in (1, 2, 3):
    if (direction(k, 1).conjugate() * direction(k + 1, -1)).imag < 0:
        SIGN[k + 1] = -SIGN[k + 1]
    assert (direction(k, 1).conjugate() * direction(k + 1, -1)).imag > 0
PHI = np.linspace(0, 2 * math.pi, 721)
LOOP = {k: [point(k, RAD * cmath.exp(1j * p)) for p in PHI] for k in range(1, 5)}
if (LOOP[1][180][1] / (1j * cmath.sqrt(1 - LOOP[1][180][0] ** 5))).real > 0:       # the inner side dashed
    for k in SIGN:
        SIGN[k] = -SIGN[k]
    LOOP = {k: [(x, -y) for x, y in LOOP[k]] for k in LOOP}
for k in (1, 2, 3):
    assert all(abs(ZETA * p[0] - q[0]) < 1e-9 and abs(p[1] - q[1]) < 1e-9 for p, q in zip(LOOP[k], LOOP[k + 1]))


def plus(p):
    return (p[1] / (1j * cmath.sqrt(1 - p[0] ** 5))).real > 0


def pieces(k):
    """The loop k cut into pieces on one sheet: pairs (points, on the plus sheet)."""
    pts = LOOP[k][:-1]
    f = [plus(p) for p in pts]
    cut = [j for j in range(len(f)) if f[j] != f[j - 1]]
    assert len(cut) == 2
    a, b = cut
    one = [p[0] for p in pts[a:b + 1]]
    two = [p[0] for p in pts[b:] + pts[:a + 1]]
    return [(one, f[a]), (two, f[b])]


D = min(abs(p[0] - q[0]) + abs(p[1] - q[1]) for p in LOOP[1] for q in LOOP[2])
assert D < 0.03
common = [(p, q) for p in LOOP[1] for q in LOOP[2] if abs(p[0] - q[0]) + abs(p[1] - q[1]) < 0.03]
assert max(abs(p[0] - common[0][0][0]) for p, _ in common) < 0.08          # they lie round one point
assert not any(plus(p) for p, _ in common)                                 # on the dashed sheet

ALT = ("Two panels. (a) Five crosses at 1, zeta, zeta squared, zeta cubed and zeta to the fourth, joined by four grey "
       "segments. Round each segment goes a thin oval c k counterclockwise, solid on the outer side and dashed on the "
       "inner side. Neighbouring ovals overlap at the common cross. (b) The y-plane near 0. A green arrow c 1 and a "
       "black arrow c 2 cross at the dot 0; c 2 is counterclockwise from c 1 by less than half a turn.")


def xy(z):
    return (z.real, z.imag)


@figure("g6-ajac-hyperelliptic-basis", size=(FULL * 0.95, 2.75), panels=2, ratios=(1.35, 1.0), share=False, alt=ALT)
def plot(a, b):
    s = 0.045
    for k in range(1, 5):
        a.segment(xy(E[k - 1]), xy(E[k]), color="muted", width=0.5)
        color = "accent" if k % 2 else "ink"
        for pts, solid in pieces(k):
            a.path([xy(z) for z in pts], color=color, width=1.1, dash="solid" if solid else "dashed")
            if solid:
                j = len(pts) // 2
                a.path([xy(z) for z in pts[j:j + 9]], color=color, width=1.1, arrow="->")
                a.label(xy(pts[j]), f"c_{k}", pos=math.degrees(cmath.phase(pts[j])), color=color, gap=4)
    for k, z in enumerate(E):
        x, y = xy(z)
        a.segment((x - s, y - s), (x + s, y + s), color="ink", width=1.1)
        a.segment((x - s, y + s), (x + s, y - s), color="ink", width=1.1)
        a.label(xy(z * 1.12), ("1", r"\zeta", r"\zeta^2", r"\zeta^3", r"\zeta^4")[k],
                pos=math.degrees(cmath.phase(z)), size="footnotesize", gap=3)

    r = 1.35
    b.view(-r * 1.12, r * 1.12, -r * 1.12, r * 1.12)
    b.path([(-r, 0), (r, 0)], color="muted", width=0.5)
    b.path([(0, -r), (0, r)], color="muted", width=0.5)
    b.label((0, r), "y", pos="above right", size="footnotesize")
    for k, w0, color in ((1, 1, "accent"), (2, -1, "ink")):
        pts = [point(k, w0 * cmath.exp(1j * t))[1] for t in np.linspace(-0.9, 0.9, 181)]
        pts = [y for y in pts if abs(y) < 1.15]
        b.path([xy(y) for y in pts], color=color, width=1.2)
        b.path([xy(y) for y in pts[-3:]], color=color, width=1.2, arrow="->")
        b.label(xy(pts[-1]), f"c_{k}", pos=math.degrees(cmath.phase(pts[-1])), color=color, gap=4)
    b.point((0, 0), r=1.8)
