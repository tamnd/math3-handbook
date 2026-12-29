"""F10, Chapter 8, fig:lawt-opening. "Not not" on the line fills in a missing point.

Top row: the open set U = (0, 1/2) u (1/2, 1). Middle row: not U, the interior of the complement of U. Bottom row:
not not U = (0, 1). The program works on the grid of step 1/200 on the window [-1/2, 3/2], which contains the points
0, 1/2 and 1. A set is a boolean array; the interior of a set is the set of the grid points whose two neighbours lie
in it too, and the negation of an open set is the interior of its complement. The program checks that not U is the
grid part of (-inf, 0) u (1, inf), that not not U is the grid part of (0, 1), that 1/2 lies in not not U, and that a
third negation gives not U back. The rows are drawn from the runs of the computed sets.
"""

import numpy as np

from mhb.figlib import FULL, figure, style

N = 400
H = 2.0 / N
XS = -0.5 + H * np.arange(N + 1)
HALF_I = 200
assert abs(XS[HALF_I] - 0.5) < 1e-12 and abs(XS[100]) < 1e-12 and abs(XS[300] - 1.0) < 1e-12


def interior(S):
    """The grid points whose two neighbours lie in S; past the ends of the window a set goes on as at its end."""
    left = np.concatenate(([S[0]], S[:-1]))
    right = np.concatenate((S[1:], [S[-1]]))
    return S & left & right


def neg(S):
    return interior(~S)


U = (XS > 1e-9) & (XS < 1 - 1e-9) & (np.abs(XS - 0.5) > 1e-9)
NU = neg(U)
NNU = neg(NU)
assert np.array_equal(NU, (XS < -1e-9) | (XS > 1 + 1e-9))
assert np.array_equal(NNU, (XS > 1e-9) & (XS < 1 - 1e-9))
assert NNU[HALF_I] and not U[HALF_I]
assert np.array_equal(neg(NNU), NU)


def runs(S):
    """The maximal runs of grid points in S, as pairs (first, last) of indices."""
    out, start = [], None
    for i, v in enumerate(S):
        if v and start is None:
            start = i
        if not v and start is not None:
            out.append((start, i - 1))
            start = None
    if start is not None:
        out.append((start, len(S) - 1))
    return out


ROWS = [("U", U), ("\\neg U", NU), ("\\neg\\neg U", NNU)]

ALT = ("Three copies of a number line from minus one half to three halves, with ticks at 0, one half and 1. Top: "
       "the open intervals from 0 to one half and from one half to 1, with hollow dots at 0, one half and 1. "
       "Middle: two rays, to the left of 0 and to the right of 1. Bottom: the whole interval from 0 to 1, with the "
       "point one half filled in.")


@figure("f10-lawt-opening", size=(FULL * 0.9, 1.5), aspect="auto", alt=ALT)
def opening(c):
    c.view(-0.95, 1.55, -0.5, 2.15)
    for r, (name, S) in enumerate(ROWS):
        y = 2.0 * (1 - r / 2) - 0.1
        c.segment((-0.5, y), (1.5, y), color="light", width=style.AXIS)
        for x, t in ((0.0, "0"), (0.5, "\\tfrac12"), (1.0, "1")):
            c.tick((x, y), length=2.5, color="muted")
            if r == 2:
                c.label((x, y - 0.05), t, pos="below", size="scriptsize", color="muted")
        c.label((-0.62, y), name, pos="left", size="footnotesize")
        for a, b in runs(S):
            xa = XS[a] - H if a > 0 else -0.5
            xb = XS[b] + H if b < N else 1.5
            c.segment((xa, y), (xb, y), color="accent", width=style.CURVE)
            for x, inside in ((xa, a > 0), (xb, b < N)):
                if inside:
                    c.point((x, y), color="accent", hollow=True, r=1.6)
    c.point((0.5, -0.1), color="accent", r=1.8)
