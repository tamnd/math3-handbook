"""A7, Chapter 8, fig:acmp-opening. The residues modulo 5, 25 and 125 along the path 2, 7, 57 of square roots of -1.

Each floor has five points. The points on the second floor are the residues modulo 25 over 2, and those on the third
the residues modulo 125 over 7. The program finds the roots of x^2 + 1 among the drawn residues.
"""

from mhb.figlib import WIDE, figure, tint

FLOORS = [list(range(5)), [2 + 5 * s for s in range(5)], [7 + 25 * s for s in range(5)]]
PATH = [2, 7, 57]
ROOTS = [[a for a in row if (a * a + 1) % 5 ** (n + 1) == 0] for n, row in enumerate(FLOORS)]
assert ROOTS == [[2, 3], [7], [57]]   # over a root modulo 5^n there is one root modulo 5^(n+1)
assert PATH[1] % 5 == PATH[0] and PATH[2] % 25 == PATH[1]

ALT = ("Three floors of five dots. The top floor has the residues 0 to 4 modulo 5, with 3 hollow. Lines go down from 2 "
       "to 2, 7, 12, 17 and 22 modulo 25, and from 7 to 7, 32, 57, 82 and 107 modulo 125. The path 2, 7, 57 is thick, "
       "with large dots.")

COL = "accent"
STEP, H = 0.85, 0.95


def spots():
    """The place of each residue: the five children stand under their parent."""
    out, centre = [], 0.0
    for n, row in enumerate(FLOORS):
        out.append({a: (centre + (i - 2) * STEP, -n * H) for i, a in enumerate(row)})
        centre = out[-1][PATH[n]][0]
    return out


@figure("a7-acmp-opening", size=(WIDE, 2.3), alt=ALT)
def opening(c):
    at = spots()
    for n in range(2):
        for a in FLOORS[n + 1]:
            on = a == PATH[n + 1]
            c.segment(at[n][PATH[n]], at[n + 1][a], color=COL if on else tint(COL, 0.6), width=1.5 if on else 0.5)
    for n, row in enumerate(FLOORS):
        for a in row:
            on, root = a == PATH[n], a in ROOTS[n]
            c.point(at[n][a], str(a), pos=("above left" if n == 1 else "above right") if on else "below" if n == 2 else "right", size="footnotesize",
                    color=COL if root else "muted", hollow=root and not on, r=2.8 if root else 1.5, halo=on)
        c.text((at[0][0][0] - 1.55, -n * H), f"mod {5 ** (n + 1)}", pos="center", size="footnotesize", color="muted")
