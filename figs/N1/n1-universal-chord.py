"""N1, Chapter 6, fig:int-chord. Horizontal chords of a graph with equal end values.

The function f(x) = 4 x (1 - x)(0.4 + x) on [0, 1] has f(0) = f(1) = 0. The function g(x) = f(x + 1/2) - f(x) changes sign on [0, 1/2], so the graph has a horizontal chord
of length 1/2; the function h(x) = f(x + 1/3) - f(x) gives a chord of length 1/3 in the same way. The program finds both
chords by bisection and checks that their ends lie on the graph at the same height.
"""

from mhb.figlib import WIDE, figure, style


def f(x):
    return 4 * x * (1 - x) * (0.4 + x)


def chord(h):
    lo, hi = 0.0, 1.0 - h
    g = lambda x: f(x + h) - f(x)
    assert g(lo) > 0 > g(hi)
    for _ in range(60):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if g(m) > 0 else (lo, m)
    return lo


X2, X3 = chord(1 / 2), chord(1 / 3)
assert f(0) == 0 and f(1) == 0
assert abs(f(X2 + 1 / 2) - f(X2)) < 1e-12 and abs(f(X3 + 1 / 3) - f(X3)) < 1e-12


@figure("n1-universal-chord", size=(WIDE, 2.6), aspect="auto", alt="A hump-shaped curve from 0 to 1 that starts and ends at height 0, with two horizontal segments whose ends lie on the curve, one of length one half and one of length one third.")
def universal_chord(c):
    c.axes(0, 1.1, 0, 1.05, xlabel="x", ylabel="", xticks=[1], yticks=[])
    c.function(f, 0, 1, color="accent")
    for x, h, lab in ((X2, 1 / 2, r"\tfrac12"), (X3, 1 / 3, r"\tfrac13")):
        y = f(x)
        c.segment((x, y), (x + h, y), color="ink", width=style.VECTOR)
        c.point((x, y), r=1.4)
        c.point((x + h, y), r=1.4)
        c.label((x + h / 2, y), lab, pos="below", size="footnotesize")
