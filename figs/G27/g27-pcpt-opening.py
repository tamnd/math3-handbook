"""G27, Chapter 2, fig:pcpt-opening. The long line and the open sets L_alpha below the points (alpha, 0).

The program places the points (alpha, 0) of the long line for the ordinals alpha = n and alpha = omega + n with
n < 8, and the limit points omega and omega 2, by an order-preserving map into the plane: n goes to 4 (1 - 2^-n) and
omega + n to 4 + 3 (1 - 2^-n). It checks that the map preserves the order of the ordinals, that the sets L_alpha that
it draws are nested in the order of alpha, and that each L_alpha ends at the point (alpha, 0), which it does not contain.
"""

from mhb.figlib import FULL, figure


def place(a):
    """a = (k, n) is the ordinal omega k + n, with k in {0, 1, 2}."""
    k, n = a
    if k == 0:
        return 4 * (1 - 2.0 ** -n)
    if k == 1:
        return 4 + 3 * (1 - 2.0 ** -n)
    assert n == 0
    return 7.0


ORDS = [(0, n) for n in range(8)] + [(1, n) for n in range(8)] + [(2, 0)]
XS = [place(a) for a in ORDS]
assert all(x < y for x, y in zip(XS, XS[1:]))
assert place((1, 0)) == 4 and place((2, 0)) == 7

SETS = [((0, 1), "L_1"), ((0, 2), "L_2"), ((1, 0), r"L_\omega"), ((1, 1), r"L_{\omega + 1}"),
        ((2, 0), r"L_{\omega 2}")]
ENDS = [place(a) for a, _ in SETS]
assert all(x < y for x, y in zip(ENDS, ENDS[1:]))

ALT = ("A horizontal line, the long line, that starts at a dot on the left and runs off to the right with an arrow. "
       "Dots on it mark the points 0, 1, 2 and so on, which crowd together towards a point omega, then omega plus 1, "
       "omega plus 2 and so on towards omega 2, and then dots that suggest the line goes on. Above the line five "
       "stacked bars start at the left end and end in hollow dots above the points 1, 2, omega, omega plus 1 and "
       "omega 2. They are the open sets L alpha, each longer than the one below.")


@figure("g27-pcpt-opening", size=(FULL * 0.95, 1.6), panels=1, alt=ALT)
def plot(c):
    c.segment((0, 0), (8.6, 0), color="ink", width=1.0)
    c.arrow((8.6, 0), (9.4, 0), color="ink", width=1.0, dash="dotted")
    for a, x in zip(ORDS, XS):
        big = a in ((0, 0), (0, 1), (0, 2), (1, 0), (1, 1), (2, 0))
        c.point((x, 0), r=1.5 if big else 0.9, color="ink")
    for a, t in (((0, 0), "0"), ((0, 1), "1"), ((0, 2), "2"), ((1, 0), r"\omega"), ((1, 1), r"\omega + 1"),
                 ((2, 0), r"\omega 2")):
        c.label((place(a), 0), t, pos="below", size="footnotesize")
    for i, ((a, name), x) in enumerate(zip(SETS, ENDS)):
        y = 0.35 + 0.3 * i
        c.segment((0, y), (x, y), color="accent", width=1.2)
        c.point((0, y), r=1.3, color="accent")
        c.point((x, y), r=1.4, color="accent", hollow=True)
        c.helper((x, y), (x, 0))
        c.label((x, y), name, pos="right", size="footnotesize")
    c.label((9.0, 0), "L", pos="above")
    c.view(-0.4, 9.8, -0.45, 1.85)
