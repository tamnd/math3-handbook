"""A15, Chapter 6, fig:frbg-thompson. The steps in the proof of Thompson's theorem on fixed-point-free automorphisms."""

from mhb.figlib import FULL, figure, tint

LEFT = (("$G$ solvable",),
        ("$V$: a smallest invariant", "normal subgroup $\\ne 1$"),
        ("each invariant Sylow subgroup $Q$", "acts on $V$ as the identity"),
        ("all Sylow subgroups of $G$", "are normal: contradiction"))
RIGHT = (("$G$ not solvable",),
         ("only 1 and $G$ are invariant", "and normal"),
         ("$N_G(J(P))$ and $C_G(Z(P))$", "are nilpotent, $p$ odd"),
         ("the normal $p$-complement of $G$", "is invariant: contradiction"))
TOP = ("$G$: a smallest counterexample", "invariant subgroups $\\ne G$ and quotients $\\ne G$ are nilpotent")
ALT = ("A box at the top for the smallest counterexample G. Arrows go down to two columns of four boxes each. The left column starts with G solvable "
       "and goes on with the subgroup V, the action of Q on V and the normal Sylow subgroups. The right column starts with G not solvable and goes on with "
       "the invariant normal subgroups, the two nilpotent subgroups and the normal p-complement. Both columns end with the word contradiction.")


def box(c, x, y, w, lines, last=False):
    h = 0.3 + 0.2 * (len(lines) - 1)
    c.rounded_rect(x - w, y - h, x + w, y + h, 0.12, color="accent" if last else "ink", width=1.2 if last else 0.8,
                   fill=tint("accent", 0.8) if last else "white")
    for k, t in enumerate(lines):
        c.text((x, y + 0.21 * (len(lines) - 1) - 0.42 * k), t, pos="center", size="small")
    return y + h, y - h


@figure("a15-frbg-thompson", size=(FULL, 3.6), alt=ALT)
def thompson(c):
    _, low = box(c, 0, 0, 4.4, TOP)
    for x, col in ((-2.75, LEFT), (2.75, RIGHT)):
        y, before = -1.35, low
        for k, lines in enumerate(col):
            up, down = box(c, x, y, 2.45, lines, last=k == 3)
            c.arrow((x, before), (x, up), color="ink", width=1.0)
            before, y = down, y - (1.2 if k == 0 else 1.35)
