"""F9, Chapter 8, fig:east-order. Two values in two steps: which cardinals survive in each order."""

from mhb.figlib import FULL, figure

CARDINALS = range(6)                                # the cardinals aleph_0 to aleph_5 of M, by their indices


def step(alive, k, small):
    """Force with Fn(., 2, aleph_k) of a model in which 2^(<aleph_k) = aleph_small: the cardinals above aleph_k and up to
    aleph_small are lost, the closure and the chain condition keep the others."""
    return [a for a in alive if not k < a <= small]


ALL = list(CARDINALS)
LEFT = [ALL, step(ALL, 0, 0), step(step(ALL, 0, 0), 1, 3)]          # after the reals, 2^(<aleph_1) = aleph_3
RIGHT = [ALL, step(ALL, 1, 1), step(step(ALL, 1, 1), 0, 0)]         # both posets are those of M
assert LEFT == [ALL, ALL, [0, 1, 4, 5]] and RIGHT == [ALL] * 3

ALT = ("Two panels, each with three columns of dots for the cardinals aleph_0 to aleph_5 of M, joined by horizontal "
       "lines. On the left the columns are M, M[G_0] and M[G_0][K], and the steps are the posets P_0 and Q. In the last "
       "column aleph_2 and aleph_3 have a cross in place of a dot, and the dots of aleph_4 and aleph_5 have the new "
       "names aleph_2 and aleph_3. On the right the columns are M, M[H] and M[H][G], the steps are P_1 and P_0, and all "
       "six dots stay with their names in each column.")
DX, DY = 1.75, 0.5


def panel(c, x0, models, posets, columns):
    for j, name in enumerate(models):
        c.label((x0 + j * DX, -0.35), name, pos="below", size="footnotesize", gap=3)
    for j, name in enumerate(posets):
        y = 5 * DY + 0.45
        c.arrow((x0 + j * DX + 0.25, y), (x0 + (j + 1) * DX - 0.25, y), color="muted", width=0.8)
        c.label((x0 + (j + 0.5) * DX, y), name, pos="above", size="footnotesize", gap=3)
    for a in CARDINALS:
        y = a * DY
        c.label((x0, y), rf"\aleph_{a}", pos="left", size="footnotesize", gap=6)
        lost = a not in columns[2]
        end = x0 + 2 * DX - (0.14 if lost else 0)
        c.segment((x0, y), (end, y), color="accent" if lost else "light", width=0.8, dash="dashed" if lost else "solid")
        for j in range(3):
            x = x0 + j * DX
            if a in columns[j]:
                c.point((x, y), r=2.2)
            else:
                s = 0.1
                c.segment((x - s, y - s), (x + s, y + s), color="accent", width=1.3)
                c.segment((x - s, y + s), (x + s, y - s), color="accent", width=1.3)
        if not lost:
            new = columns[2].index(a)
            c.label((x0 + 2 * DX, y), rf"\aleph_{new}", pos="right", size="footnotesize", gap=6,
                    color="ink" if new == a else "accent")


@figure("f9-east-order", size=(FULL * 0.95, 2.2), alt=ALT)
def order(c):
    panel(c, 0, ["M", "M[G_0]", "M[G_0][K]"], [r"\mathbb{P}_0", r"\mathbb{Q}"], LEFT)
    panel(c, 5.3, ["M", "M[H]", "M[H][G]"], [r"\mathbb{P}_1", r"\mathbb{P}_0"], RIGHT)
