"""A10, Chapter 9, fig:dbcx-opening. The opening double complex, and its first step with the columns and with the rows.

The program checks that the squares commute, and removes the pairs of one differential to find what is left.
"""

from mhb.figlib import FULL, figure

PLACE = {"e": (0, 0), "y": (1, 0), "w": (2, 0), "x": (0, 1), "u": (1, 1), "b": (1, 1), "s": (1, 1), "t": (2, 1),
         "a": (0, 2), "v": (1, 2), "h": (1, 2), "g": (2, 2)}
D_I = {"x": "u", "y": "w", "a": "v", "s": "t", "h": "g"}
D_II = {"y": "u", "b": "v", "s": "h", "t": "g"}
for z in PLACE:
    assert D_II.get(D_I.get(z)) == D_I.get(D_II.get(z))
for d, step in ((D_I, (1, 0)), (D_II, (0, 1))):
    for s, t in d.items():
        assert (PLACE[t][0] - PLACE[s][0], PLACE[t][1] - PLACE[s][1]) == step


def left(d):
    """The classes that are left: d joins basis elements in disjoint pairs."""
    return {z for z in PLACE if z not in d and z not in d.values()}


assert left(D_II) == {"e", "x", "a", "w"} and left(D_I) == {"e", "b"}

ALT = ("Three grids with nine squares each. The first one shows twelve basis elements with horizontal and vertical "
       "arrows between them. The second one, columns first, keeps e, x, a and w. The third one, rows first, keeps e "
       "and b.")
S, STEP = 1.5, 5.3
IN = {"e": (0.5, 0.5), "y": (0.25, 0.5), "w": (0.5, 0.5), "x": (0.5, 0.25), "u": (0.25, 0.25), "b": (0.5, 0.55),
      "s": (0.78, 0.8), "t": (0.5, 0.8), "a": (0.5, 0.3), "v": (0.5, 0.3), "h": (0.78, 0.7), "g": (0.5, 0.7)}
SIDE = {"u": "above", "b": "below", "s": "below", "v": "above", "h": "above", "x": "below", "a": "below",
        "y": "below", "t": "right", "g": "right"}


def at(z, k):
    p, q = PLACE[z]
    return (k * STEP + S * (p + IN[z][0]), S * (q + IN[z][1]))


@figure("a10-dbcx-opening", size=(FULL, 2.35), alt=ALT)
def opening(c):
    names = ("the double complex", "columns first", "rows first")
    for k, keep in enumerate((set(PLACE), left(D_II), left(D_I))):
        for i in range(4):
            c.segment((k * STEP + i * S, 0), (k * STEP + i * S, 3 * S), color="light", width=0.6)
            c.segment((k * STEP, i * S), (k * STEP + 3 * S, i * S), color="light", width=0.6)
        for i in range(3):
            c.label((k * STEP + (i + 0.5) * S, 0), str(i), pos="below", color="muted", size="scriptsize")
            c.label((k * STEP, (i + 0.5) * S), str(i), pos="left", color="muted", size="scriptsize")
        c.text((k * STEP + 1.5 * S, 3 * S + 0.45), names[k], size="small")
        if k == 0:
            for d, color in ((D_I, "ink"), (D_II, "accent")):
                for s, t in d.items():
                    p, q = at(s, 0), at(t, 0)
                    n = ((q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2) ** 0.5
                    f = 0.12 / n
                    c.arrow((p[0] + f * (q[0] - p[0]), p[1] + f * (q[1] - p[1])),
                            (q[0] - f * (q[0] - p[0]), q[1] - f * (q[1] - p[1])), color=color, width=0.8)
        for z in sorted(keep):
            c.point(at(z, k), z, pos=SIDE.get(z, "right"), r=1.5, size="small")
