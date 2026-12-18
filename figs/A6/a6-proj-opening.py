"""A6, Chapter 3, fig:proj-opening. The lifting triangle of a projective module, and a module that has no lift.

Left: a surjection p: M -> N, a map f: P -> N, and the lift g: P -> M with p g = f, drawn dashed. Right: the same
triangle for P = N = Z/2, M = Z, p the reduction mod 2 and f the identity. The program checks the example: the
only homomorphism Z/2 -> Z is 0 (an element x of Z with 2x = 0 is 0), so p g = 0 for every g and no g gives the
identity. So Z/2 is not a projective Z-module. It also checks that Z itself lifts: g(1) = 3 is one of the choices.
"""

from mhb.figlib import FULL, figure

# Hom(Z/2, Z): the image of the generator is an x with 2x = 0.
HOMS = [x for x in range(-50, 51) if 2 * x == 0]
assert HOMS == [0]
assert all((x % 2) != 1 for x in HOMS)          # p g (1) = x mod 2 is never 1 = f(1)
# For P = Z the map f(1) = 1 in Z/2 lifts: any odd number is a preimage of 1.
assert 3 % 2 == 1

ALT = ("Two triangles. Left: P at the top right, M at the lower left and N at the lower right. A solid arrow p goes "
       "from M to N and on to 0, a solid arrow f goes down from P to N, and a dashed arrow g in the accent colour "
       "goes from P down to M. Beside it the equation p g equals f. Right: the same shape with Z over 2Z at the top, "
       "Z at the lower left and Z over 2Z at the lower right. The bottom arrow is reduction mod 2, the downward "
       "arrow is the identity, and the dashed arrow from Z over 2Z to Z carries a question mark: there is no lift.")

TOP, LEFT, RIGHT = (2.0, 1.5), (0.0, 0.0), (2.0, 0.0)


def triangle(c, top, left, right, maps):
    c.label(TOP, top, pos="center")
    c.label(LEFT, left, pos="center")
    c.label(RIGHT, right, pos="center")
    c.label((3.3, 0.0), "0", pos="center")
    c.arrow((0.42, 0.0), (1.55, 0.0), width=0.7, label=maps[0], pos="below", at=0.5)
    c.arrow((2.45, 0.0), (3.1, 0.0), width=0.7)
    c.arrow((2.0, 1.25), (2.0, 0.25), width=0.7, label=maps[1], pos="right", at=0.5)
    c.arrow((1.7, 1.3), (0.3, 0.22), color="accent", width=0.9, dash="dashed", label=maps[2],
            pos="above left", at=0.5)


@figure("a6-proj-opening", size=(FULL, 1.55), panels=2, alt=ALT)
def opening(left, right):
    triangle(left, "P", "M", "N", ("p", "f", "g"))
    left.label((0.2, 1.4), "p\\,g = f", pos="center", color="accent")
    triangle(right, r"\mathbb{Z}/2", r"\mathbb{Z}", r"\mathbb{Z}/2", (r"\mathrm{mod}\ 2", r"\mathrm{id}", "?"))
    right.label((0.2, 1.4), r"\operatorname{Hom}(\mathbb{Z}/2, \mathbb{Z}) = 0", pos="center", color="accent",
                size="footnotesize")
