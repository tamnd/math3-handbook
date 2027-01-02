"""C13, Chapter 5, fig:qmcd-lattice. Left: the Fibonacci lattice {k z/55}, k = 0, ..., 54, with z = (1, 34). Right:
the dual lattice L = {h in Z^2 : h_1 + 34 h_2 = 0 mod 55} in the window [-25, 25]^2, with the origin hollow and the
short vectors (21, 1), (8, 3), (3, 8) and (-5, 5) marked.
Checked: 55 distinct points; the four marked vectors are in L; the Zaremba index min max(1,|h_1|) max(1,|h_2|) over
L without 0 is 21, at (21, 1), (1, 21) and their negatives; no nonzero dual vector has both entries of size at most 2."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure  # noqa: E402

N, Z = 55, (1, 34)
PTS = [(k / N, (k * Z[1] % N) / N) for k in range(N)]
assert len(set(PTS)) == N
W = 25
DUAL = [(h1, h2) for h1 in range(-W, W + 1) for h2 in range(-W, W + 1) if (h1 * Z[0] + h2 * Z[1]) % N == 0]
NONZERO = [h for h in DUAL if h != (0, 0)]
SHORT = [(21, 1), (8, 3), (3, 8), (-5, 5)]
assert all(h in DUAL for h in SHORT)
RHO = min(max(1, abs(a)) * max(1, abs(b)) for a, b in NONZERO)
assert RHO == 21
assert {h for h in NONZERO if max(1, abs(h[0])) * max(1, abs(h[1])) == 21} == {(21, 1), (-21, -1), (1, 21), (-1, -21)}
assert not any(abs(a) <= 2 and abs(b) <= 2 for a, b in NONZERO)

ALT = ("Left: a unit square with 55 dots in a slanted regular pattern, which fills the square evenly. Right: the "
       f"{len(DUAL)} points of the dual lattice in a square window from minus 25 to 25, with a hollow dot at the origin. "
       "The dual points nearest to the origin lie far from both axes, such as (8, 3), (3, 8) and (-5, 5).")


@figure("c13-qmcd-lattice", size=(4.4, 2.1), panels=2, share=False, alt=ALT)
def draw(a, b):
    a.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], color="muted")
    for p in PTS:
        a.point(p, color="accent", r=1.3)
    b.axes(-W, W, -W, W, xlabel="h_1", ylabel="h_2", xticks=[-20, 0, 20], yticks=[-20, 20], over=3,
           origin=(0, 0), zero="")
    for h in NONZERO:
        b.point(h, color="accent", r=1.3)
    b.point((0, 0), hollow=True, color="ink", r=1.6)
    for h, pos in zip(SHORT, ("above", "right", "right", "above")):
        b.label(h, rf"({h[0]}, {h[1]})", pos=pos, size="scriptsize")
