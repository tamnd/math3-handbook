"""G6, Chapter 5, fig:divl-lattice-sum. Three points of a torus with the sum 0.

The parallelogram has the periods 1 and tau = 0.35 + 1.05i and its centre at 0. The arrows go from 0 to a and to b,
and thin segments complete the parallelogram with the corner a + b. The point c = -(a + b) lies on the dashed line
through 0 and a + b. The program checks a + b + c = 0 and that all points lie inside the parallelogram.
"""

from mhb.figlib import FULL, figure

W1, W2 = 1.0, 0.35 + 1.05j
A, B = 0.3 + 0.06j, 0.02 + 0.31j
C = -(A + B)
assert abs(A + B + C) < 1e-15


def coords(z):
    t = z.imag / W2.imag
    return z.real - t * W2.real, t


assert all(max(abs(s) for s in coords(z)) < 0.48 for z in (A, B, C, A + B))

ALT = ("A tinted parallelogram with the point 0 at its centre. Accent arrows go from 0 to a on the right and to b "
       "above. Thin segments from a and from b meet at the point a plus b. A dashed line runs from a plus b through "
       "0 to the point c on the other side, at the same distance.")


def xy(z):
    return (z.real, z.imag)


@figure("g6-divl-lattice-sum", size=(FULL * 0.62, 2.0), alt=ALT)
def plot(c):
    c.region([xy((s * W1 + t * W2) / 2) for s, t in ((-1, -1), (1, -1), (1, 1), (-1, 1))], color="accent", k=0.9,
             edge="ink", width=0.7)
    c.segment(xy(A), xy(A + B), color="muted", width=0.6)
    c.segment(xy(B), xy(A + B), color="muted", width=0.6)
    c.segment(xy(A + B), xy(C), color="ink", width=0.6, dash="dashed")
    c.arrow((0, 0), xy(A), color="accent", width=1.0)
    c.arrow((0, 0), xy(B), color="accent", width=1.0)
    c.point(xy(A), "a", pos="right", r=2.0, size="footnotesize")
    c.point(xy(B), "b", pos="above left", r=2.0, size="footnotesize")
    c.point(xy(A + B), "a + b", pos="above", r=1.4, size="footnotesize")
    c.point(xy(C), "c", pos="below left", r=2.0, size="footnotesize")
    c.point((0, 0), "0", pos="left", r=1.6, size="footnotesize", gap=4)
